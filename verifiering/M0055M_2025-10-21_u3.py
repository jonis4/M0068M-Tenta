# M0055M_2025-10-21_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.cos(2*x + y) + sp.sin(x*y); h = sp.symbols('h')
p = sp.series(f.subs({x: h*x, y: h*y}), h, 0, 3).removeO().subs(h, 1); print('p =', sp.expand(p))
