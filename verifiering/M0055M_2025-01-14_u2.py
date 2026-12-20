# M0055M_2025-01-14_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a1, a2 = sp.symbols('a1 a2')
for f in [sp.exp(a1)*sp.sin(a2) + a1**3*a2**2, sp.cos(a1*a2) + a2**3*a1]:
    g = f.subs({a1: x, a2: x**2*y}); D = lambda *w: sp.diff(f, *w).subs({a1: x, a2: x**2*y})
    print('g_x - formel =', sp.simplify(g.diff(x) - (D(a1) + 2*x*y*D(a2))), '  g_xy - formel =', sp.simplify(g.diff(x, y) - (x**2*D(a1, a2) + 2*x*D(a2) + 2*x**3*y*D(a2, a2))))
