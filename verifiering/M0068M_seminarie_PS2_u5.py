# M0068M_seminarie_PS2_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (x**2 + y)*sp.exp(-x**2 - 4*y**2); H = sp.hessian(f, (x, y))
eqs = [sp.simplify(f.diff(x)*sp.exp(x**2 + 4*y**2)), sp.simplify(f.diff(y)*sp.exp(x**2 + 4*y**2))]
for sl in sp.solve(eqs, [x, y], dict=True):
    ev = [float(e) for e in H.subs(sl).eigenvals()]; print((sl[x], sl[y]), [round(e, 3) for e in ev], 'f =', sp.simplify(f.subs(sl)))
