# M0068M_2026-10-20_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# direkt ytintegral över halvsfären (sfäriska koordinater), normal = (x,y,z)/2 * dS, dS = 4 sin(ph)
X, Y, Z = 2*sp.sin(ph)*sp.cos(th), 2*sp.sin(ph)*sp.sin(th), 2*sp.cos(ph)
F = sp.Matrix([X*Z, Y*Z - Y, Z + 1]); n = sp.Matrix([X, Y, Z]) / 2
I = sp.integrate(sp.simplify(F.dot(n)*4*sp.sin(ph)), (th, 0, 2*sp.pi), (ph, 0, sp.pi/2))
print('direkt flöde =', sp.simplify(I))
