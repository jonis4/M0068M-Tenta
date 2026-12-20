# M0068M_seminarie_PS1_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = t**3 - 4*t, t**2; ts = [q for q in sp.solve(Y - 1, t) if X.subs(t, q) == 3]; print('t =', ts, ' v =', [X.diff(t).subs(t, ts[0]), Y.diff(t).subs(t, ts[0])])
