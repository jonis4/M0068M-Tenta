# M0055M_2026-01-13_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
def li(X, Y, a, b): return sp.integrate(-Y*sp.diff(X, t) + X*sp.diff(Y, t), (t, a, b))
print('(a) A->B =', li(1 - t, t, 0, 1))
pts = [(1, 0), (0, 1), (-1, 0), (0, -1), (1, 0)]
tot = sum(li(p[0] + t*(q[0]-p[0]), p[1] + t*(q[1]-p[1]), 0, 1) for p, q in zip(pts, pts[1:])); print('(b) sluten =', tot)
