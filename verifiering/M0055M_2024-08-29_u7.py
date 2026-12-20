# M0055M_2024-08-29_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([z, y - z, x]); print('(a) div =', sum(F[i].diff(q) for i, q in enumerate((x, y, z))))
# (b) summera flödet genom tetraederns fyra sidor direkt (ingen Gauss)
fz0 = sp.integrate(F.subs(z, 0).dot(sp.Matrix([0, 0, -1])), (y, 0, 2 - 2*x), (x, 0, 1))
fy0 = sp.integrate(F.subs(y, 0).dot(sp.Matrix([0, -1, 0])), (z, 0, 2 - 2*x), (x, 0, 1))
fx0 = sp.integrate(F.subs(x, 0).dot(sp.Matrix([-1, 0, 0])), (z, 0, 2 - y), (y, 0, 2))
Zs = 2 - 2*x - y; fY = sp.integrate(F.subs(z, Zs).dot(sp.Matrix([2, 1, 1])), (y, 0, 2 - 2*x), (x, 0, 1))
print('(b) summa av fyra sidor =', fz0 + fy0 + fx0 + fY, '  (c) sneda sidan =', fY)
