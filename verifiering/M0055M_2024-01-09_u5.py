# M0055M_2024-01-09_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# (b) kontroll att den officiella itererade integralen beskriver U: volym med två olika ordningar
V1 = sp.integrate(1, (z, x + y, 1), (y, 0, 1 - x), (x, 0, 1)); V2 = sp.integrate(1, (y, 0, z - x), (x, 0, z), (z, 0, 1))
print('(b) volym (officiell ordning) =', V1, ' (annan ordning) =', V2, '  (a) ej-verifierbar (tolkning: total massa)')
