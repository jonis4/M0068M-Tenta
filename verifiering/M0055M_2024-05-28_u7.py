# M0055M_2024-05-28_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
Z = 2 - x**2 - 2*y**2; N = sp.Matrix([-Z.diff(x), -Z.diff(y), 1]); print('(a) N =', list(N))
F = sp.Matrix([x, y, 2*z]).subs(z, Z); integrand = sp.simplify(F.dot(N)); print('    F.N =', integrand)
print('    projektion: x^2 <= Z  <=>', sp.simplify(Z - x**2), '>= 0')
I = sp.integrate(sp.integrate(integrand.subs({x: r*sp.cos(th), y: r*sp.sin(th)})*r, (r, 0, 1)), (th, 0, 2*sp.pi)); print('(b) flöde =', sp.simplify(I))
A = integrate.dblquad(lambda rr, tt: np.sqrt(4*(rr*np.cos(tt))**2 + 16*(rr*np.sin(tt))**2 + 1)*rr, 0, 2*np.pi, 0, 1)[0]
print('(c) area (numeriskt) =', A, ' integrand sqrt(4x^2 + 16y^2 + 1)')
