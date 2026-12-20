# M0055M_2025-03-13_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
l = sp.symbols('l'); f = x**2; g = 17*x**2 + 12*x*y + 8*y**2 - 100
for sl in sp.solve([f.diff(x) - l*g.diff(x), f.diff(y) - l*g.diff(y), g], [x, y, l], dict=True):
    if sl[x].is_real and sl[y].is_real: print((sp.nsimplify(sl[x]), sp.nsimplify(sl[y])), 'f =', sp.nsimplify(sp.simplify(f.subs(sl))))
