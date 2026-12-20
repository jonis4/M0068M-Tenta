# M0055M_2025-03-13_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
zz = sp.symbols('zz', positive=True)
A = lambda zv: integrate.dblquad(lambda yy, xx: 1.0 if xx + yy >= zv else 0.0, 1, zv, 1, zv, epsabs=1e-6)[0] if zv > 1 else 0
print('(a) numerisk area vid z = 1.5, 2.5:', A(1.5), A(2.5), ' formel:', 0.5**2, 1.5**2 - 0.5**2/2)
rng = np.random.default_rng(0); N = 4000000; X, Y, Z = rng.uniform(1, 3, N), rng.uniform(1, 3, N), rng.uniform(1, 3, N)
ins = (X <= Z) & (Y <= Z) & (X + Y >= Z); print('(b) Monte Carlo volym =', ins.mean()*8, ' jfr 15/6 =', 15/6)
