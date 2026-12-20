# M0055M_2024-05-28_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('(a)', sp.solve([x**2 + y**2 + (z - 1)**2 - 1 - (x**2 + y**2 + z**2 - 1)], [z]), '-> z = 1/2, x^2+y^2 = 1 - 1/4 = 3/4')
V = sp.integrate((sp.sqrt(1 - r**2) - (1 - sp.sqrt(1 - r**2)))*r, (r, 0, sp.sqrt(3)/2))*2*sp.pi   # cylindriska koord.
print('(b) volym =', sp.simplify(V))
