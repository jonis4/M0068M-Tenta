# M0055M_2025-01-14_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('(a) skärning:', sp.simplify((x**2 + 3*y**2) - (8 - x**2 - y**2)), '= 0  <=>  x^2/4 + y^2/2 = 1')
V = sp.integrate(sp.integrate(8 - 2*x**2 - 4*y**2, (y, -sp.sqrt((4 - x**2)/2), sp.sqrt((4 - x**2)/2))), (x, -2, 2))
print('(b) volym (kartesiska koord.) =', sp.simplify(V))
