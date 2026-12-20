# M0055M_2025-10-21_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = t**2 - 3, 2*t + 1; t1 = sp.solve(Y - 3, t)[0]; print('(a) t =', t1, " r'(t) =", [X.diff(t).subs(t, t1), Y.diff(t).subs(t, t1)])
fn = sp.lambdify(t, ((2*x - y)*sp.exp(x**2 - x*y)*X.diff(t) - x*sp.exp(x**2 - x*y)*Y.diff(t)).subs({x: X, y: Y}))
I = integrate.quad(fn, -2, 3, limit=200)[0]; print('(b) direkt numeriskt =', I, ' jfr e^-6 - e^4 =', np.exp(-6) - np.exp(4))
