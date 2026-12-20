# M0068M_seminarie_PS3b_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# skivning i z utan variabelbyte: tvärsnittet är en ellips med halvaxlar 4*sqrt(1+z^2/4) och 3*sqrt(1+z^2/4)
A = sp.pi*12*(1 + z**2/4); Vs = sp.integrate(A, (z, 0, 1)); M = sp.integrate(z*A, (z, 0, 1)); print('|S| =', Vs, ' z* =', sp.simplify(M/Vs))
