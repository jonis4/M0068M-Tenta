# M0068M_seminarie_PS1_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = 3*x**2 + x*y + y**2; n = [f.diff(q).subs({x: -1, y: 1}) for q in (x, y)]; print('f(P) =', f.subs({x: -1, y: 1}), ' n =', n, ' v =', [-n[1], n[0]])
