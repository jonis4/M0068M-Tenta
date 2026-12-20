# M0055M_2025-08-28_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
G = x**2 + 4*y**2 - z**2; n = sp.Matrix([G.diff(q) for q in (x, y, z)]); k = sp.symbols('k')
print('(a) plan:', sp.expand(n.subs({x: 1, y: 1, z: 1}).dot(sp.Matrix([x-1, y-1, z-1]))/2), '= 0')
print('(b)', [(sl[x], sl[y], sl[z]) for sl in sp.solve(list(n - k*sp.Matrix([2, 2, 1])) + [G - 4], [x, y, z, k], dict=True)])
