# M0055M_2024-03-14_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
rr = sp.Matrix([s + t, s*t, s - t]); N = rr.diff(s).cross(rr.diff(t)); print('(a) r_s x r_t =', list(sp.expand(N)), '(byt tecken om y-komp < 0)')
N = N if N[1].subs({s: 0, t: 0}) > 0 else -N
F = sp.Matrix([-rr[1], rr[0], rr[2]]); print('(b) flöde =', sp.integrate(sp.expand(F.dot(N)), (s, -1, 1), (t, -1, 1)))
