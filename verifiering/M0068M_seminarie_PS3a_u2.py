# M0068M_seminarie_PS3a_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**2*y + 1; print(sp.simplify(sp.integrate(f, (y, 4/(x + 1), 7 - 2*x), (x, -sp.Rational(1, 2), 3)) - sp.integrate(f, (x, 4/y - 1, (7 - y)/2), (y, 1, 8))))
