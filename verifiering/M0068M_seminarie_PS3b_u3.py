# M0068M_seminarie_PS3b_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
I = sp.integrate(sp.integrate(r*sp.cos(th)*r*sp.sin(th) + z, (z, 0, 1 - r))*r, (r, 0, 1), (th, 0, 2*sp.pi)); print('=', sp.simplify(I))
