# M0068M_seminarie_PS5_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y, Z = sp.sin(ph)*sp.cos(th), sp.sin(ph)*sp.sin(th), sp.cos(ph); F = sp.Matrix([X, -Z, Y]); n = sp.Matrix([X, Y, Z])
print('flöde =', sp.simplify(sp.integrate(sp.simplify(F.dot(n)*sp.sin(ph)), (th, 0, 2*sp.pi), (ph, 0, sp.pi/2))))
