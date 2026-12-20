# M0055M_2024-03-14_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
k = sp.symbols('k'); G = x**2 + 9*y**2 + 4*z**2 - 17
sol = sp.solve([2*x - k*1, 18*y - 0, 8*z - k*(-8), G], [x, y, z, k], dict=True); print([(sl[x], sl[y], sl[z]) for sl in sol])
