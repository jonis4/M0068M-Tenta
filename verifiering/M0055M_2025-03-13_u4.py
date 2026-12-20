# M0055M_2025-03-13_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**2*y + 1
Ia = sp.integrate(f, (y, 4/(x + 1), 7 - 2*x), (x, -sp.Rational(1, 2), 3)); Ib = sp.integrate(f, (x, 4/y - 1, (7 - y)/2), (y, 1, 8))
print('testfunktion, (a) och (b):', sp.simplify(Ia), sp.simplify(Ib), ' skärningar:', sp.solve([y - 4/(x + 1), y - 7 + 2*x], [x, y]))
