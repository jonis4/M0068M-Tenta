# M0068M_2026-10-20_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**2*(1-y) + y**2
c = [(sl[x], sl[y]) for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True)]
c = [(a, b) for a, b in c if 0 < b < a < 2] + [(0, 0), (2, 0), (2, 2)]
for g, var, rng, mk in [(f.subs(y, 0), x, (0, 2), lambda q: (q, 0)), (f.subs(x, 2), y, (0, 2), lambda q: (2, q)), (f.subs(y, x), x, (0, 2), lambda q: (q, q))]:
    c += [mk(q) for q in sp.solve(g.diff(var), var) if q.is_real and rng[0] <= q <= rng[1]]
vals = sorted({(f.subs({x: a, y: b}), (a, b)) for a, b in c}, key=lambda q: float(q[0])); print(vals)
