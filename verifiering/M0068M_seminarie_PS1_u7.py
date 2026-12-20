# M0068M_seminarie_PS1_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
T = 5*x**3 - 6*x*y; g = [T.diff(q).subs({x: 2, y: 2}) for q in (x, y)]; print('T(P) =', T.subs({x: 2, y: 2}), ' grad =', g, ' (c) ±', [g[1], -g[0]])
