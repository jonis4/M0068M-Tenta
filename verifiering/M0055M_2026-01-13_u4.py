# M0055M_2026-01-13_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
A = sp.integrate(sp.integrate(1, (x, 3*y - 4, y)), (y, 0, 1)) + sp.integrate(sp.integrate(1, (x, -y, y)), (y, 0, 1))
# y-led: för 0<=y<=1: -y<=x<=y ; för 1<=y<=2: 3y-4<=x<=y ... gör om ordentligt med x-led först
A = sp.integrate((x + 4)/3 - sp.Abs(x), (x, -1, 2))
B = sp.integrate(((x + 4)**2/9 - x**2)/2, (x, -1, 2))
print('area =', sp.simplify(A), '  int y dA =', sp.simplify(B))
