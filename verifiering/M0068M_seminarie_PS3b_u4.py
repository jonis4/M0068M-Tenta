# M0068M_seminarie_PS3b_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
I = sp.integrate(R*sp.cos(ph)*R*sp.sin(ph)*R**2*sp.sin(ph), (R, 0, 1), (ph, 0, sp.pi/2), (th, 0, 2*sp.pi)); print('= (sfäriska koord.)', sp.simplify(I))
