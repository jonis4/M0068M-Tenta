# M0055M_2024-01-09_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([3*x**2 + y**2, 2*x*y]); print('(a) F2_x - F1_y =', sp.simplify(F[1].diff(x) - F[0].diff(y)))
X = 3*t*(2*t - 1) + (t - 1)**2; Y = t*(2*t - 1) + 2*(t - 1)**2
I = sp.integrate(sp.expand(F[0].subs({x: X, y: Y})*X.diff(t) + F[1].subs({x: X, y: Y})*Y.diff(t)), (t, 0, 1))
print('(b) direkt =', I, ' (start, slut) =', (X.subs(t, 0), Y.subs(t, 0)), (X.subs(t, 1), Y.subs(t, 1)))
