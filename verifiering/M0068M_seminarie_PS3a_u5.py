# M0068M_seminarie_PS3a_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('=', sp.integrate(sp.integrate(2*x*y, (y, 0, sp.sqrt(9 - x**2))), (x, 0, 3)))
