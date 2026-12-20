# M0068M_seminarie_PS5_u8
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = sp.cos(t), sp.sin(t); Z = X*Y; F = sp.Matrix([x*z + y, -(x + y*z), y**2 - x**2]).subs({x: X, y: Y, z: Z})
print('direkt kurvintegral (utan Stokes) =', sp.simplify(sp.integrate(sp.expand(F.dot(sp.Matrix([X, Y, Z]).diff(t))), (t, 0, 2*sp.pi))))
