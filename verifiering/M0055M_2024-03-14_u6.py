# M0055M_2024-03-14_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = 1 + 2*sp.cos(t), sp.sin(t)
I = sp.integrate(sp.expand(X*Y*X.diff(t) + (X + Y)**2*Y.diff(t)), (t, 0, 2*sp.pi)); print('direkt =', sp.simplify(I))
