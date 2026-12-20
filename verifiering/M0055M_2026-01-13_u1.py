# M0055M_2026-01-13_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = 20 - 3*x**2*y**2; g = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 1, y: -2})
print('f(P) =', f.subs({x: 1, y: -2}), ' grad =', list(g), ' (a) riktning', list(g / sp.gcd(list(g))), ' (b) riktning', [g[1], -g[0]], '/', [-g[1], g[0]])
