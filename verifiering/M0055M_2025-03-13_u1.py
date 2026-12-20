# M0055M_2025-03-13_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**3 + 4*x*z - 3*y**2; g = sp.Matrix([f.diff(q) for q in (x, y, z)]).subs({x: 1, y: 1, z: 1}); w = sp.Matrix([2, -2, 1])
print('(a)', list(g), ' (b)', g.dot(w)/w.norm())
