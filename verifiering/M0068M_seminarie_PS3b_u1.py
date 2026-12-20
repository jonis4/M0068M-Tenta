# M0068M_seminarie_PS3b_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('volym =', sp.integrate(1, (z, y, 1), (y, x, 1), (x, 0, 1)))
