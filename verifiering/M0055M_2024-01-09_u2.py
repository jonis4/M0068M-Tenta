# M0055M_2024-01-09_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = x**2 - 2*x*y + 2*y**2; n = sp.Matrix([F.diff(x), F.diff(y)]).subs({x: 3, y: 1})
print('(a) normal', list(n), ' linje:', sp.expand(n.dot(sp.Matrix([x-3, y-1]))), '= 0')

l = sp.symbols('l'); f = 2*x - y; g = x**2 - 2*x*y + 2*y**2 - 5
for sl in sp.solve([f.diff(x) - l*g.diff(x), f.diff(y) - l*g.diff(y), g], [x, y, l], dict=True):
    if sl[x].is_real and sl[y].is_real: print((sp.nsimplify(sl[x]), sp.nsimplify(sl[y])), 'f =', sp.nsimplify(sp.simplify(f.subs(sl))))
