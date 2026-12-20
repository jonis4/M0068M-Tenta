# M0068M_seminarie_PS4_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = -1 + 2*t, 3*t; print('=', sp.integrate(Y**2*X.diff(t) + (X*Y + Y)*Y.diff(t), (t, 0, 1)))
