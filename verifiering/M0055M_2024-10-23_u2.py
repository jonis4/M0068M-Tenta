# M0055M_2024-10-23_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.sqrt(2*x + 3*y); g = sp.Matrix([f.diff(x), f.diff(y)]); P = {x: -1, y: 2}
print('(a) grad(P) =', list(g.subs(P)), ' (c) p =', sp.expand(f.subs(P) + g.subs(P)[0]*(x + 1) + g.subs(P)[1]*(y - 2)))
