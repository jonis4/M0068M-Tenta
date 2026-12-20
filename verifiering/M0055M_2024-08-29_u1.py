# M0055M_2024-08-29_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
G = x*z**2 - 2*x*y*z + y**2; P = {x: 1, y: 2, z: 1}; n1 = sp.Matrix([G.diff(q) for q in (x, y, z)]).subs(P); n2 = sp.Matrix([0, 1, -2])
print('G(P) =', G.subs(P), ' (a) n =', list(n1), ' plan:', sp.expand(n1.dot(sp.Matrix([x-1, y-2, z-1]))), '= 0', ' (b) v =', list(n1.cross(n2)))
