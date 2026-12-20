# M0068M_seminarie_PS5_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
rr = sp.Matrix([s*sp.cos(t), s*sp.sin(t), s**2]); N = sp.simplify(rr.diff(s).cross(rr.diff(t))); print('(a) N =', list(N), ' (b) |N| =', sp.simplify(N.norm()), ' (c) neg z: -N')
