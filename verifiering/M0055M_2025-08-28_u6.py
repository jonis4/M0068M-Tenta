# M0055M_2025-08-28_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = sp.cos(t), sp.sin(t); print('direkt =', sp.integrate(sp.expand(2*X**2*Y*X.diff(t) + (X - Y)**3*Y.diff(t)), (t, 0, 2*sp.pi)))
