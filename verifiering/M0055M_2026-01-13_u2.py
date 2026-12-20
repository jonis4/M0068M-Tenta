# M0055M_2026-01-13_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = 4*x*y - 2*y**2 - x**4; H = sp.hessian(f, (x, y))
for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    ev = list(H.subs(sl).eigenvals()); print((sl[x], sl[y]), [float(e) for e in ev])
