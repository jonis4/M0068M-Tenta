# M0055M_2025-10-21_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.exp(x*y)/(1 + z**2); g = sp.Matrix([f.diff(q) for q in (x, y, z)]).subs({x: 2, y: 0, z: 1})
print('(a) grad f(P), P=(2,0,1):', list(g), ' (b) (1,0,0).g =', g.dot(sp.Matrix([1, 0, 0])), ' (0,1,2).g =', g.dot(sp.Matrix([0, 1, 2])))
