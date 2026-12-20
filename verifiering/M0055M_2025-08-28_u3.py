# M0055M_2025-08-28_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a1, a2 = sp.symbols('a1 a2')
for f in [sp.exp(a1)*sp.sin(a2) + a1**3*a2**2, sp.cos(a1*a2) + a2**3*a1]:
    U, W = sp.exp(x)*sp.cos(y), sp.exp(x)*sp.sin(y); g = f.subs({a1: U, a2: W}); D = lambda *q: sp.diff(f, *q).subs({a1: U, a2: W})
    print('g_x - formel =', sp.simplify(g.diff(x) - (U*D(a1) + W*D(a2))), '  g_xx - formel =', sp.simplify(g.diff(x, 2) - (U*D(a1) + W*D(a2) + U**2*D(a1, a1) + 2*U*W*D(a1, a2) + W**2*D(a2, a2))))
