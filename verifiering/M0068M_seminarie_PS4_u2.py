# M0068M_seminarie_PS4_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
curl = lambda F: [sp.simplify(F[2].diff(y)-F[1].diff(z)), sp.simplify(F[0].diff(z)-F[2].diff(x)), sp.simplify(F[1].diff(x)-F[0].diff(y))]

A, B = sp.symbols('A B'); F = sp.Matrix([A*x*y - z**3, x**2, B*x*z**2]); print(sp.solve(curl(F), [A, B]))
phi = x**2*y - x*z**3; print('potential x^2 y - x z^3:', [sp.simplify(phi.diff(q) - Fi) for q, Fi in zip((x, y, z), F.subs({A: 2, B: -3}))])
