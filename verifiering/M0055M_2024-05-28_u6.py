# M0055M_2024-05-28_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.exp(y + 2*z)*sp.Matrix([1, x, 2*x]); curl = [F[2].diff(y)-F[1].diff(z), F[0].diff(z)-F[2].diff(x), F[1].diff(x)-F[0].diff(y)]
print('(a) rot =', [sp.simplify(c) for c in curl])
p = sp.Matrix([1, t, t]); I = sp.integrate(sp.simplify(F.subs({x: p[0], y: p[1], z: p[2]}).dot(p.diff(t))), (t, 0, 1)); print('(b) direkt =', sp.simplify(I))
