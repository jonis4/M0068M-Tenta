# M0055M_2025-05-28_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
G = x**2 + 3*y**2 + 3*z**2; n1 = sp.Matrix([G.diff(q) for q in (x, y, z)]).subs({x: 2, y: 1, z: -1})/2; n2 = sp.Matrix([1, 2, 4])
print('G(P) =', G.subs({x: 2, y: 1, z: -1}), ' (a) plan:', sp.expand(n1.dot(sp.Matrix([x-2, y-1, z+1]))), '= 0', ' (b) v =', list(n1.cross(n2)), ' P i planet:', 2 + 2 - 4)
