# M0068M_2026-10-20_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (4-x**2-y**2)*sp.exp(x+y)
g = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 0, y: 1}); print('(a) u =', list(sp.simplify(g/g.norm())), ' max =', sp.simplify(g.norm()))
H = sp.hessian(f, (x, y))
for sl in sp.solve([sp.simplify(f.diff(x)*sp.exp(-x-y)), sp.simplify(f.diff(y)*sp.exp(-x-y))], [x, y], dict=True):
    ev = [sp.simplify(e) for e in H.subs(sl).eigenvals()]; print('(b)', (sl[x], sl[y]), [float(e) for e in ev], ' f =', sp.simplify(f.subs(sl)))
