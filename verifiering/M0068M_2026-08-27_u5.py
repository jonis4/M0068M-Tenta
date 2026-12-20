# M0068M_2026-08-27_u5
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
P = sp.sin(y) + 2*x*y + y**2; Q = x*sp.cos(y) + x**2 + 2*y**2
print('(a) Q_x - P_y =', sp.simplify(Q.diff(x) - P.diff(y)))
# (b) direkt parametrisering av nedre halvcirkeln moturs: x=2cos t, y=2sin t, t i [pi, 2pi]
X, Y = 2*sp.cos(t), 2*sp.sin(t)
I = sp.integrate(sp.simplify(P.subs({x: X, y: Y})*X.diff(t) + Q.subs({x: X, y: Y})*Y.diff(t)), (t, sp.pi, 2*sp.pi))
print('(b) direkt =', sp.simplify(I))
num = integrate.quad(lambda tt: float((P*sp.diff(2*sp.cos(t), t) + Q*sp.diff(2*sp.sin(t), t)).subs({x: 2*sp.cos(t), y: 2*sp.sin(t)}).subs(t, tt)), np.pi, 2*np.pi)[0]
print('(b) numeriskt =', num, '  jfr 32/3 =', 32/3)
