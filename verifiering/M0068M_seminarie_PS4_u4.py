# M0068M_seminarie_PS4_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X = (t**2 + t - 1)/(t**2 + 1); Y = (t**3 - t)/(t + 1); print('start', (X.subs(t, 0), sp.simplify(Y.subs(t, 0))), ' slut', (X.subs(t, 2), Y.subs(t, 2)))
fn = sp.lambdify(t, ((1 + x*y)*sp.exp(x*y)*X.diff(t) + x**2*sp.exp(x*y)*Y.diff(t)).subs({x: X, y: Y}))
print('direkt numeriskt =', integrate.quad(fn, 0, 2)[0], ' jfr e^2 + 1 =', np.e**2 + 1)
