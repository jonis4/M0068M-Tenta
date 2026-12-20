# M0055M_2024-08-29_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
V = sp.integrate(1, (z, 0, 1 - y), (y, x**2, 1), (x, -1, 1)); print('volym =', V)
