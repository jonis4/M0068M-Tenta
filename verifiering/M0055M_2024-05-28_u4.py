# M0055M_2024-05-28_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
def tri_int(fexpr, A, B, C):
    """Integral över triangel ABC via affin parametrisering (oberoende av uppdelning)."""
    a, b = sp.symbols('a b', nonnegative=True)
    X = A[0] + a*(B[0]-A[0]) + b*(C[0]-A[0]); Y = A[1] + a*(B[1]-A[1]) + b*(C[1]-A[1])
    J = abs((B[0]-A[0])*(C[1]-A[1]) - (C[0]-A[0])*(B[1]-A[1]))
    return sp.simplify(sp.integrate(sp.integrate(fexpr.subs({x: X, y: Y})*J, (b, 0, 1-a)), (a, 0, 1)))

print('(a) =', tri_int(3*x - 2*y, (0, 0), (1, 0), (0, 1)), '  (b) =', tri_int(3*x - 2*y, (0, 0), (4, 1), (2, 3)))
