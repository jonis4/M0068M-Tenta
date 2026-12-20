# M0055M_2025-03-13_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
pts = [(-1, 0), (0, -1), (1, 1), (-1, 0)]; tot = 0
for p, q in zip(pts, pts[1:]):
    X = p[0] + t*(q[0]-p[0]); Y = p[1] + t*(q[1]-p[1]); tot += sp.integrate(X*Y*X.diff(t) + (X**2 + 3*X)*Y.diff(t), (t, 0, 1))
print('direkt (A -> B -> P -> A) =', tot)
