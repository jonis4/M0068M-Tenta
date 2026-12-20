# M0068M_seminarie_PS1_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
n1 = sp.Matrix([2*x, 2*y, 2*z]).subs({x: 1, y: -1, z: 0}); n2 = sp.Matrix([2*x, -2*y, -1]).subs({x: 1, y: -1, z: 0}); print('v =', list(n1.cross(n2)))
