# M0068M_seminarie_PS5_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
curl = lambda F: [sp.simplify(F[2].diff(y)-F[1].diff(z)), sp.simplify(F[0].diff(z)-F[2].diff(x)), sp.simplify(F[1].diff(x)-F[0].diff(y))]

F = sp.Matrix([0, x - 3*z, y]); print('div F =', sum(F[i].diff(q) for i, q in enumerate((x, y, z))))
G = sp.Matrix([x*z, x*y, 3*x*z])   # G3_x = 3z ger G3 = 3xz, G2_x = y ger G2 = xy
print('G = (xz, xy, 3xz): rot G =', curl(G), ' = F:', [sp.simplify(a - b) for a, b in zip(curl(G), F)])
