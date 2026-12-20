# M0055M_2024-03-14_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a = sp.symbols('a', positive=True); J = R**2*sp.sin(ph)
I1 = sp.integrate((R*sp.sin(ph)*sp.cos(th))**2*J, (R, 0, a), (ph, 0, sp.pi/2), (th, 0, 2*sp.pi))
I3 = sp.integrate((R*sp.cos(ph))**2*J, (R, 0, a), (ph, 0, sp.pi/2), (th, 0, 2*sp.pi))
print('I1 =', sp.simplify(I1), ' I3 =', sp.simplify(I3))
