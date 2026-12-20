# M0068M_seminarie_PS3a_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('numeriskt (given ordning) =', integrate.dblquad(lambda yy, xx: xx*np.cos(yy**2), 0, 3, lambda xx: xx**2, lambda xx: 9)[0], ' jfr sin(81)/4 =', np.sin(81)/4)
