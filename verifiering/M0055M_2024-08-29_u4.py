# M0055M_2024-08-29_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
I = sp.integrate(sp.Min(x, y), (x, 0, 1), (y, 0, 1)); print('symboliskt =', I)
print('numeriskt =', integrate.dblquad(lambda xx, yy: min(xx, yy), 0, 1, 0, 1)[0])
