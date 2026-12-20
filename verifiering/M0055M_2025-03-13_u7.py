# M0055M_2025-03-13_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([z, 0, x**2 + 2*z]); print('(a) div =', sum(F[i].diff(q) for i, q in enumerate((x, y, z))))
Z = (1 - x**2 - y**2)/2; N = sp.Matrix([-Z.diff(x), -Z.diff(y), 1]); print('(b) N =', list(N))
I = sp.integrate(sp.simplify(F.subs(z, Z).dot(N).subs({x: r*sp.cos(th), y: r*sp.sin(th)})*r), (r, 0, 1), (th, 0, 2*sp.pi)); print('(c) direkt =', sp.simplify(I))
