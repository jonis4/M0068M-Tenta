"""Fas 6, steg 1: strukturkontroller som verktyg/validera.py inte gör.

Läser bara databas/, skriver verktyg/fas6/ut/struktur.md (tabeller till KONTROLLRAPPORT.md).
Avslutas med felkod 1 om något FEL hittas.

Kör:  py verktyg/fas6/struktur.py
"""
import json, sys
from collections import Counter, defaultdict
from pathlib import Path
import sympy as sp

ROT = Path(__file__).resolve().parents[2]
DB = ROT / "databas"
UT = ROT / "verktyg" / "fas6" / "ut"
UT.mkdir(exist_ok=True)
fel = []


def FEL(m):
    fel.append(m)


def ladda(p):
    return json.loads(p.read_text(encoding="utf-8"))


U = {p.stem: ladda(p) for p in sorted((DB / "uppgifter").glob("*.json"))}
T = {p.stem: ladda(p) for p in sorted((DB / "tillfallen").glob("*.json"))}
KAP = {k["id"]: k for k in ladda(DB / "taxonomi" / "kapitel.json")["poster"]}
ANKARE = {u for u, r in U.items() if r["kategori"] == "stromberg" and not u.startswith("M0072M_")}
kontroller = []


def kontroll(namn, ok_fore):
    kontroller.append((namn, len(fel) == ok_fore))


# 1. Antal per kategori och tillfällen (fas 1: 19 + 84 + 52 + 18 = 173, 3 + 12 + 6 + 3 = 24)
n0 = len(fel)
VANTAT_U = {"stromberg": 19, "m0055m": 84, "problemseminarium": 52, "ai-genererad": 18}
VANTAT_T = {"stromberg": 3, "m0055m": 12, "problemseminarium": 6, "ai-genererad": 3}
cu = Counter(r["kategori"] for r in U.values())
ct = Counter(t["kategori"] for t in T.values())
if dict(cu) != VANTAT_U:
    FEL(f"uppgifter per kategori: {dict(cu)}, väntat {VANTAT_U}")
if dict(ct) != VANTAT_T:
    FEL(f"tillfällen per kategori: {dict(ct)}, väntat {VANTAT_T}")
kontroll("antal uppgifter och tillfällen per kategori (fas 1)", n0)

# 2. Unika id och unika (tillfälle, nummer) bland ordinarie uppgifter
n0 = len(fel)
for uid, r in U.items():
    if r["id"] != uid:
        FEL(f"{uid}: id i filen är {r['id']}")
par = Counter((r["tillfalle"], r["nummer"]) for r in U.values() if r["alternativ_till"] is None)
for k, n in par.items():
    if n > 1:
        FEL(f"{k} förekommer {n} gånger")
kontroll("unika id och unika (tillfälle, nummer)", n0)

# 3. Tillfällena har exakt sina uppgifter, numrerade 1..n i ordning
n0 = len(fel)
for tid, t in T.items():
    ord_ = sorted((u for u, r in U.items() if r["tillfalle"] == tid and r["alternativ_till"] is None), key=lambda u: U[u]["nummer"])
    alt = sorted(u for u, r in U.items() if r["tillfalle"] == tid and r["alternativ_till"] is not None)
    if t["uppgifter"] != ord_:
        FEL(f"{tid}: uppgiftslistan {t['uppgifter']} ≠ uppgifterna med tillfället {ord_}")
    if sorted(t["alternativa_uppgifter"]) != alt:
        FEL(f"{tid}: alternativa uppgifter {t['alternativa_uppgifter']} ≠ {alt}")
    if [U[u]["nummer"] for u in t["uppgifter"]] != list(range(1, len(t["uppgifter"]) + 1)):
        FEL(f"{tid}: numren är inte 1..n")
    for a in alt:
        o = U[a]["alternativ_till"]
        if o not in t["uppgifter"] or U[o]["nummer"] != U[a]["nummer"]:
            FEL(f"{a}: alternativ_till {o} är inte samma nummer i samma tillfälle")
kontroll("tillfällena har exakt sina uppgifter, numrerade 1..n", n0)

# 4. Poäng: Thomas och AI-tentorna 6 × 5 = 30; M0055M-tentorna summerar; seminarier utan poäng
n0 = len(fel)
for tid, t in T.items():
    p = [U[u]["poang"] for u in t["uppgifter"]]
    if t["kategori"] in ("stromberg", "ai-genererad"):
        if p != [5] * 6 or t["totalpoang"] != 30:
            FEL(f"{tid}: poäng {p}, total {t['totalpoang']} (väntat 6 × 5 = 30)")
    elif t["kategori"] == "m0055m":
        if None in p or sum(p) != t["totalpoang"]:
            FEL(f"{tid}: poäng {p} summerar inte till {t['totalpoang']}")
    else:
        if any(x is not None for x in p) or t["totalpoang"] is not None:
            FEL(f"{tid}: seminarium med poäng {p} / {t['totalpoang']}")
for uid, r in U.items():
    d = r["uppgift"]["deluppgifter"]
    if r["poang"] is not None and d and all(x["poang"] is not None for x in d) and sum(x["poang"] for x in d) != r["poang"]:
        FEL(f"{uid}: delpoängen summerar inte")
