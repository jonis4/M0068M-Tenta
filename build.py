"""Bygger dist/uppgiftsbank.js och dist/uppgiftsbank.json ur databas/ (plan.md fas 7).

1. Kör kontrollerna från fas 6. Om någon fallerar skrivs inga filer, och skriptet avslutas med felkod 1.
2. Läser hela databasen och sätter ihop exporten (toppnivå: se README.md, avsnittet Export).
3. Visningsrättelser: några få textfält går inte att visa rätt med sidans text.js (se KONTROLLRAPPORT.md,
   steg 7). Originalfältet lämnas orört, och en rättad kopia läggs bredvid som <fält>_visning_md.
   Sidan visar <fält>_visning_md om det finns, annars <fält>_md.
4. KaTeX-kontroll av exporten (node verktyg/fas6/katex_kontroll.js <fil>): 0 fynd krävs.
5. Skriver filerna först när allt ovan har gått igenom.

Kör:  py build.py            (ungefär en minut)
      py build.py --snabb    (hoppar över jamfor6.py, den långsammaste kontrollen; för utveckling)
"""
import json, os, re, subprocess, sys, tempfile
from datetime import date
from pathlib import Path

ROT = Path(__file__).resolve().parent
DB = ROT / "databas"
DIST = ROT / "dist"
MILJO = dict(os.environ, PYTHONIOENCODING="utf-8")
sys.stdout.reconfigure(encoding="utf-8")

KONTROLLER = [
    ["py", "verktyg/validera.py"],
    ["py", "verktyg/fas6/struktur.py"],
    ["py", "verktyg/fas6/avvikelser.py"],
    ["py", "verktyg/fas6/utdrag.py"],
    ["py", "verktyg/fas6/sammanstall.py"],
    ["py", "verktyg/fas6/jamfor6.py"],
]


def stopp(medd):
    print(f"BYGGET AVBRUTET: {medd}\nInga filer skrevs.")
    sys.exit(1)


