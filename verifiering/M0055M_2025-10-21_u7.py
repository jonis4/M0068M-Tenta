# M0055M_2025-10-21_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
rr = sp.Matrix([u - v**2/2, v + u**2/2, u*v]); N = sp.expand(rr.diff(u).cross(rr.diff(v))); print('(a) r_u x r_v =', list(N))
I = sp.integrate(sp.integrate(sp.expand(rr[2]*N[2]).subs({u: r*sp.cos(th), v: r*sp.sin(th)})*r, (r, 0, 1)), (th, 0, 2*sp.pi)); print('(b) flöde =', sp.simplify(I))
