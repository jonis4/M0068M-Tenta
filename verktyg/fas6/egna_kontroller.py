"""Fas 6, steg 3c: exakta omräkningar av svar som verifieringsskripten bara bekräftar delvis.

Gäller löv som jamfor6.py rapporterar som saknade och som inte är multipler av en vektor i utdatan:
  - AI-tentornas enhetsvektorer (A2a, B2a, C2b, C2c): kontrollskripten kontrollerar bara värdet
  - PS3a u6: skriptet räknar bara numeriskt (scipy varnar), här räknas integralen exakt
Varje rad skriver ut det lagrade svaret och omräkningen, och 'stämmer' bara om de är exakt lika.

Kör:  py verktyg/fas6/egna_kontroller.py      (skriver också verktyg/fas6/ut/egna_kontroller.txt)
"""
import json
from pathlib import Path
import sympy as sp

ROT = Path(__file__).resolve().parents[2]
x, y, r, th = sp.symbols("x y r theta", real=True)
hx, hy = sp.symbols("h_x h_y", real=True)
rader = []


def lagrat(uid, d):
    p = json.loads((ROT / "databas" / "uppgifter" / f"{uid}.json").read_text(encoding="utf-8"))
    return sp.sympify(next(s for s in p["svar"] if s["del"] == d)["maskinlasbart"], locals={"E": sp.E})


def kolla(namn, uid, d, omraknat):
    lag = lagrat(uid, d)
    ok = sp.simplify(sp.Matrix(list(sp.flatten([lag]))) - sp.Matrix(list(sp.flatten([omraknat])))) == sp.zeros(len(sp.flatten([lag])), 1)
    rader.append(f"{namn}: lagrat {lag}, omräknat {omraknat} -> {'stämmer' if ok else 'STÄMMER INTE'}")


def max_min_riktning(f, P, tecken):
    g = sp.Matrix([sp.diff(f, x), sp.diff(f, y)]).subs({x: P[0], y: P[1]})
    n = sp.sqrt(g.dot(g))
    u = sp.simplify(tecken * g / n)
    return [[u[0], u[1]], sp.simplify(tecken * n)]


# AI_A_u2 a: största riktningsderivatan av f i (2, 1)
kolla("AI_A_u2 a", "AI_A_u2", "a", max_min_riktning(x**3 - 3*x**2 + 3*x*y - y**2, (2, 1), 1))
# AI_B_u2 a: minsta riktningsderivatan av f i (1, 2)
kolla("AI_B_u2 a", "AI_B_u2", "a", max_min_riktning((x**2 + y**2) * sp.exp(-x), (1, 2), -1))
# AI_C_u2 b: i P = (-3, 4) gäller h_r = (x h_x + y h_y)/r = 0 och h_theta = -y h_x + x h_y = -1
P = (-3, 4)
los = sp.solve([(P[0]*hx + P[1]*hy) / 5, -P[1]*hx + P[0]*hy + 1], [hx, hy], dict=True)[0]
kolla("AI_C_u2 b", "AI_C_u2", "b", [los[hx], los[hy]])
# AI_C_u2 c: gradientens riktning och belopp
g = sp.Matrix([los[hx], los[hy]])
n = sp.sqrt(g.dot(g))
kolla("AI_C_u2 c", "AI_C_u2", "c", [[g[0] / n, g[1] / n], n])
# PS3a u6: integralen av (x + y)/(x^2 + y^2)^(3/2) över 1 <= r <= 2, y >= 0, i polära koordinater
I = sp.integrate((r*sp.cos(th) + r*sp.sin(th)) / r**3 * r, (r, 1, 2), (th, 0, sp.pi))
kolla("PS3a u6", "M0068M_seminarie_PS3a_u6", None, sp.simplify(I))

(ROT / "verktyg" / "fas6" / "ut" / "egna_kontroller.txt").write_text("\n".join(rader) + "\n", encoding="utf-8")
print("\n".join(rader))
