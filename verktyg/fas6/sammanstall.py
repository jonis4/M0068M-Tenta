"""Fas 6: stämmer av resultatfilerna från steg 5 (verktyg/fas6/visuellt/) och steg 6/9 (verktyg/fas6/granskning/).

Läser RESULTAT-raderna och kontrollerar:
  - steg 5: varje uppgift i urval.json har exakt en RESULTAT-rad, och inga andra uppgifter har det
  - steg 6/9: varje uppgift (173) har exakt en RESULTAT-rad
  - varje rad har alla kategorier med värdet OK eller FYND
  - varje FYND har exakt en åtgärd i atgarder.json, och atgarder.json har inga andra rader
Skriver ut antal per kategori och listan över uppgifter med FYND, och skriver verktyg/fas6/ut/sammanstallning.md.

Kör:  py verktyg/fas6/sammanstall.py
"""
import json, re, sys
from collections import Counter
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
F6 = ROT / "verktyg" / "fas6"
U = sorted(p.stem for p in (ROT / "databas" / "uppgifter").glob("*.json"))
URVAL = [x["id"] for x in json.loads((F6 / "urval.json").read_text(encoding="utf-8"))["uppgifter"]]
ATGARDER = {k: v for k, v in json.loads((F6 / "atgarder.json").read_text(encoding="utf-8")).items() if not k.startswith("_")}
ATGARDSTYPER = ("rattat", "anmarkning", "motiverat")
alla_fynd = set()
fel = []


def las(mapp, kategorier, vantade):
    rader = {}
    for p in sorted((F6 / mapp).glob("*.md")):
        for m in re.finditer(r"^RESULTAT (\S+) (.*)$", p.read_text(encoding="utf-8"), re.M):
            uid, rest = m[1], m[2]
            if uid in rader:
                fel.append(f"{mapp}: {uid} har flera RESULTAT-rader")
            v = dict(x.split("=", 1) for x in rest.split())
            if set(v) != set(kategorier) or not all(x in ("OK", "FYND") for x in v.values()):
                fel.append(f"{mapp}: {uid}: felaktig RESULTAT-rad: {rest}")
            rader[uid] = (v, p.name)
    saknas = [u for u in vantade if u not in rader]
    extra = [u for u in rader if u not in vantade]
    return rader, saknas, extra


md = ["# Fas 6: sammanställning av steg 5 och 6/9 (genererad av verktyg/fas6/sammanstall.py)", ""]
for mapp, kat, vantade, namn in (("visuellt", ["text", "poang", "svar"], URVAL, "Steg 5, visuell kontroll"),
                                 ("granskning", ["svar", "kapitel", "titel"], U, "Steg 6 och 9, andra granskningen")):
    rader, saknas, extra = las(mapp, kat, vantade)
    c = {k: Counter(v[k] for v, _ in rader.values()) for k in kat}
    fynd = sorted(u for u, (v, _) in rader.items() if "FYND" in v.values())
    md += [f"## {namn}", "", f"Uppgifter med resultat: {len(rader)} av {len(vantade)}. Saknas: {len(saknas)}. Utanför uppdraget: {len(extra)}.", ""]
    md += [f"- {k}: OK {c[k]['OK']}, FYND {c[k]['FYND']}" for k in kat]
    alla_fynd |= {f"{mapp}:{u}" for u in fynd}
    md += ["", f"Uppgifter med minst ett FYND ({len(fynd)}):"] + [
        f"- {u} ({rader[u][1]}): " + ", ".join(k for k in kat if rader[u][0][k] == "FYND")
        + (f" → **{ATGARDER[f'{mapp}:{u}']['atgard']}**: {ATGARDER[f'{mapp}:{u}']['text']}" if f"{mapp}:{u}" in ATGARDER else "")
        for u in fynd]
    if saknas:
        md += ["", "Saknas: " + " ".join(saknas)]
    if extra:
        md += ["", "Utanför uppdraget: " + " ".join(extra)]
    md += [""]
for k in sorted(alla_fynd - set(ATGARDER)):
    fel.append(f"atgarder.json: {k} har FYND men ingen åtgärd")
for k in sorted(set(ATGARDER) - alla_fynd):
    fel.append(f"atgarder.json: {k} har en åtgärd men inget FYND")
for k, v in ATGARDER.items():
    if v.get("atgard") not in ATGARDSTYPER or not v.get("text"):
        fel.append(f"atgarder.json: {k}: okänd åtgärd eller tom text")
c = Counter(ATGARDER[k]["atgard"] for k in alla_fynd if k in ATGARDER)
md += ["## Åtgärder", "", f"FYND: {len(alla_fynd)}. " + ", ".join(f"{t}: {c[t]}" for t in ATGARDSTYPER), ""]
if fel:
    md += ["## Fel i resultatfilerna", ""] + [f"- {f}" for f in fel]
(F6 / "ut" / "sammanstallning.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(md))
sys.exit(1 if fel else 0)
