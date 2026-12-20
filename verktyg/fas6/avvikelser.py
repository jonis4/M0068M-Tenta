"""Fas 6, steg 4: avvikelsekontroll.

1. Avvikelserna som påverkar svaret (paverkar_svaret) är exakt AV-1, AV-15, AV-17 och AV-19.
2. Svaren med status 'avviker' är exakt de deluppgifter som dessa fyra gäller, och hänvisar till rätt AV.
3. För var och en: officiellt_md behåller originalets fel ordagrant, korrekt_md har det rätta svaret,
   verifieringsskriptets sparade utdata bekräftar det rätta svaret, och en synlig anmärkning finns.
4. Ingen annan avvikelse används som hänvisning i ett svar.
5. Övriga statusar: 'endast-omraknat' bara där lösningen saknas (och då för alla svar),
   'ej-verifierbar' listas med sitt skäl (läses i steg 6).

Kör:  py verktyg/fas6/avvikelser.py      (skriver verktyg/fas6/ut/avvikelser.md, felkod 1 vid fel)
"""
import json, sys
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"
UTD = ROT / "verifiering" / "utdata"
fel, rader = [], []
U = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((DB / "uppgifter").glob("*.json"))}
AV = {a["id"]: a for a in json.loads((DB / "relationer" / "avvikelser.json").read_text(encoding="utf-8"))["poster"]}

# Vad som ska gälla för de fyra. Texterna är urklippta ur avvikelsens star_i_originalet_md / bor_vara_md
# och ur skriptens utdata (se verifiering/utdata/); kontrollen är att de står kvar på rätt ställe.
FYRA = {
    "AV-1": {"uppgift": "M0068M_2026-05-29_u4", "del": "b", "fel_i_officiellt": r"\frac{262\pi}{5}",
             "ratt_i_korrekt": r"\dfrac{162\pi}{5}", "utdata": "massa = 162*pi/5", "i_avvikelsen": r"\frac{262\pi}{5}"},
    "AV-15": {"uppgift": "M0068M_seminarie_PS1_u12", "del": None, "fel_i_officiellt": r"$f_1 + 6f_{11}",
              "ratt_i_korrekt": r"f_2 + 6f_{11} + (2x + 3y)f_{12} + xy f_{22}",
              "utdata": "g_xy - (f2 + 6f11 + (2x+3y)f12 + xy f22) = 0   med f1 (officiell sista rad): EJ noll", "i_avvikelsen": r"$f_1 + 6f_{11}"},
    "AV-17": {"uppgift": "M0068M_seminarie_PS2_u10", "del": None, "fel_i_officiellt": r"$x = \pm 1/\sqrt{7} \implies y = \mp 3/\sqrt{7}$",
              "ratt_i_korrekt": r"Största värdet $\dfrac{8}{\sqrt7}$ antas i $\left(-\tfrac{1}{\sqrt7}, \tfrac{3}{\sqrt7}\right)$",
              "utdata": "(-sqrt(7)/7, 3*sqrt(7)/7) f = 8*sqrt(7)/7", "i_avvikelsen": "min och max anges med samma punkt"},
    "AV-19": {"uppgift": "M0068M_seminarie_PS3a_u8", "del": None, "fel_i_officiellt": r"\frac{14}{3}",
              "ratt_i_korrekt": r"\dfrac{49}{6}", "utdata": "= 49/6  (jfr officiellt svar 14/3)", "i_avvikelsen": "svar $14/3$"},
}


def sant(v):
    return v is True or v == "True"


# 1
paverkar = {a for a, x in AV.items() if sant(x["paverkar_svaret"])}
if paverkar != set(FYRA):
    fel.append(f"avvikelser som påverkar svaret: {sorted(paverkar)}, väntat {sorted(FYRA)}")

# 2 och 4
avviker = {(uid, s["del"]): s for uid, r in U.items() for s in r["svar"] if s["status"] == "avviker"}
vantat = {(f["uppgift"], f["del"]) for f in FYRA.values()}
if set(avviker) != vantat:
    fel.append(f"svar med status avviker: {sorted(avviker, key=str)}, väntat {sorted(vantat, key=str)}")
for uid, r in U.items():
    for s in r["svar"]:
        for a in s["avvikelser"]:
            if a not in FYRA:
                fel.append(f"{uid} {s['del']}: hänvisar till {a}, som inte påverkar svaret")

# 3
for a, f in FYRA.items():
    uid, d = f["uppgift"], f["del"]
    s = avviker.get((uid, d))
    r = U[uid]
    ok = []
    if s is None:
        fel.append(f"{a}: {uid} {d} har inte status avviker")
        continue
    ok.append(("hänvisning", s["avvikelser"] == [a] and uid in AV[a]["uppgifter"]))
    ok.append(("originalets fel kvar i officiellt_md", f["fel_i_officiellt"] in (s["officiellt_md"] or "")))
    ok.append(("felet står i avvikelsen", f["i_avvikelsen"] in AV[a]["star_i_originalet_md"]))
    ok.append(("rätt svar i korrekt_md", f["ratt_i_korrekt"] in s["korrekt_md"]))
    ok.append(("fel svar inte i korrekt_md", f["fel_i_officiellt"] not in s["korrekt_md"]))
    ok.append(("skriptets utdata bekräftar", f["utdata"] in (UTD / f"{uid}.txt").read_text(encoding="utf-8")))
    ok.append(("synlig anmärkning", any(x["avvikelse"] == a and sant(x["synlig"]) for x in r["anmarkningar"])))
    for namn, v in ok:
        if not v:
            fel.append(f"{a} ({uid} {d}): {namn}")
    rader.append(f"| {a} | {uid} | {d or '–'} | " + " | ".join("ja" if v else "**NEJ**" for _, v in ok) + " |")

# 5
statusrader = []
for uid, r in U.items():
    saknas = r["losning"]["typ"] == "saknas"
    for s in r["svar"]:
        if (s["status"] == "endast-omraknat") != (saknas and not uid.startswith("M0072M_")):
            fel.append(f"{uid} {s['del']}: status {s['status']} men lösningen {'saknas' if saknas else 'finns'}")
        if s["status"] == "ej-verifierbar":
            statusrader.append(f"- {uid} {s['del'] or '–'}: officiellt: {(s['officiellt_md'] or '(inget)')[:80]!r}")

md = ["# Fas 6, steg 4: avvikelsekontroll (genererad av verktyg/fas6/avvikelser.py)", "",
      f"Avvikelser totalt: {len(AV)}. Som påverkar svaret: {', '.join(sorted(paverkar))}.", "",
      "| AV | Uppgift | Del | Hänvisning | Originalets fel kvar | Felet i AV-posten | Rätt i korrekt_md | Fel inte i korrekt_md | Skriptet bekräftar | Synlig anmärkning |",
      "|---|---|---|---|---|---|---|---|---|---|"] + rader + ["",
      f"Svar med status endast-omraknat: {sum(s['status'] == 'endast-omraknat' for r in U.values() for s in r['svar'])} (alla i uppgifter där lösningen saknas).",
      "", "Svar med status ej-verifierbar (formuleringar, inga tal; läses i steg 6):"] + statusrader
if fel:
    md += ["", "## FEL"] + [f"- {f}" for f in fel]
(ROT / "verktyg" / "fas6" / "ut" / "avvikelser.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
sys.exit(1 if fel else 0)