def ladda(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


# ------------------------------------------------------------------ 1. kontroller
for cmd in KONTROLLER:
    if "--snabb" in sys.argv and cmd[1].endswith("jamfor6.py"):
        print("hoppar över", cmd[1], "(--snabb)")
        continue
    r = subprocess.run(cmd, cwd=ROT, env=MILJO, capture_output=True, text=True, encoding="utf-8")
    print(f"{'OK ' if r.returncode == 0 else 'FEL'}  {' '.join(cmd)}")
    if r.returncode != 0:
        print(r.stdout[-3000:], r.stderr[-2000:])
        stopp(f"{cmd[1]} avslutade med felkod {r.returncode}")

# ------------------------------------------------------------------ 2. sätt ihop
poster = lambda fil: ladda(DB / fil)["poster"]  # noqa: E731
kategorier = sorted(poster("kategorier.json"), key=lambda k: k["ordning"])
ordning = {k["id"]: k["ordning"] for k in kategorier}

tillfallen = {t["id"]: t for t in (ladda(p) for p in sorted((DB / "tillfallen").glob("*.json")))}
alla = [ladda(p) for p in sorted((DB / "uppgifter").glob("*.json"))]
alla.sort(key=lambda u: (ordning[u["kategori"]], u["tillfalle"], u["nummer"], u["id"]))
uppgifter = {u["id"]: u for u in alla}

kapitel = poster("taxonomi/kapitel.json")
per_kapitel = {k["id"]: {"huvud": [], "ocksa": []} for k in kapitel}
for u in alla:
    for k in u["klassificering"]["kapitel"]:
        per_kapitel[k["id"]][k["roll"]].append(u["id"])

dokumentation = []
for d in poster("dokumentation.json"):
    d = dict(d)
    # fullständig Markdown (tabeller m.m.), inte markdown-light: renderas inte med text.js
    d["text_markdown"] = (ROT / d["fil"]).read_text(encoding="utf-8")
    dokumentation.append(d)

# ------------------------------------------------------------------ 3. visningsrättelser
# (uppgift, väg till objektet, fält, rättelse som funktion av texten, varför)
VISNING = []
for u in alla:
    for i, d in enumerate(u["uppgift"]["deluppgifter"]):
        forsta = d["text_md"].split("\n", 1)[0]
        # i originalet står t.ex. "**a) dubbelintegralen** (3p)"; markören "**a) " ingår inte i text_md,
        # så fetstilen saknar sin början
        if forsta.count("**") % 2 == 1 and not forsta.startswith("**"):
            VISNING.append((u["id"], ("uppgift", "deluppgifter", i), "text_md", lambda t: "**" + t,
                            "fetstilen börjar i deluppgiftsmarkören, som inte ingår i text_md"))
# förra projektets backslash-fel: "$\ne 0$" blev radbrytning + "e 0$" (KONTROLLRAPPORT.md, steg 7)
VISNING.append(("M0055M_2026-03-12_u1", ("verifiering",), "metod_md", lambda t: t.replace("$\ne 0$", "$\\ne 0$"),
                "\\n i \\ne tolkades som radbrytning i förra projektet"))

for uid, vag, falt, fix, varfor in VISNING:
    obj = uppgifter[uid]
    for steg in vag:
        obj = obj[steg]
    ny = fix(obj[falt])
    if ny == obj[falt]:
        stopp(f"visningsrättelsen för {uid} {'.'.join(map(str, vag))}.{falt} ändrar ingenting (är felet redan rättat i källan?)")
    obj[falt.removesuffix("_md") + "_visning_md"] = ny

bank = {
    "meta": {
        "namn": "Uppgiftsbank M0068M Flervariabelanalys",
        "schemaversion": 1,
        "byggd": date.today().isoformat(),
        "antal": {"uppgifter": len(uppgifter), "tillfallen": len(tillfallen),
                  "per_kategori": {k["id"]: sum(1 for u in alla if u["kategori"] == k["id"]) for k in kategorier}},
        "visningsrattelser": [{"uppgift": uid, "falt": ".".join(map(str, vag + (falt,))), "varfor": v} for uid, vag, falt, _, v in VISNING],
        "not": "Genererad av build.py. Redigera inte för hand. Visa <fält>_visning_md om det finns, annars <fält>_md.",
    },
    "kategorier": kategorier,
    "personer": poster("personer.json"),
    "tillfallen": tillfallen,
    "uppgifter": uppgifter,
    "taxonomi": {
        "kapitel": kapitel,
        "uppgiftstyper": poster("taxonomi/uppgiftstyper.json"),
        "kursplanmoment": poster("taxonomi/kursplanmoment.json"),
        "knep": poster("taxonomi/knep.json"),
        "svarsformer": poster("taxonomi/svarsformer.json"),
    },
    "perKapitel": per_kapitel,
    "avvikelser": poster("relationer/avvikelser.json"),
    "konverteringsfel": poster("relationer/konverteringsfel.json"),
    "likheter": poster("relationer/likheter.json"),
    "dokument": poster("dokument.json"),
    "dokumentation": dokumentation,
}

# kontroller av själva exporten
if len(uppgifter) != len(alla):
    stopp("dubbla uppgifts-id")
for tid, t in tillfallen.items():
    for uid in t["uppgifter"] + (t.get("alternativa_uppgifter") or []):
        if uid not in uppgifter:
            stopp(f"tillfälle {tid} pekar på {uid}, som saknas")
if sum(len(v["huvud"]) for v in per_kapitel.values()) != sum(1 for u in alla if any(k["roll"] == "huvud" for k in u["klassificering"]["kapitel"])):
    stopp("perKapitel: antalet huvudkapitel stämmer inte")

text_json = json.dumps(bank, ensure_ascii=False, indent=1)

# ------------------------------------------------------------------ 4. KaTeX på exporten
with tempfile.TemporaryDirectory() as tmp:
    tmpfil = Path(tmp) / "uppgiftsbank.json"
    tmpfil.write_text(text_json, encoding="utf-8")
    r = subprocess.run(["node", "verktyg/fas6/katex_kontroll.js", str(tmpfil)], cwd=ROT, capture_output=True, text=True, encoding="utf-8")
    sista = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
    print("KaTeX på exporten:", sista)
    if r.returncode != 0 or not re.search(r"Fynd: 0\b", sista):
        print(r.stdout[-3000:], r.stderr[-2000:])
        stopp("KaTeX-kontrollen av exporten har fynd")

# ------------------------------------------------------------------ 5. skriv
DIST.mkdir(exist_ok=True)
(DIST / "uppgiftsbank.json").write_text(text_json + "\n", encoding="utf-8")
(DIST / "uppgiftsbank.js").write_text(
    "// Genererad av build.py. Redigera inte för hand.\nwindow.UPPGIFTSBANK = " + json.dumps(bank, ensure_ascii=False) + ";\n",
    encoding="utf-8")
print(f"Skrev dist/uppgiftsbank.js och dist/uppgiftsbank.json: {len(uppgifter)} uppgifter, {len(tillfallen)} tillfällen, "
      f"{len(VISNING)} visningsrättelser.")

# ------------------------------------------------------------------ 6. kursdata till tentasidan (sida/AI/backend.md §2)
# Var i boken kapitlet står och rekommenderade uppgifter, ur kursverktygets kurs.json. Filen läses, ändras aldrig.
# Saknas den skrivs ingen kursdata.js, och sidan visar då inte raden "I boken". Bygget stoppas inte.
KURS_JSON = Path("C:/Users/jonat/Desktop/M0068m/Sida/kurs.json")
if KURS_JSON.exists():
    import hashlib
    raw = KURS_JSON.read_bytes()
    kurs = json.loads(raw.decode("utf-8"))
    falt = ("id", "titel", "modul", "sida", "standard", "pabyggnad", "stjarna", "anmarkning")
    kursdata = {
        "kalla": str(KURS_JSON), "sha256": hashlib.sha256(raw).hexdigest(), "last": date.today().isoformat(),
        "moduler": [{"id": m["id"], "namn": m["namn"]} for m in kurs["moduler"]],
        "kapitel": [{k: c[k] for k in falt if k in c} for c in kurs["kapitel"]],
        # Tentadatum och föreläsningarna, för prototypens tidslinje och schema (prototyp-sidomeny/).
        "kurs": {k: kurs["kurs"][k] for k in ("kod", "namn", "tenta") if k in kurs.get("kurs", {})},
        "forelasningar": [{k: f[k] for k in ("nr", "modul", "datum", "start", "slut", "sal", "kapitel") if k in f}
                          for f in kurs.get("forelasningar", [])],
    }
    bankens = {k["id"] for k in bank["taxonomi"]["kapitel"]}
    kursens = {c["id"] for c in kurs["kapitel"]}
    (DIST / "kursdata.js").write_text(
        "// Genererad av build.py ur kursverktygets kurs.json. Redigera inte för hand.\nwindow.KURSDATA = "
        + json.dumps(kursdata, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Skrev dist/kursdata.js: {len(kursdata['kapitel'])} kapitel ur {KURS_JSON}.",
          f"Bara i banken: {sorted(bankens - kursens) or 'inga'}. Bara i kursverktyget: {sorted(kursens - bankens) or 'inga'}.")
else:
    print(f"OBS: {KURS_JSON} saknas, dist/kursdata.js skrevs inte.")

# ------------------------------------------------------------------ 7. strategiblocken till tentasidan (sida/AI/layout.md §7)
# De 15 blocken ur A Mind for Numbers, från sidans egen kopia sida/innehall/mind-for-numbers-tentastrategi.md
# (M0067M-sidans text, två exempel omskrivna för flervariabelanalys, se filens första rader).
STRATEGI_MD = ROT / "sida" / "innehall" / "mind-for-numbers-tentastrategi.md"
if STRATEGI_MD.exists():
    block = []
    for del_ in re.split(r"^## ", STRATEGI_MD.read_text(encoding="utf-8"), flags=re.M)[1:]:
        rader = del_.splitlines()
        nr, titel = rader[0].split(". ", 1)
        kropp = [r for r in rader[1:] if r.strip() != "---"]
        kort = next(r for r in kropp if r.startswith("**Kort:**"))
        resten = "\n".join(r for r in kropp if r is not kort).strip()
        block.append({"nr": int(nr), "titel": titel.strip(), "kort": kort[len("**Kort:**"):].strip(), "text": resten})
    if [b["nr"] for b in block] != list(range(1, 16)):
        sys.exit(f"FEL: {STRATEGI_MD} ska ha blocken 1–15, har {[b['nr'] for b in block]}.")
    (DIST / "strategi.js").write_text(
        "// Genererad av build.py ur sida/innehall/mind-for-numbers-tentastrategi.md. Redigera inte för hand.\nwindow.STRATEGI = "
        + json.dumps(block, ensure_ascii=False) + ";\n", encoding="utf-8")
    print(f"Skrev dist/strategi.js: {len(block)} strategiblock.")
else:
    print(f"OBS: {STRATEGI_MD} saknas, dist/strategi.js skrevs inte.")
