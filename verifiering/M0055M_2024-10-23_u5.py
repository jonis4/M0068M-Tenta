# M0055M_2024-10-23_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = x**2 + y*z + 1   # godtycklig testfunktion: alla tre ordningarna ska ge samma värde
Ia = sp.integrate(f, (z, 0, 1 - y), (y, x**2, 1), (x, -1, 1))
Ib = sp.integrate(f, (z, 0, 1 - y), (x, -sp.sqrt(y), sp.sqrt(y)), (y, 0, 1))
Ic = sp.integrate(f, (y, x**2, 1 - z), (x, -sp.sqrt(1 - z), sp.sqrt(1 - z)), (z, 0, 1))
print('(a), (b), (c) med testfunktion:', sp.simplify(Ia), sp.simplify(Ib), sp.simplify(Ic))
