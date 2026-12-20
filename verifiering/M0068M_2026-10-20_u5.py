# M0068M_2026-10-20_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([x*sp.sin(y) + y, x**2 + sp.cos(y**3)]); print('(a) F2_x - F1_y =', sp.simplify(F[1].diff(x) - F[0].diff(y)))
G = sp.Matrix([z*sp.cos(x*z), 2*y, x*sp.cos(x*z)]); curl = [G[2].diff(y)-G[1].diff(z), G[0].diff(z)-G[2].diff(x), G[1].diff(x)-G[0].diff(y)]
print('(b) rot G =', [sp.simplify(c) for c in curl])
# (c) direkt längs linjestycket
p = sp.Matrix([1, -1, 3]) + t*(sp.Matrix([0, 2, 4]) - sp.Matrix([1, -1, 3]))
Gp = G.subs({x: p[0], y: p[1], z: p[2]}); I = sp.integrate(sp.simplify(Gp.dot(p.diff(t))), (t, 0, 1))
print('(c) direkt =', sp.simplify(I), '~', float(I), ' jfr 3 - sin 3 =', float(3 - sp.sin(3)))
