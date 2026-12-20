"""Självständig kontroll av övningstenta B.

Andra metoder än lösningsförslaget där det går: rutnät och parametrisering
i stället för randgenomsökning och Lagrange, egenvärden i stället för
kvadratkomplettering, direkt kurvintegral i stället för Green, Gauss i
stället för direkt flödesintegral.
Kör: python3 kontroll_B.py  (kräver sympy, numpy, scipy)
"""
import sympy as sp
import numpy as np
from scipy import integrate

x, y, z, r, th, t, lam = sp.symbols('x y z r theta t lambda', real=True)
resultat = []


def kolla(namn, beraknat, facit, tol=1e-6):
    ok = abs(float(beraknat) - float(facit)) < tol * max(1.0, abs(float(facit)))
    resultat.append((namn, ok))
    print(f"{namn}: beräknat {float(beraknat):.10g}, facit {facit} -> {'stämmer' if ok else 'AVVIKER'}")


# Uppgift 1: triangeln 0 <= x <= y <= 3
X, Y = np.meshgrid(np.linspace(0, 3, 3001), np.linspace(0, 3, 3001))
M = X <= Y
F = 3*X**2 - 2*X*Y + Y**2 - 2*X - 2*Y
kolla("B1 max (rutnät)", F[M].max(), 6, 1e-3)
kolla("B1 min (rutnät)", F[M].min(), -3, 1e-3)
f = 3*x**2 - 2*x*y + y**2 - 2*x - 2*y
kolla("B1 f(3,3)", f.subs({x: 3, y: 3}), 6)
kolla("B1 f(1,2)", f.subs({x: 1, y: 2}), -3)

# Uppgift 2
f = (x**2 + y**2)*sp.exp(-x)
grad = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 1, y: 2})
print("B2a gradient i (1,2):", [sp.simplify(g) for g in grad])
kolla("B2a minsta riktningsderivata", -grad.norm(), -5/np.e)
# 2b: tangentplanet i (1, 2) ska vara z = (4y - 3x)/e. Kontroll: samma värde och samma lutning i punkten
plan = (4*y - 3*x)*sp.exp(-1)
ok = all(sp.simplify(e) == 0 for e in [plan.subs({x: 1, y: 2}) - f.subs({x: 1, y: 2}),
                                        plan.diff(x) - f.diff(x).subs({x: 1, y: 2}),
                                        plan.diff(y) - f.diff(y).subs({x: 1, y: 2})])
print("B2b tangentplan z = (4y - 3x)/e:", "stämmer" if ok else "AVVIKER")
resultat.append(("B2b", ok))
kolla("B2c linjär approximation", plan.subs({x: 0.9, y: 2.1}), 5.7/np.e)
print("    (exakt värde f(0,9; 2,1) =", float(f.subs({x: 0.9, y: 2.1})), ")")

# Uppgift 3: ellipsen i polär form r(theta)^2 = 3/(1 + cos sin) i stället för Lagrange
tt = np.linspace(0, 2*np.pi, 400001)
rr2 = 3/(1 + np.cos(tt)*np.sin(tt))
vals = rr2*np.cos(tt)*np.sin(tt)
kolla("B3 max", vals.max(), 1, 1e-6)
kolla("B3 min", vals.min(), -3, 1e-6)
kolla("B3a största x^2 + y^2 på ellipsen (<= 6)", rr2.max(), 6, 1e-6)

# Uppgift 4: numerisk trippelintegral i cylindriska koordinater
V = integrate.tplquad(lambda zz, rr, tt: rr, 0, 2*np.pi, 0, 3,
                      lambda tt, rr: rr**2/3, lambda tt, rr: np.sqrt(18 - rr**2))[0]
kolla("B4a volym", V, 9*np.pi*(8*np.sqrt(2) - 7)/2)
m = integrate.tplquad(lambda zz, rr, tt: zz*rr, 0, 2*np.pi, 0, 3,
                      lambda tt, rr: rr**2/3, lambda tt, rr: np.sqrt(18 - rr**2))[0]
kolla("B4b massa", m, 189*np.pi/4)
# kontroll av skärningsradien: sfären och paraboloiden möts där r = 3
kolla("B4 skärning (r^2 + (r^2/3)^2 = 18 för r = 3)", 9 + 3**2, 18)

# Uppgift 5
P = y*sp.cos(x) - y**3
Q = sp.sin(x) + x**3 + 2*x
print("B5a Q_x - P_y =", sp.simplify(Q.diff(x) - P.diff(y)), "(inte identiskt 0 -> inte konservativt)")
resultat.append(("B5a", sp.simplify(Q.diff(x) - P.diff(y)) != 0))
px, py = 3*sp.cos(t), 3*sp.sin(t)
e = sp.lambdify(t, P.subs({x: px, y: py})*px.diff(t) + Q.subs({x: px, y: py})*py.diff(t), 'numpy')
kolla("B5b (direkt längs halvcirkeln)", integrate.quad(e, 0, np.pi, limit=200)[0], 279*np.pi/4)

# Uppgift 6: Gauss (div F = z + 1 + 0) i stället för direkt integral
R = sp.Matrix([r*sp.cos(th), r*sp.sin(th), 4 - r**2])
N = R.diff(r).cross(R.diff(th))
print("B6b N dS =", list(sp.simplify(N)), "dr dθ")
resultat.append(("B6b", sp.simplify(N - sp.Matrix([2*r**2*sp.cos(th), 2*r**2*sp.sin(th), r])) == sp.zeros(3, 1)))
# div [xz, y, 1] = z + 1 ; K: 0 <= z <= 4 - r^2 ; botten z = 0 med normal (0,0,-1): F.N = -1
trippel = sp.integrate(sp.integrate((z + 1)*r, (z, 0, 4 - r**2)), (r, 0, 2))*2*sp.pi
botten = -sp.pi*4
kolla("B6c (via Gauss)", trippel - botten, 68*np.pi/3)

print()
print("Alla stämmer" if all(ok for _, ok in resultat) else "MINST EN AVVIKER: " + str([n for n, ok in resultat if not ok]))
