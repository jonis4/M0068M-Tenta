# M0055M_2024-10-23_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y, Z = t**2, t**3, t**4
I = sp.integrate(sp.simplify((sp.log(Z) - sp.log(Y))*X.diff(t) + (sp.log(Z) - sp.log(X))/sp.sqrt(X)*Y.diff(t) + (sp.log(Y) - sp.log(X))/X*Z.diff(t)), (t, 1, 2))
print('direkt =', sp.simplify(sp.expand_log(I, force=True)), '~', float(I))
