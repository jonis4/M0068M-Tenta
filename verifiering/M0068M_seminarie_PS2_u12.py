# M0068M_seminarie_PS2_u12
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
l = sp.symbols('l'); f = x**2 + y**2 + 3*(z - 1)**2; g = x**2/4 + y**2 + z**2 - 4
vals = set()
for sl in sp.solve([f.diff(q) - l*g.diff(q) for q in (x, y, z)] + [g], [x, y, z, l], dict=True):
    if all(sl[q].is_real for q in (x, y, z)): vals.add((sp.nsimplify(f.subs(sl)), (sl[x], sl[y], sl[z])))
print(sorted(vals, key=lambda q: float(q[0])))
