"""Självständig kontroll av övningstenta A.

Varje uppgift räknas med en annan metod än lösningsförslaget där det går
(direkt kurv- och ytintegral i stället för Green och Gauss, egenvärden i
stället för kvadratkomplettering, parametriserad rand i stället för att
bivillkoret sätts in) och kontrolleras numeriskt.
Kör: python3 kontroll_A.py  (kräver sympy, numpy, scipy)
"""
import sympy as sp
import numpy as np
from scipy import integrate

x, y, z, r, th, t, u, v, a = sp.symbols('x y z r theta t u v a', real=True)
resultat = []


def kolla(namn, beraknat, facit, tol=1e-6):
    ok = abs(float(beraknat) - float(facit)) < tol * max(1.0, abs(float(facit)))
    resultat.append((namn, ok))
    print(f"{namn}: beräknat {float(beraknat):.10g}, facit {facit} -> {'stämmer' if ok else 'AVVIKER'}")


# Uppgift 1: max/min av 4x^2 + y^2 - 6y på 4x^2 + y^2 <= 16, y >= 0
f = 4*x**2 + y**2 - 6*y
kand = []
for s in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    if 4*s[x]**2 + s[y]**2 < 16 and s[y] > 0:
        kand.append((s[x], s[y]))
g = f.subs({x: 2*sp.cos(t), y: 4*sp.sin(t)})          # ellipsbågen, 0 <= t <= pi
for tt in list(sp.solve(sp.diff(g, t), t)) + [0, sp.pi]:
    if 0 <= tt <= sp.pi:
        kand.append((2*sp.cos(tt), 4*sp.sin(tt)))
for xx in list(sp.solve(f.subs(y, 0).diff(x), x)) + [-2, 2]:   # diametern y = 0
    kand.append((xx, 0))
varden = [f.subs({x: p[0], y: p[1]}) for p in kand]
kolla("A1 max", max(varden), 16)
kolla("A1 min", min(varden), -9)
X, Y = np.meshgrid(np.linspace(-2, 2, 2001), np.linspace(0, 4, 2001))
M = 4*X**2 + Y**2 <= 16
F = 4*X**2 + Y**2 - 6*Y
kolla("A1 max (rutnät)", F[M].max(), 16, 1e-3)
kolla("A1 min (rutnät)", F[M].min(), -9, 1e-3)

# Uppgift 2
f = x**3 - 3*x**2 + 3*x*y - y**2
grad = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 2, y: 1})
print("A2a gradient i (2,1):", list(grad))
kolla("A2a största riktningsderivata", grad.norm(), 5)
for s in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    ev = [complex(e).real for e in sp.hessian(f, (x, y)).subs(s).eigenvals()]
    typ = 'lokalt max' if all(e < 0 for e in ev) else 'lokalt min' if all(e > 0 for e in ev) else 'sadelpunkt'
    print(f"A2b kritisk punkt {s}: egenvärden {ev} -> {typ}")
    facit = {(0, 0): 'lokalt max', (sp.Rational(1, 2), sp.Rational(3, 4)): 'sadelpunkt'}[(s[x], s[y])]
    resultat.append((f"A2b {s}", typ == facit))

# Uppgift 3a: kontroll direkt i x och y (Monte Carlo), inte via variabelbytet
facit_3a = 2*(1 + np.sin(3) - 4*np.cos(3))/9
rng = np.random.default_rng(1)
N = 6_000_000
px = rng.uniform(-1, 5/3, N); py = rng.uniform(-2, 2, N)
inne = (px + py >= 0) & (px + py <= 2) & (2*px - py >= 0) & (2*px - py <= 3)
kolla("A3a (Monte Carlo)", (px*np.sin(2*px - py)*inne).mean()*(8/3)*4, facit_3a, 1e-2)
X_ = (u + v)/3; Y_ = (2*u - v)/3
J = sp.Matrix([X_, Y_]).jacobian([u, v]).det()
kolla("A3a (sympy, variabelbyte)", sp.integrate(X_*sp.sin(2*X_ - Y_)*abs(J), (v, 0, 3), (u, 0, 2)), facit_3a)

# Uppgift 3b: numeriskt MED den udda termen
fn = lambda zz, rr, tt: (2*zz + (rr*np.sin(tt))**3*np.exp(rr*np.cos(tt)*zz))*rr
val = integrate.tplquad(fn, 0, 2*np.pi, 0, 2, lambda tt, rr: rr, lambda tt, rr: np.sqrt(8 - rr**2))[0]
kolla("A3b", val, 16*np.pi)

# Uppgift 4: direkt ytintegral över paraboloiden (utan Gauss)
Fv = sp.Matrix([x**3 + sp.exp(y*z), y**3 + sp.cos(x*z), 2 - z])
R = sp.Matrix([r*sp.cos(th), r*sp.sin(th), 4 - r**2])
N = R.diff(r).cross(R.diff(th))           # tredje komponent r > 0
integrand = sp.lambdify((r, th), (Fv.subs({x: R[0], y: R[1], z: R[2]}).T*N)[0], 'numpy')
val = integrate.dblquad(lambda tt, rr: integrand(rr, tt), 0, 2, 0, 2*np.pi)[0]
kolla("A4", val, 32*np.pi)

# Uppgift 5
Fv = sp.Matrix([2*x*y + z**3, x**2 + a*z, 3*x*z**2 + 2*y])
rot = sp.Matrix([Fv[2].diff(y) - Fv[1].diff(z), Fv[0].diff(z) - Fv[2].diff(x), Fv[1].diff(x) - Fv[0].diff(y)])
print("A5a rot F =", list(rot), "-> noll endast för a =", sp.solve(rot[0], a))
resultat.append(("A5a a = 2", sp.solve(rot[0], a) == [2]))
F2 = Fv.subs(a, 2)
phi = x**2*y + x*z**3 + 2*y*z
resultat.append(("A5b potential", sp.simplify(sp.Matrix([phi.diff(x), phi.diff(y), phi.diff(z)]) - F2) == sp.zeros(3, 1)))
Rc = sp.Matrix([1 + t, t**2, sp.sin(sp.pi*t/2)])
integ = sp.lambdify(t, (F2.subs({x: Rc[0], y: Rc[1], z: Rc[2]}).T*Rc.diff(t))[0], 'numpy')
kolla("A5c (direkt längs kurvan, numeriskt)", integrate.quad(integ, 0, 1)[0], 8)

# Uppgift 6: direkt kurvintegral längs halvringens rand (utan Green)
P = sp.exp(x**2) - 2*x**2*y
Q = 2*x + x*y**2 + sp.cos(y**3)


def kurva(px_, py_, t0, t1):
    e = P.subs({x: px_, y: py_})*sp.diff(px_, t) + Q.subs({x: px_, y: py_})*sp.diff(py_, t)
    return integrate.quad(sp.lambdify(t, e, 'numpy'), t0, t1, limit=200)[0]


tot = (kurva(2*sp.cos(t), 2*sp.sin(t), 0, np.pi)      # yttre bågen, moturs
       + kurva(t + 0*t, 0*t, -2, -1)                   # (-2,0) -> (-1,0)
       + kurva(sp.cos(t), sp.sin(t), np.pi, 0)          # inre bågen, medurs
       + kurva(t + 0*t, 0*t, 1, 2))                     # (1,0) -> (2,0)
kolla("A6", tot, 69*np.pi/8)

print()
print("Alla stämmer" if all(ok for _, ok in resultat) else "MINST EN AVVIKER: " + str([n for n, ok in resultat if not ok]))
