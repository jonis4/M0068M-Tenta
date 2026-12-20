# M0055M_2024-10-23_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (3*x + 4*y)/(x**2 + y**2 + 25)
print('(a) grad i (3,4), (-3,-4):', [sp.simplify(f.diff(q).subs({x: 3, y: 4})) for q in (x, y)], [sp.simplify(f.diff(q).subs({x: -3, y: -4})) for q in (x, y)])
X, Y = np.meshgrid(np.linspace(-10, 10, 2001), np.linspace(-10, 10, 2001)); m = X**2 + Y**2 <= 100; F = (3*X + 4*Y)/(X**2 + Y**2 + 25)
print('(b) numeriskt max/min på skivan:', F[m].max(), F[m].min(), ' f(3,4) =', f.subs({x: 3, y: 4}))
