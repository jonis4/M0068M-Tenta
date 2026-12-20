# M0055M_2024-08-29_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
P = y - 2*x*sp.exp(y - x**2); Q = x**2 + sp.exp(y - x**2); Y = 2*x - x**2
I = sp.integrate(sp.simplify(P.subs(y, Y) + Q.subs(y, Y)*Y.diff(x)), (x, 0, 2)); print('direkt =', sp.simplify(I), '~', float(I), ' jfr e^-4 - 7/3 =', float(sp.exp(-4) - sp.Rational(7, 3)))
