"""Fas 5, steg 5: konsistenskontroll av svårighetsgraderna (läser bara).

Kör:  py verktyg/fas5/konsistens.py
Skriver ut (markdown):
  1. fördelning per kategori (antal per nivå, medelnivå, medelsumma),
  2. likheter ur databas/relationer/likheter.json (kopior, samma mall, samma objekt) med nivåerna; markerar
     kopior med olika nivå och mallgrupper där nivåerna skiljer mer än 1,
  3. uppgifter som saknar bedömning.
"""
import json, collections, statistics
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
U = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in (ROT / "databas" / "uppgifter").glob("*.json")}
LIK = json.loads((ROT / "databas" / "relationer" / "likheter.json").read_text(encoding="utf-8"))
LIK = LIK["poster"] if isinstance(LIK, dict) else LIK


def sv(i):
    return U[i].get("svarighet")


def niva(i):
    s = sv(i)
    return s["niva"] if s else None


def summa(i):
    s = sv(i)
    return sum(s["kriterier"].values()) if s and s["kriterier"] else None


print("## Fördelning per kategori\n")
print("| Kategori | Bedömda | Nivå 1 | 2 | 3 | 4 | 5 | Ej bedömbar | Medelnivå | Medelsumma |")
print("|---|---|---|---|---|---|---|---|---|---|")
per = collections.defaultdict(list)
for i, u in U.items():
    per[u["kategori"]].append(i)
for kat in ("stromberg", "m0055m", "problemseminarium", "ai-genererad"):
    ids = per[kat]
    n = [niva(i) for i in ids if sv(i) and niva(i) is not None]
    s = [summa(i) for i in ids if summa(i) is not None]
    ej = sum(1 for i in ids if sv(i) and niva(i) is None)
    c = collections.Counter(n)
    mn = f"{statistics.mean(n):.2f}" if n else "–"
    ms = f"{statistics.mean(s):.2f}" if s else "–"
    print(f"| {kat} | {len(n)} | {c[1]} | {c[2]} | {c[3]} | {c[4]} | {c[5]} | {ej} | {mn} | {ms} |")
print("\n(Kategorin stromberg innehåller de 18 ankarna och M0072M-essäfrågan.)")

print("\n## Likheter\n")
print("| Id | Typ | Uppgifter (nivå/summa) | Flagga |")
print("|---|---|---|---|")
flaggor = 0
for l in LIK:
    ids = l["uppgifter"]
    nv = [niva(i) for i in ids]
    txt = ", ".join(f"{i} ({niva(i)}/{summa(i)})" for i in ids)
    giltiga = [x for x in nv if x is not None]
    flagga = ""
    if len(giltiga) < len(nv):
        flagga = "saknar bedömning"
    elif l["typ"] == "kopia" and len(set(giltiga)) > 1:
        flagga = "**kopior med olika nivå**"
    elif giltiga and max(giltiga) - min(giltiga) > 1:
        flagga = "**skiljer mer än 1 nivå**"
    flaggor += bool(flagga)
    print(f"| {l['id']} | {l['typ']} | {txt} | {flagga} |")
print(f"\nFlaggade likheter: {flaggor} av {len(LIK)}.")

saknas = sorted(i for i in U if not sv(i))
print(f"\n## Utan bedömning: {len(saknas)}")
for i in saknas:
    print("-", i)
