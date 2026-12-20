# M0055M_2024-03-14_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
I = sp.integrate(sp.integrate(y*sp.exp(x*y), (y, 1, 1/x)), (x, sp.Rational(1, 2), 1))   # given ordning (y inre)
print('I =', sp.simplify(I), '~', float(I), ' jfr 2e^(1/2) - e =', float(2*sp.exp(sp.Rational(1, 2)) - sp.E))
