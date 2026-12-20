# M0055M_2026-01-13_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([x*sp.exp(-z), y*z, sp.exp(-z)]); print('(a) div =', sp.simplify(sum(F[i].diff(q) for i, q in enumerate((x, y, z)))))
# (b) direkt ytintegral över konen r(r,th) = (r cos, r sin, r), normal bort från axeln (neg z-komp): (r cos, r sin, -r)
X, Y, Z = r*sp.cos(th), r*sp.sin(th), r; N = sp.Matrix([r*sp.cos(th), r*sp.sin(th), -r])
I = sp.integrate(sp.simplify(F.subs({x: X, y: Y, z: Z}).dot(N)), (th, 0, 2*sp.pi), (r, 0, 2))
print('(b) direkt flöde =', sp.simplify(I), '~', float(I))
