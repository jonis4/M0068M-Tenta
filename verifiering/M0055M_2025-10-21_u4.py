# M0055M_2025-10-21_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('(a) given ordning =', sp.simplify(sp.integrate(sp.exp(x)/sp.sqrt(y), (y, x**2, 4), (x, 0, 2))))
I = integrate.dblquad(lambda yy, xx: xx*np.exp(yy**2), 0, 2, lambda xx: xx**2, lambda xx: 4)[0]; print('(b) numeriskt (given ordning) =', I, ' jfr (e^16 - 1)/4 =', (np.exp(16) - 1)/4)
