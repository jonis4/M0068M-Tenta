# M0068M_seminarie_PS2_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.log(x + y) + x**2 - y; h, k = sp.symbols('h k'); e = sp.expand(sp.series(sp.series(f.subs({x: -sp.Rational(1, 2) + h, y: sp.Rational(3, 2) + k}), h, 0, 3).removeO(), k, 0, 3).removeO())
print('p =', sum(c*h**i*k**j for (i, j), c in sp.Poly(e, h, k).terms() if i + j <= 2))
