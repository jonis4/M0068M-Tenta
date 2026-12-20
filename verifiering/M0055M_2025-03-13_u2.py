# M0055M_2025-03-13_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.log(x + y) + x**2 - y; h, k = sp.symbols('h k')
ser = sp.series(sp.series(f.subs({x: -sp.Rational(1, 2) + h, y: sp.Rational(3, 2) + k}), h, 0, 3).removeO(), k, 0, 3).removeO()
p2 = sum(term for term in sp.Poly(sp.expand(ser), h, k).terms() and [sp.expand(ser)] )
P = sp.Poly(sp.expand(ser), h, k); p2 = sum(cf*h**e[0]*k**e[1] for e, cf in P.terms() if sum(e) <= 2)
print('p =', sp.simplify(p2), ' jfr -5/4 + (h^2 - 2hk - k^2)/2:', sp.simplify(p2 - (-sp.Rational(5, 4) + (h**2 - 2*h*k - k**2)/2)))
