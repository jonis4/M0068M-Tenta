"""Fas 4: räknar fram siffrorna till fasrapporten ur databas/uppgifter och databas/manuellt (läser bara).

Kör:  py verktyg/fas4/rapport.py [jamfor-utskrift.txt]
Jamfor-filen (valfri) är utskriften av jamfor.py per enhet; summeringsraderna räknas ihop.
"""
import json, re, sys, collections
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
U = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROT / "databas" / "uppgifter").glob("*.json"))]
M = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (ROT / "databas" / "manuellt").glob("*.json")}

svar = [s for u in U for s in (u.get("svar") or [])]
status = collections.Counter(s["status"] for s in svar)
maskin = sum(1 for s in svar if s.get("maskinlasbart") is not None)
former = collections.Counter(f for s in svar for f in s["svarsform"])
fig = [f for u in U for f in (u.get("figurer") or [])]
figstatus = collections.Counter(f["status"] for f in fig)
kritiska = sum(1 for f in fig if f.get("kritisk"))
fig_osakert = sum(1 for f in fig if f.get("rekonstruktion") and f["rekonstruktion"].get("osakert"))
kap = [k for u in U for k in ((u.get("klassificering") or {}).get("kapitel") or [])]
huvud = collections.Counter(k["id"] for k in kap if k["roll"] == "huvud")
ocksa = sum(1 for k in kap if k["roll"] != "huvud")
med_ocksa = sum(1 for u in U if any(k["roll"] != "huvud" for k in (u.get("klassificering") or {}).get("kapitel") or []))
nya_anm = [(uid, a) for uid, m in M.items() for a in m.get("anmarkningar", [])]
nya_anm_utan_av = [x for x in nya_anm if not x[1].get("avvikelse")]
att_gora = collections.Counter(a.split(":")[0] for u in U for a in (u.get("att_gora") or []))
titel = sum(1 for u in U if u.get("titel"))
kort = sum(1 for u in U if u.get("kort"))

print(f"- Uppgifter: {len(U)}; med titel: {titel}; med kort: {kort}; manuella filer: {len(M)}.")
print(f"- Kvar enligt att_gora: {dict(att_gora)}.")
print(f"- Svar (deluppgifter): {len(svar)}; status: {dict(status)}; med maskinläsbart svar: {maskin}.")
print(f"- Vanligaste svarsformer: " + ", ".join(f"{k} {v}" for k, v in former.most_common(8)) + ".")
print(f"- Figurer: {len(fig)}; status: {dict(figstatus)}; kritiska: {kritiska}; med osäkerheter noterade: {fig_osakert}.")
print(f"- Kapitel: {sum(huvud.values())} huvudkapitel ({len(huvud)} olika), {ocksa} också-kapitel på {med_ocksa} uppgifter.")
print(f"- Vanligaste huvudkapitel: " + ", ".join(f"{k} ({v})" for k, v in huvud.most_common(8)) + ".")
print(f"- Anmärkningar tillagda i fas 4 (manuella filer): {len(nya_anm)}, varav {len(nya_anm_utan_av)} utan AV-nummer (nya fynd):")
for uid, a in sorted(nya_anm_utan_av):
    print(f"  - {uid}: {a['text_md'][:160]}{'…' if len(a['text_md']) > 160 else ''}")

if len(sys.argv) > 1:
    t = Path(sys.argv[1]).read_text(encoding="utf-8")
    rader = re.findall(r"(\d+) löv hittade i skriptens utskrift, (\d+) saknas, (\d+) kontrolleras för hand", t)
    a, b, c = (sum(int(r[i]) for r in rader) for i in range(3))
    print(f"- jamfor.py över {len(rader)} enheter: {a} löv hittade i skriptens utskrift, {b} 'saknas' (multipler/omskrivningar, kontrollerade för hand), {c} kontrolleras för hand.")
