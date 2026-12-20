# M0068M_seminarie_PS3b_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
V = sp.integrate(sp.integrate(8 - 2*x**2 - 4*y**2, (y, -sp.sqrt((4 - x**2)/2), sp.sqrt((4 - x**2)/2))), (x, -2, 2)); print('volym =', sp.simplify(V))
