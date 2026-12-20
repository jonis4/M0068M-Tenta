# M0068M_seminarie_PS5_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y, Z = 2*sp.sin(ph)*sp.cos(th), 2*sp.sin(ph)*sp.sin(th), 2*sp.cos(ph); F = sp.Matrix([X**3, -Y**2*Z, Y*Z**2 - 2*X**2*Z]); n = sp.Matrix([X, Y, Z])/2
print('direkt flöde (utan Gauss) =', sp.simplify(sp.integrate(sp.expand(F.dot(n)*4*sp.sin(ph)), (th, 0, 2*sp.pi), (ph, 0, sp.pi))))
