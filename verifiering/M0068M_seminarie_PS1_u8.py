# M0068M_seminarie_PS1_u8
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**2/(1 + x*y); g = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 1, y: 1}); w = sp.Matrix([1, -1]); print('D =', sp.simplify(g.dot(w/w.norm())))
