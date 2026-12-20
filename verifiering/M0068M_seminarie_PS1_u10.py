# M0068M_seminarie_PS1_u10
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a1, a2 = sp.symbols('a1 a2')
for f in [sp.exp(a1)*sp.sin(a2) + a1**2*a2**3, sp.cos(a1*a2)]:
    X, Y = r*sp.cos(th), r*sp.sin(th); zz = f.subs({a1: X, a2: Y}); D = lambda q: sp.diff(f, q).subs({a1: X, a2: Y})
    print('z_th - (-r sin f1 + r cos f2) =', sp.simplify(zz.diff(th) - (-r*sp.sin(th)*D(a1) + r*sp.cos(th)*D(a2))), '  z_r - (cos f1 + sin f2) =', sp.simplify(zz.diff(r) - (sp.cos(th)*D(a1) + sp.sin(th)*D(a2))))
