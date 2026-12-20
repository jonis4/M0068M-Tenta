"""Fas 6, steg 5: väljer vilka uppgifter som kontrolleras visuellt mot pdf:en.

Obligatoriska (plan.md fas 6.5):
  - alla Thomas uppgifter (kategori stromberg, inkl. M0072M) och alla AI-uppgifter
  - alla uppgifter med ett svar som har status 'avviker'
  - alla uppgifter med en figur där något objekt har en ritad orientering (rekonstruktion.objekt[].orientering)
  - alla uppgifter med handskriven lösning som innehåller [Anm. vid konvertering]
Slumpurval: ceil(20 %) av de övriga M0055M- och seminarieuppgifterna, dragna med fast frö (går att upprepa).

Kör:  py verktyg/fas6/urval.py      skriver verktyg/fas6/urval.json och skriver ut listan per tillfälle
"""
import json, math, random
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"
FRO = 20261218

U = {}
for p in sorted((DB / "uppgifter").glob("*.json")):
    r = json.loads(p.read_text(encoding="utf-8"))
    U[r["id"]] = r

skal = {}


def lagg(uid, varfor):
    skal.setdefault(uid, []).append(varfor)


for uid, r in U.items():
    if r["kategori"] in ("stromberg", "ai-genererad"):
        lagg(uid, r["kategori"])
    if any(s["status"] == "avviker" for s in r["svar"]):
        lagg(uid, "avvikelse")
    if any(f["rekonstruktion"] and any(o.get("orientering") for o in f["rekonstruktion"]["objekt"]) for f in r["figurer"]):
        lagg(uid, "figur-med-orientering")
    l = r["losning"]
    if l["form"] == "handskriven" and l["text_md"] and "[Anm. vid konvertering" in l["text_md"]:
        lagg(uid, "handskriven-med-anm")

ovriga = sorted(uid for uid, r in U.items() if uid not in skal and r["kategori"] in ("m0055m", "problemseminarium"))
n = math.ceil(0.2 * len(ovriga))
for uid in random.Random(FRO).sample(ovriga, n):
    lagg(uid, "slumpurval")


def ordning(uid):
    r = U[uid]
    return (r["tillfalle"], r["nummer"], uid)


ut = {"fro": FRO, "ovriga": len(ovriga), "slumpade": n,
      "uppgifter": [{"id": uid, "skal": skal[uid]} for uid in sorted(skal, key=ordning)]}
(ROT / "verktyg" / "fas6" / "urval.json").write_text(json.dumps(ut, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

per = {}
for x in ut["uppgifter"]:
    kort = x["id"].rsplit("_", 1)[1]
    if x["id"].startswith("M0072M_"):
        kort = "M0072M-" + kort
    per.setdefault(U[x["id"]]["tillfalle"], []).append(kort + ("*" if x["skal"] == ["slumpurval"] else ""))
print(f"Urval: {len(ut['uppgifter'])} uppgifter ({len(ut['uppgifter']) - n} obligatoriska, {n} slumpade av {len(ovriga)} övriga; * = slumpad)")
for t, l in per.items():
    print(f"- {t}: {' '.join(l)}")
