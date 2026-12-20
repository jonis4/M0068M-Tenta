# M0055M_2024-05-28_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = 2*sp.log(x) + sp.log(y) - 4*x - y; H = sp.hessian(f, (x, y))
for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    if not all(sl[q].is_real for q in (x, y)): continue
    ev = [complex(e).real for e in H.subs(sl).eigenvals()]
    print((sl[x], sl[y]), 'egenvärden', [round(e, 4) for e in ev], '->', 'min' if min(ev) > 0 else 'max' if max(ev) < 0 else 'sadel' if min(ev) < 0 < max(ev) else '?')
