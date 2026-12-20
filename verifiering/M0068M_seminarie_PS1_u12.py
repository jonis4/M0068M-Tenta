# M0068M_seminarie_PS1_u12
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a1, a2 = sp.symbols('a1 a2')
for f in [sp.exp(a1)*sp.sin(a2) + a1**2*a2**3, sp.cos(a1*a2) + a2**4]:
    g = f.subs({a1: 2*x + 3*y, a2: x*y}); D = lambda *q: sp.diff(f, *q).subs({a1: 2*x + 3*y, a2: x*y})
    ratt = D(a2) + 6*D(a1, a1) + (2*x + 3*y)*D(a1, a2) + x*y*D(a2, a2)
    officiell = D(a1) + 6*D(a1, a1) + (2*x + 3*y)*D(a1, a2) + x*y*D(a2, a2)
    print('g_xy - (f2 + 6f11 + (2x+3y)f12 + xy f22) =', sp.simplify(g.diff(x, y) - ratt), '  med f1 (officiell sista rad):', 'noll' if sp.simplify(g.diff(x, y) - officiell) == 0 else 'EJ noll')
