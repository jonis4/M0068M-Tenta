"""Fas 6, steg 3a: kör alla verifieringsskript (154 + 3 AI-kontrollskript) och sparar utdatan.

Varje skript körs i en egen process med verifiering/ som arbetsmapp (som i fas 4). Stdout sparas
oförändrat i verifiering/utdata/<namn>.txt; felkod, tid och stderr i verifiering/utdata/_korning.json.
Kontroller: varje skript ska avsluta med felkod 0, inte skriva något till stderr (utom varningar
som listas), och skriva ut något.

Kör:  py verktyg/fas6/kor_skript.py
"""
import json, os, platform, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from pathlib import Path

ROT = Path(__file__).resolve().parents[2]
VER = ROT / "verifiering"
UT = VER / "utdata"
UT.mkdir(exist_ok=True)

skript = sorted(VER.glob("*.py")) + sorted((VER / "ai").glob("kontroll_*.py"))
if len(skript) != 157:
    sys.exit(f"väntade 157 skript, hittade {len(skript)}")


def kor(p):
    t0 = time.time()
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, encoding="utf-8", timeout=1800,
                       cwd=p.parent, env={**os.environ, "PYTHONIOENCODING": "utf-8"})
    return p, r, time.time() - t0


meta = {"python": platform.python_version(), "paket": {m: version(m) for m in ("sympy", "scipy", "numpy")},
        "datum": time.strftime("%Y-%m-%d %H:%M"), "skript": {}}
fel = []
with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as ex:
    for p, r, sek in ex.map(kor, skript):
        namn = p.stem if p.parent == VER else f"ai_{p.stem}"
        (UT / f"{namn}.txt").write_text(r.stdout, encoding="utf-8")
        meta["skript"][namn] = {"fil": p.relative_to(ROT).as_posix(), "felkod": r.returncode,
                                "sekunder": round(sek, 1), "stderr": r.stderr[-2000:] or None,
                                "rader": len(r.stdout.splitlines())}
        if r.returncode != 0:
            fel.append(f"{namn}: felkod {r.returncode}: {r.stderr[-300:]}")
        elif not r.stdout.strip():
            fel.append(f"{namn}: ingen utskrift")
(UT / "_korning.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

med_stderr = [n for n, m in meta["skript"].items() if m["stderr"] and m["felkod"] == 0]
langsam = sorted(meta["skript"].items(), key=lambda x: -x[1]["sekunder"])[:5]
print(f"{len(skript)} skript körda med Python {meta['python']}, {meta['paket']}.")
print(f"Felkod ≠ 0 eller ingen utskrift: {len(fel)}")
for f in fel:
    print("  FEL:", f)
print(f"Felkod 0 men något på stderr (varningar): {len(med_stderr)} {med_stderr}")
print("Längst tid:", ", ".join(f"{n} {m['sekunder']} s" for n, m in langsam))
sys.exit(1 if fel else 0)
