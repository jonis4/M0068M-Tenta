# M0055M_2025-08-28_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([2*(x + y)*sp.exp(z), 3*(y + z)*sp.exp(z), 4*sp.exp(x + y)]); print('(a) div =', sp.simplify(sum(F[i].diff(q) for i, q in enumerate((x, y, z)))))
# (b) direkt: summa av flödet genom fyra sidor av U: x+y <= z <= 1, x,y >= 0
top = sp.integrate(F.subs(z, 1)[2], (y, 0, 1 - x), (x, 0, 1))
fx0 = sp.integrate(-F.subs(x, 0)[0], (z, y, 1), (y, 0, 1)); fy0 = sp.integrate(-F.subs(y, 0)[1], (z, x, 1), (x, 0, 1))
slant = sp.integrate(F.subs(z, x + y).dot(sp.Matrix([1, 1, -1])), (y, 0, 1 - x), (x, 0, 1))   # normal nedåt/utåt
print('(b) summa av fyra sidor =', sp.simplify(top + fx0 + fy0 + slant), ' jfr 5(e-2)/2 ~', float(5*(sp.E - 2)/2), '~', float(top + fx0 + fy0 + slant))
