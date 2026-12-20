"""Fas 6: skriver underlag för de manuella stegen (läser databas/ och kallmaterial/, ändrar inget där).

Steg 5 (visuellt), för uppgifterna i verktyg/fas6/urval.json:
  <ut>/visuellt/<id>.md      postens fält som ska jämföras med pdf:en, och vilka bilder som hör till
  <ut>/bilder/<dok>_s<n>.png pdf-sidorna (150 dpi), renderade med PyMuPDF
Steg 6 och 9 (andra granskningen), för alla uppgifter:
  <ut>/granskning/<id>_1.md  BARA uppgiften och lösningen (läses först; svaret tas fram ur den)
  <ut>/granskning/<id>_2.md  det lagrade: svar per deluppgift, status, kapitel, skriptets utdata

Kör:  py verktyg/fas6/paket.py <utmapp>
"""
import json, re, sys
from pathlib import Path
import pymupdf as fitz

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"
UT = Path(sys.argv[1])
DOK = {d["id"]: d for d in json.loads((DB / "dokument.json").read_text(encoding="utf-8"))["poster"]}
KAP = {k["id"]: k["titel"] for k in json.loads((DB / "taxonomi" / "kapitel.json").read_text(encoding="utf-8"))["poster"]}
U = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((DB / "uppgifter").glob("*.json"))}
URVAL = json.loads((ROT / "verktyg" / "fas6" / "urval.json").read_text(encoding="utf-8"))["uppgifter"]
for m in ("visuellt", "bilder", "granskning"):
    (UT / m).mkdir(parents=True, exist_ok=True)


def sidor(s):
    """'3–5', '2, 4', 'ark 6–7' (ark = pdf-sida i 2-on-1-filerna)."""
    ut = []
    for d in re.split(r",\s*", str(s).removeprefix("ark ")):
        a, _, b = d.replace("-", "–").partition("–")
        ut += list(range(int(a), int(b or a) + 1))
    return ut


def pdffil(dok):
    """AI-tentornas källa är .md; pdf:en bredvid är en utskrift av den."""
    return ROT / "kallmaterial" / re.sub(r"\.md$", ".pdf", DOK[dok]["fil"])


def bild(dok, n):
    p = UT / "bilder" / f"{dok}_s{n}.png"
    if not p.is_file():
        pdf = fitz.open(pdffil(dok))
        pdf[n - 1].get_pixmap(dpi=150).save(p)
    return p


def utdata(r):
    filer = set()
    if r["verifiering"]["skript"]:
        p = Path(r["verifiering"]["skript"])
        filer.add(f"ai_{p.stem}" if p.parent.name == "ai" else p.stem)
    if r["kategori"] == "ai-genererad":
        filer.add(f"ai_kontroll_{r['id'][3]}")
    return "\n".join(f"--- {f}.txt\n" + (ROT / "verifiering" / "utdata" / f"{f}.txt").read_text(encoding="utf-8") for f in sorted(filer))


def uppgiftstext(r):
    u = r["uppgift"]
    rad = [f"Poäng: {r['poang']}", "", "## Uppgiftstext (ordagrant ur databasen)", "", u["text_md"], ""]
    if u["deluppgifter"]:
        rad += ["## Deluppgifter i databasen (del: poäng)", ""] + [f"- {d['del']}: {d['poang']}" for d in u["deluppgifter"]] + [""]
    return rad


def svar(r):
    rad = []
    for s in r["svar"]:
        rad += [f"### Del {s['del'] or '(hela uppgiften)'}", f"- status: {s['status']}" + (f" ({', '.join(s['avvikelser'])})" if s["avvikelser"] else ""),
                f"- plats i lösningen: {s['plats_i_losning']}", f"- svarsform: {', '.join(s['svarsform'])}",
                f"- maskinläsbart: `{s['maskinlasbart']}`", "", "officiellt_md (ska stå ordagrant i lösningen):", "", s["officiellt_md"] or "(inget)", "",
                "korrekt_md (det sidan visar som facit):", "", s["korrekt_md"], ""]
    return rad


# ---------------------------------------------------------------- steg 5
for x in URVAL:
    r = U[x["id"]]
    bilder = []
    for k in r["uppgift"]["kallor"][:1] + r["losning"]["kallor"]:
        if k["sidor"] is None:  # AI: alla sidor i utskriften
            n_sidor = len(fitz.open(pdffil(k["dokument"])))
            bilder += [bild(k["dokument"], n).as_posix() for n in range(1, n_sidor + 1)]
        else:
            bilder += [bild(k["dokument"], n).as_posix() for n in sidor(k["sidor"])]
    alla = [f"{k['dokument']} s. {k['sidor']}" for k in r["uppgift"]["kallor"]]
    rad = [f"# {r['id']} (steg 5, visuell kontroll)", "", f"Skäl i urvalet: {', '.join(x['skal'])}",
           f"Uppgiften finns i: {'; '.join(alla)} (bilderna nedan är från den första källan)",
           f"Lösningen finns i: {'; '.join(k['dokument'] + ' s. ' + str(k['sidor']) for k in r['losning']['kallor']) or '(ingen lösning)'} (typ: {r['losning']['typ']}, form: {r['losning']['form']})",
           "", "Bilder (öppna var och en):"] + [f"- {b}" for b in dict.fromkeys(bilder)] + [""]
    rad += uppgiftstext(r) + ["## Svar i databasen", ""] + svar(r)
    (UT / "visuellt" / f"{r['id']}.md").write_text("\n".join(rad) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- steg 6 och 9
for uid, r in U.items():
    rad1 = [f"# {uid} (steg 6/9, del 1: läs detta FÖRST, och ta fram svaret själv innan du öppnar {uid}_2.md)", ""]
    rad1 += uppgiftstext(r)
    l = r["losning"]
    if l["text_md"]:
        rad1 += [f"## Lösning (typ: {l['typ']}, form: {l['form']}; ordagrant)", "", l["text_md"], ""]
    else:
        rad1 += ["## Lösning", "", "INGEN LÖSNING FINNS. Räkna fram svaret själv (sympy går bra).", ""]
    (UT / "granskning" / f"{uid}_1.md").write_text("\n".join(rad1) + "\n", encoding="utf-8")

    k = r["klassificering"]
    rad2 = [f"# {uid} (steg 6/9, del 2: det lagrade)", "", f"Titel: {r['titel']}", f"Kort: {r['kort']}", "",
            "## Svar i databasen", ""] + svar(r)
    rad2 += ["## Kapitel i databasen", ""] + [f"- {c['id']} ({KAP[c['id']]}), {c['roll']}, delar: {c['delar'] or 'hela'}: {c['motivering']}" for c in k["kapitel"]]
    if k["kapitel_kursverktyget"] is not None:
        rad2 += ["", f"Kursverktygets kurs.json anger: {k['kapitel_kursverktyget']}"]
    rad2 += ["", f"Uppgiftstyper: {k['uppgiftstyper']}", f"Knep: {k['knep']}", "",
             "## Verifieringsskriptets utdata (oberoende omräkning)", "", "```", utdata(r) if r["verifiering"]["skript"] or r["kategori"] == "ai-genererad" else "(inget skript)", "```", ""]
    (UT / "granskning" / f"{uid}_2.md").write_text("\n".join(rad2) + "\n", encoding="utf-8")

print(f"steg 5: {len(URVAL)} uppgifter, {len(list((UT / 'bilder').glob('*.png')))} bilder; steg 6/9: {len(U)} uppgifter -> {UT}")