kontroll("poäng: 6 × 5 = 30 för Thomas och AI, summor för M0055M, inga för seminarier", n0)

# 5. Svar: icke-tomt korrekt_md, maskinläsbart går att tolka, en post per deluppgift
n0 = len(fel)
for uid, r in U.items():
    if uid.startswith("M0072M_"):
        continue
    if not r["svar"]:
        FEL(f"{uid}: inga svar")
    for s in r["svar"]:
        if not (s["korrekt_md"] or "").strip():
            FEL(f"{uid} {s['del']}: tomt korrekt_md")
        if s["maskinlasbart"] is not None:
            try:
                sp.sympify(s["maskinlasbart"], locals={"E": sp.E})
            except Exception as e:
                FEL(f"{uid} {s['del']}: maskinlasbart går inte att tolka: {e}")
kontroll("svar: korrekt_md ifyllt och maskinläsbart tolkbart med sympy", n0)

# 6. Svårighet: nivån följer kriteriesumman; jämförelser bara med ankare
n0 = len(fel)


def niva(summa):
    return 1 if summa <= 1 else 2 if summa <= 3 else 3 if summa <= 5 else 4 if summa <= 7 else 5


for uid, r in U.items():
    s = r["svarighet"]
    if s is None:
        FEL(f"{uid}: svårighet saknas")
        continue
    if s["niva"] is None:
        if not uid.startswith("M0072M_") or not s["ej_bedomd_skal"]:
            FEL(f"{uid}: ej bedömd utan skäl (bara M0072M är undantagen)")
        continue
    k = s["kriterier"]
    if set(k) != {"steg", "rakning", "insikt", "fallor", "ovanlighet"} or not all(v in (0, 1, 2) for v in k.values()):
        FEL(f"{uid}: kriterierna {k}")
    elif niva(sum(k.values())) != s["niva"]:
        FEL(f"{uid}: nivå {s['niva']} men summan {sum(k.values())} ger {niva(sum(k.values()))}")
    for j in s["jamfort_med"]:
        if j["id"] not in ANKARE:
            FEL(f"{uid}: jämförd med {j['id']}, som inte är ett ankare")
    if uid not in ANKARE and not s["jamfort_med"]:
        FEL(f"{uid}: inte jämförd med något ankare")
    for d, v in (s.get("per_del") or {}).items():
        if d not in [x["del"] for x in r["uppgift"]["deluppgifter"]] or v not in range(1, 6):
            FEL(f"{uid}: per_del {d}: {v}")
kontroll("svårighet: nivån följer kriteriesumman, jämförelser bara med ankare", n0)

# 7. Kapitelindex (perKapitel) går att bygga; tabell kapitel × kategori
n0 = len(fel)
per = defaultdict(lambda: {"huvud": [], "ocksa": []})
for uid, r in U.items():
    for c in r["klassificering"]["kapitel"]:
        if c["id"] not in KAP:
            FEL(f"{uid}: okänt kapitel {c['id']}")
        per[c["id"]][c["roll"]].append(uid)
    if not uid.startswith("M0072M_") and sum(c["roll"] == "huvud" for c in r["klassificering"]["kapitel"]) != 1:
        FEL(f"{uid}: inte exakt ett huvudkapitel")
kontroll("kapitelindexet går att bygga, ett huvudkapitel per uppgift (utom M0072M)", n0)

KATS = ["stromberg", "m0055m", "problemseminarium", "ai-genererad"]


def nyckel(k):
    return tuple(int(x) for x in k.split("."))


rader = ["| Kapitel | Namn | " + " | ".join(KATS) + " | Huvud | Också |", "|---|---|" + "---|" * (len(KATS) + 2)]
tomma = []
for kid in sorted(KAP, key=nyckel):
    alla = per[kid]["huvud"] + per[kid]["ocksa"]
    if not alla:
        tomma.append(kid)
    c = Counter(U[u]["kategori"] for u in set(alla))
    rader.append(f"| {kid} | {KAP[kid]["titel"]} | " + " | ".join(str(c[k]) for k in KATS)
                 + f" | {len(per[kid]['huvud'])} | {len(per[kid]['ocksa'])} |")

# ---------------------------------------------------------------- utskrift
md = ["# Fas 6, steg 1: strukturkontroller (genererad av verktyg/fas6/struktur.py)", "",
      "| Kontroll | Resultat |", "|---|---|"]
md += [f"| {n} | {'OK' if ok else 'FEL'} |" for n, ok in kontroller]
md += ["", f"Uppgifter per kategori: {dict(cu)}. Tillfällen per kategori: {dict(ct)}.", "",
       "## Kapitel × kategori (antal uppgifter som har kapitlet, som huvud eller också)", ""] + rader
md += ["", f"Kapitel utan uppgifter: {', '.join(tomma) if tomma else 'inga'}."]
if fel:
    md += ["", "## FEL", ""] + [f"- {f}" for f in fel]
(UT / "struktur.md").write_text("\n".join(md) + "\n", encoding="utf-8")
for n, ok in kontroller:
    print(f"{'OK ' if ok else 'FEL'} {n}")
for f in fel:
    print("  FEL:", f)
print(f"Kapitel utan uppgifter: {tomma}")
print(f"{len(fel)} fel")
sys.exit(1 if fel else 0)
