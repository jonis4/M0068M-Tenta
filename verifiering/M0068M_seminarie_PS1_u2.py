# M0068M_seminarie_PS1_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = sp.Rational(1, 2) + sp.sqrt(3)/2*sp.cos(t), sp.sqrt(sp.Rational(1, 2))*sp.sin(t)
print('kontroll av en parametrisering: (2x-1)^2 + 6y^2 - 3 =', sp.simplify((2*X - 1)**2 + 6*Y**2 - 3))
