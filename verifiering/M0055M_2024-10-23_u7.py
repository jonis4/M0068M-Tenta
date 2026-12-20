# M0055M_2024-10-23_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([x*z, -x, y**2]); print('div =', sum(F[i].diff(q) for i, q in enumerate((x, y, z))))
I = sp.integrate(sp.integrate(z, (z, 1 - sp.sqrt(1 - r**2), sp.sqrt(1 - r**2)))*r, (r, 0, sp.sqrt(3)/2))*2*sp.pi
print('(b) int_U z dV (cylindriska koord.) =', sp.simplify(I), ' (a) ej-verifierbar: formulering av Gauss sats')
