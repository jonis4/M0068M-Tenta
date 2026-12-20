# M0068M_seminarie_PS5_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
A = sp.integrate(sp.sqrt(1 + r**2)*r, (r, 0, 1), (th, 0, 2*sp.pi)); print('area =', sp.simplify(A), '~', float(A))
