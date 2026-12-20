# M0055M_2025-08-28_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
Ia = integrate.tplquad(lambda xx, yy, zz: max(xx, yy, zz), 0, 1, 0, lambda zz: zz, 0, lambda zz, yy: zz)[0]
Ib = integrate.tplquad(lambda xx, yy, zz: max(xx, yy, zz), 0, 1, 0, 1, 0, 1, epsabs=1e-7)[0]
print('(a) numeriskt =', Ia, ' (b) numeriskt =', Ib)
