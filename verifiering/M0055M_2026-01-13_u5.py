# M0055M_2026-01-13_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
V1 = sp.integrate(sp.integrate(sp.integrate(1, (z, x, 1)), (y, 0, sp.sqrt(x))), (x, 0, 1))
V2 = sp.integrate(sp.integrate(sp.integrate(1, (x, y**2, z)), (y, 0, sp.sqrt(z))), (z, 0, 1))
print('(a) volym =', V1, '  (b) med gränser y^2 <= x <= z: volym =', V2)
