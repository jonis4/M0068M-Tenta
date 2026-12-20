# M0068M_2026-08-27_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# volym mellan z = 18-2x^2-5y^2 och z = 2+2x^2-y^2: numerisk 2D-integral över {övre >= undre} i kartesiska koordinater
d = (18-2*x**2-5*y**2) - (2+2*x**2-y**2)
print('skillnad =', sp.factor(d))
V = sp.integrate(sp.integrate(sp.factor(d), (y, -sp.sqrt(4-x**2), sp.sqrt(4-x**2))), (x, -2, 2))
print('volym =', sp.simplify(V))
