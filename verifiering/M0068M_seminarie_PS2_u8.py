# M0068M_seminarie_PS2_u8
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = y*(1 - 3*x*y); X, Y = np.meshgrid(np.linspace(0, 1, 2001), np.linspace(0, 1, 2001)); m = Y <= X; F = Y*(1 - 3*X*Y)
c = [(sl[x], sl[y]) for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True)]
print('kritiska punkter', c, ' numeriskt max/min', F[m].max(), F[m].min())
g2 = f.subs(x, 1); print('på x=1: f =', sp.expand(g2), ' max i y =', sp.solve(g2.diff(y), y), '->', g2.subs(y, sp.Rational(1, 6)))
