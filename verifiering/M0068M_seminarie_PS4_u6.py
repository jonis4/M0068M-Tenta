# M0068M_seminarie_PS4_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
pts = [(0, 0), (1, 3), (-2, 1), (0, 0)]; tot = 0
for p, q in zip(pts, pts[1:]):
    X = p[0] + t*(q[0]-p[0]); Y = p[1] + t*(q[1]-p[1]); tot += sp.integrate((X - Y)*X.diff(t) + (X + Y)*Y.diff(t), (t, 0, 1))
print('direkt (moturs 0 -> (1,3) -> (-2,1)) =', tot)
