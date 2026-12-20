# M0055M_2024-05-28_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (x - y)/(x*y + 2); g = sp.Matrix([f.diff(x), f.diff(y)]); P = {x: 1, y: -1}
print('(a) grad =', [sp.factor(q) for q in g], ' (b) -grad(P) =', list(-g.subs(P)))
p = f.subs(P) + g.subs(P)[0]*(x - 1) + g.subs(P)[1]*(y + 1); print('(c) p =', sp.expand(p))
