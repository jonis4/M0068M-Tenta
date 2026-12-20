# M0055M_2024-03-14_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x*y - x - 3*y; c = [(0, 0), (5, 0), (0, 5)]
c += [(sl[x], sl[y]) for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True)]
for g, var, mk in [(f.subs(y, 0), x, lambda q: (q, 0)), (f.subs(x, 0), y, lambda q: (0, q)), (f.subs(y, 5 - x), x, lambda q: (q, 5 - q))]:
    c += [mk(q) for q in sp.solve(g.diff(var), var)]
c = [(a, b) for a, b in c if a >= 0 and b >= 0 and a + b <= 5]
print(sorted({(f.subs({x: a, y: b}), (a, b)) for a, b in c}, key=lambda q: q[0]))
