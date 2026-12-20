# M0055M_2025-01-14_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = 4*x**2 - 3*x*y + y**2; n = sp.Matrix([F.diff(x), F.diff(y)]).subs({x: 2, y: 5})
print('F(P) =', F.subs({x: 2, y: 5}), ' n =', list(n), ' v =', [-n[1], n[0]], ' linje:', sp.expand(n.dot(sp.Matrix([x-2, y-5]))), '= 0')
