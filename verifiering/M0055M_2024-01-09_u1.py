# M0055M_2024-01-09_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = z**3 + x*y**2 + x*z; g = 2*x - y + 3*z; P = {x: 0, y: 1, z: 2}
gf = sp.Matrix([f.diff(q) for q in (x, y, z)]).subs(P); gg = sp.Matrix([g.diff(q) for q in (x, y, z)])
print('(a)', list(gf), ' (b)', sp.simplify(gf.dot(gg)/gg.norm()), ' (c) v =', list(gf.cross(gg)), 'v.gf =', gf.cross(gg).dot(gf), 'v.gg =', gf.cross(gg).dot(gg))
