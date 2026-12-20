# M0055M_2025-05-28_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a = sp.symbols('a', positive=True)
w = sp.sqrt(a**2 - x**2)   # halva basen i snittet x = konst.
V = 2*sp.integrate(sp.integrate(sp.sqrt(3)*(w - y), (y, 0, w)), (x, -a, a))   # höjd sqrt3*(w - |y|), symmetri i y
print('(a) area liksidig triangel med sida L =', sp.simplify(sp.sqrt(3)/2*sp.Symbol('L')*sp.Symbol('L')/2), ' (c) volym =', sp.simplify(V))
