"""Självständig kontroll av övningstenta C.

Andra metoder än lösningsförslaget där det går: rutnät, ett konstruerat
höjdfält, motsatt integrationsordning/numerik, direkt kurvintegral i
stället för Green och Stokes, direkt ytintegral i stället för Gauss.
Kör: python3 kontroll_C.py  (kräver sympy, numpy, scipy)
"""
import sympy as sp
import numpy as np
from scipy import integrate

x, y, z, r, th, t = sp.symbols('x y z r theta t', real=True)
resultat = []


def kolla(namn, beraknat, facit, tol=1e-6):
    ok = abs(float(beraknat) - float(facit)) < tol * max(1.0, abs(float(facit)))
    resultat.append((namn, ok))
    print(f"{namn}: beräknat {float(beraknat):.10g}, facit {facit} -> {'stämmer' if ok else 'AVVIKER'}")


# Uppgift 1
X, Y = np.meshgrid(np.linspace(0, 2, 4001), np.linspace(-2, 2, 4001))
M = X**2 + Y**2 <= 4
F = X*Y**2 + X**2 - 3*X
kolla("C1 max (rutnät)", F[M].max(), 1, 1e-3)
kolla("C1 min (rutnät)", F[M].min(), -2.25, 1e-3)
f = x*y**2 + x**2 - 3*x
kolla("C1 f(1, sqrt 3)", f.subs({x: 1, y: sp.sqrt(3)}), 1)
kolla("C1 f(3/2, 0)", f.subs({x: sp.Rational(3, 2), y: 0}), -2.25)

# Uppgift 2: ett höjdfält med gradienten (4/25, 3/25) i P ska ge h_r = 0, h_theta = -1
h = sp.Rational(4, 25)*x + sp.Rational(3, 25)*y + 120
hp = h.subs({x: r*sp.cos(th), y: r*sp.sin(th)})
thP = sp.atan2(4, -3)
kolla("C2b h_r i P", sp.simplify(hp.diff(r).subs({r: 5, th: thP})), 0)
kolla("C2b h_theta i P", sp.simplify(hp.diff(th).subs({r: 5, th: thP})), -1)
kolla("C2c |grad h|", sp.sqrt(sp.Rational(4, 25)**2 + sp.Rational(3, 25)**2), 0.2)

# Uppgift 3a: numeriskt
val = integrate.dblquad(lambda yy, xx: xx**2*np.sin(xx*yy), 1, 2, 0, lambda xx: np.pi/(2*xx))[0]
kolla("C3a", val, 1.5)
# Uppgift 3b: numeriskt MED den udda termen
fn = lambda zz, rr, tt: (zz + (rr*np.cos(tt))**3*np.exp(rr*np.sin(tt)*zz))*rr
val = integrate.tplquad(fn, 0, 2*np.pi, 0, 2, lambda tt, rr: rr**2, lambda tt, rr: 8 - rr**2)[0]
kolla("C3b", val, 64*np.pi)

# Uppgift 4: direkt kurvintegral runt sektorn 0 <= x <= y, r <= 2 (utan Green)
P = x**2*sp.exp(x) - y**3
Q = 2*x**3 + x + y*sp.sin(y)


def kurva(px_, py_, t0, t1):
    e = P.subs({x: px_, y: py_})*sp.diff(px_, t) + Q.subs({x: px_, y: py_})*sp.diff(py_, t)
    return integrate.quad(sp.lambdify(t, e, 'numpy'), t0, t1, limit=200)[0]


tot = (kurva(t + 0*t, t + 0*t, 0, np.sqrt(2))                    # origo -> (sqrt2, sqrt2) längs y = x
       + kurva(2*sp.cos(t), 2*sp.sin(t), np.pi/4, np.pi/2)        # cirkelbågen moturs
       + kurva(0*t, 2 - t, 0, 2))                                 # (0,2) -> origo längs y-axeln
kolla("C4", tot, 5*np.pi - 3)

# Uppgift 5: direkt ytintegral över konen (utan Gauss)
Fv = sp.Matrix([y*sp.exp(z), x**2 + sp.sin(z), z**2 + 1])
R = sp.Matrix([r*sp.cos(th), r*sp.sin(th), 3 - r])
N = R.diff(r).cross(R.diff(th))                         # tredje komponent r > 0
fl = sp.lambdify((r, th), (Fv.subs({x: R[0], y: R[1], z: R[2]}).T*N)[0], 'numpy')
kolla("C5", integrate.dblquad(lambda tt, rr: fl(rr, tt), 0, 3, 0, 2*np.pi)[0], 45*np.pi/2)

# Uppgift 6: direkt kurvintegral längs skärningskurvan (utan Stokes)
Fv = sp.Matrix([sp.exp(x**2) + z, 3*x + sp.sin(y**3), 2*y + sp.cos(z)])
rot = sp.Matrix([Fv[2].diff(y) - Fv[1].diff(z), Fv[0].diff(z) - Fv[2].diff(x), Fv[1].diff(x) - Fv[0].diff(y)])
print("C6a rot F =", list(rot))
resultat.append(("C6a", list(rot) == [2, 1, 3]))
Rc = sp.Matrix([2*sp.cos(t), 2*sp.sin(t), 3 - 2*sp.sin(t)])     # moturs sett ovanifrån
e = sp.lambdify(t, (Fv.subs({x: Rc[0], y: Rc[1], z: Rc[2]}).T*Rc.diff(t))[0], 'numpy')
kolla("C6b (direkt)", integrate.quad(e, 0, 2*np.pi, limit=400)[0], 16*np.pi)

print()
print("Alla stämmer" if all(ok for _, ok in resultat) else "MINST EN AVVIKER: " + str([n for n, ok in resultat if not ok]))
