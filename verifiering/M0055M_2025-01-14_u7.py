# M0055M_2025-01-14_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
c = sp.symbols('c'); rr = sp.Matrix([sp.sin(s)*sp.cos(t), sp.sin(s)*sp.sin(t), sp.cos(s)]); N = sp.simplify(rr.diff(s).cross(rr.diff(t)))
print('(a) r_s x r_t =', list(N)); print('(b) flöde =', sp.simplify(sp.integrate(sp.Matrix([0, 0, c]).dot(N), (s, 0, sp.pi/3), (t, 0, 2*sp.pi))))
