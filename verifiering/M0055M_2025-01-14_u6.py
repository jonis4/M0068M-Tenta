# M0055M_2025-01-14_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([2*x*sp.log(y) - y*z, x**2/y - x*z, -x*y]); curl = [F[2].diff(y)-F[1].diff(z), F[0].diff(z)-F[2].diff(x), F[1].diff(x)-F[0].diff(y)]
print('(a) rot =', [sp.simplify(c) for c in curl])
p = sp.Matrix([1, 1, 1]) + t*sp.Matrix([4, 1, 2]); I = sp.integrate(sp.simplify(F.subs({x: p[0], y: p[1], z: p[2]}).dot(p.diff(t))), (t, 0, 1))
print('(c) direkt =', sp.simplify(sp.expand_log(I, force=True)), '~', float(I), ' jfr 25 ln2 - 29 =', float(25*sp.log(2) - 29))
