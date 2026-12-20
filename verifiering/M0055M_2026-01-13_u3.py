# M0055M_2026-01-13_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
l = sp.symbols('l'); f = 2*x + y - 2*z; L = f - l*(x**2 + y**2 + z**2 - 9)
for sl in sp.solve([L.diff(q) for q in (x, y, z, l)], [x, y, z, l], dict=True):
    print((sl[x], sl[y], sl[z]), 'f =', f.subs(sl))
