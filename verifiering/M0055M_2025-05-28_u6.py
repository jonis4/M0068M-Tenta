# M0055M_2025-05-28_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = t**2 - 3*t + 3, 2*t**2 - t + 1
print('(a) int x dy =', sp.integrate(X*Y.diff(t), (t, 0, 1)))
I = integrate.quad(sp.lambdify(t, (2*X*X.diff(t) + 2*Y*Y.diff(t))/(X**2 + Y**2)), 0, 1)[0]; print('(b) numeriskt =', I, ' jfr -ln 2 =', -np.log(2))
