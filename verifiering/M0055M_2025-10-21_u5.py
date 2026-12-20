# M0055M_2025-10-21_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
V = sp.integrate((r**2)*r, (r, 0, 2), (th, 0, 2*sp.pi)); I = sp.integrate(sp.integrate(r*sp.cos(th) + r*sp.sin(th) + z, (z, 0, r**2))*r, (r, 0, 2), (th, 0, 2*sp.pi))
print('(a) volym =', V, ' (b) =', sp.simplify(I))
