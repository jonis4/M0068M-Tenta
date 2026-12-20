# M0068M_seminarie_PS3a_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
I = integrate.dblquad(lambda yy, xx: (xx + yy)/(xx**2 + yy**2)**1.5 if 1 <= xx**2 + yy**2 <= 4 else 0.0, -2, 2, 0, 2, epsabs=1e-7)[0]
print('numeriskt (kartesiskt) =', I)
