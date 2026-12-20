# M0055M_2025-08-28_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('(a) =', sp.integrate(x**2, (x, y, 1), (y, 0, 1)))
I = integrate.dblquad(lambda xx, yy: xx**2/np.sqrt(1 + 3*xx*yy), 0, 1, lambda yy: yy, lambda yy: 1)[0]; print('(b) numeriskt (given ordning) =', I, ' jfr 5/27 =', 5/27)
