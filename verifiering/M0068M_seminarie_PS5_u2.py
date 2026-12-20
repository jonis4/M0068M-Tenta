# M0068M_seminarie_PS5_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
curl = lambda F: [sp.simplify(F[2].diff(y)-F[1].diff(z)), sp.simplify(F[0].diff(z)-F[2].diff(x)), sp.simplify(F[1].diff(x)-F[0].diff(y))]

print('(a)', curl(sp.Matrix([y - 2*z, 2*x - 3*z, 4*y + 3*x])), ' (b)', curl(sp.exp(y + 2*z)*sp.Matrix([1, x, 2*x])))
