"""Bygger webbversionen av tentasidan i docs/ för GitHub Pages (Jonatan 2026-12-20).

sida/ hämtar data från ../dist/ och original-PDF:erna från ../kallmaterial/. Det fungerar lokalt men inte på
GitHub Pages, som bara serverar en mapp. Skriptet gör docs/ självbärande:

  docs/                    index.html, geogebra.html, style.css, ikon.svg, ikon-180.png, js/, figurer/figurer.js, geogebra/, vendor/
  docs/data/               dist/uppgiftsbank.js, kursdata.js, strategi.js
  docs/kallmaterial/       originalfilerna som bankens dokumentlista pekar på (samma relativa sökvägar)
  docs/.nojekyll           GitHub Pages ska servera filerna som de är
  GoatCounter              räknartaggen i docs/index.html och geogebra.html, om GOATCOUNTER_KOD är satt

Sökvägarna ../dist/ och ../kallmaterial/ skrivs om i kopiorna. Inget i sida/, dist/ eller kallmaterial/ ändras.
AI-anteckningar, tester, PROGRESS/PLAN och ritskript följer inte med.

Kör:  py bygg_webb.py      (efter py build.py om databasen ändrats)
"""
import json, re, shutil, sys
from pathlib import Path

ROT = Path(__file__).resolve().parent
SIDA, DIST, KALL, UT = ROT / "sida", ROT / "dist", ROT / "kallmaterial", ROT / "docs"

FILER = ["index.html", "geogebra.html", "style.css", "ikon.svg", "ikon-180.png", "figurer/figurer.js", "geogebra/kommandon.js"]
MAPPAR = ["js", "vendor"]
DATA = ["uppgiftsbank.js", "kursdata.js", "strategi.js"]
OMSKRIV = {"../dist/": "data/", "../kallmaterial/": "kallmaterial/"}

# GoatCounter (besöksräknare, Jonatan 2026-12-20): kontots kod, det som står först i <kod>.goatcounter.com.
# Läggs bara in i docs/, så den lokala sidan i sida/ kontaktar aldrig GoatCounter. Tom sträng = ingen räknare.
GOATCOUNTER_KOD = "jonis4"

# index.html byter vy med #-adresser, som GoatCounter inte räknar själv: varje vy räknas som en sida
# ("/M0068M-Tenta/#/uppgift/<id>"), utan ?fran=… så att samma uppgift räknas ihop oavsett varifrån man kom.
GC_INDEX = """  <script>
    window.goatcounter = { no_onload: true };
    (function () {
      function rakna() { if (window.goatcounter.count) window.goatcounter.count({ path: location.pathname + location.hash.split("?")[0] }); }
      window.addEventListener("load", rakna);
      window.addEventListener("hashchange", rakna);
    })();
  </script>
"""
GC_SKRIPT = '  <script data-goatcounter="https://{kod}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n'


def kopiera(fran: Path, till: Path):
    till.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(fran, till)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    # Töm docs/ men låt mappen stå kvar (den kan vara öppen i Utforskaren eller en testserver).
    UT.mkdir(exist_ok=True)
    for p in UT.iterdir():
        shutil.rmtree(p) if p.is_dir() else p.unlink()

    for f in FILER:
        kopiera(SIDA / f, UT / f)
    for m in MAPPAR:
        shutil.copytree(SIDA / m, UT / m)
    for f in DATA:
        kopiera(DIST / f, UT / "data" / f)

    # Sökvägar ut ur sida/ pekar in i docs/ i stället.
    andrade = []
    for p in list(UT.glob("*.html")) + list((UT / "js").rglob("*.js")):
        t = p.read_text(encoding="utf-8")
        n = t
        for a, b in OMSKRIV.items():
            n = n.replace(a, b)
        if n != t:
            p.write_text(n, encoding="utf-8", newline="")
            andrade.append(p.relative_to(UT).as_posix())

    # Originalfilerna som bankens dokumentlista pekar på.
    bank = json.loads((DIST / "uppgiftsbank.json").read_text(encoding="utf-8"))
    saknas, antal, storlek = [], 0, 0
    for d in bank["dokument"]:
        fil = d.get("fil")
        if not fil:
            continue
        k = KALL / fil
        if not k.is_file():
            saknas.append(fil)
            continue
        kopiera(k, UT / "kallmaterial" / fil)
        antal += 1
        storlek += k.stat().st_size

    (UT / ".nojekyll").write_text("", encoding="utf-8")

    if GOATCOUNTER_KOD:
        for namn, fore in (("index.html", GC_INDEX), ("geogebra.html", "")):
            p = UT / namn
            s = p.read_text(encoding="utf-8")
            if s.count("</head>") != 1:
                sys.exit(namn + ": hittar inte </head>, GoatCounter läggs inte in")
            ny = "\n" if "\r\n" not in s else "\r\n"
            p.write_text(s.replace("</head>", (fore + GC_SKRIPT.format(kod=GOATCOUNTER_KOD)).replace("\n", ny) + "</head>"), encoding="utf-8", newline="")

    # Kontroll: inga sökvägar ut ur docs/ och alla lokala src/href i html-filerna finns.
    fel = []
    for p in list(UT.glob("*.html")) + list((UT / "js").rglob("*.js")):
        t = p.read_text(encoding="utf-8")
        if re.search(r"[\"']\.\./", t):
            fel.append(p.relative_to(UT).as_posix() + " pekar fortfarande ut ur docs/ (../)")
    for p in UT.glob("*.html"):
        for ref in re.findall(r'(?:src|href)="([^"]+)"', p.read_text(encoding="utf-8")):
            ref = re.split(r"[#?]", ref)[0]
            if not ref or ":" in ref or "'" in ref or "+" in ref:   # extern adress, data:, eller länk som byggs i ett skript
                continue
            if not (UT / ref).exists():
                fel.append(p.name + " hänvisar till " + ref + ", som saknas")

    print("GoatCounter: " + ("https://" + GOATCOUNTER_KOD + ".goatcounter.com" if GOATCOUNTER_KOD else "ingen kod, ingen räknare"))
    print("docs/ byggd: sidan, " + str(len(DATA)) + " datafiler, " + str(antal) + " originalfiler (" + str(round(storlek / 1e6, 1)) + " MB)")
    print("Omskrivna sökvägar i: " + ", ".join(andrade))
    if saknas:
        print("Originalfiler som saknas i kallmaterial/ (" + str(len(saknas)) + "): " + ", ".join(saknas))
    if fel:
        print("FEL:\n  " + "\n  ".join(fel))
        sys.exit(1)
    print("Kontroll OK: inga sökvägar ut ur docs/, alla lokala filer finns.")


if __name__ == "__main__":
    main()
