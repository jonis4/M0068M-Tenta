# M0055M_2025-05-28_u7
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
F = sp.Matrix([x**3, y**3*sp.sin(z), 3*y**2*sp.cos(z)]); print('(a) div =', sp.simplify(sum(F[i].diff(q) for i, q in enumerate((x, y, z)))))
fn = sp.lambdify((ph, th), sp.simplify(F.subs({x: sp.sin(ph)*sp.cos(th), y: sp.sin(ph)*sp.sin(th), z: sp.cos(ph)}).dot(sp.Matrix([sp.sin(ph)*sp.cos(th), sp.sin(ph)*sp.sin(th), sp.cos(ph)]))*sp.sin(ph)))
I = integrate.dblquad(fn, 0, 2*np.pi, 0, np.pi/2)[0]; print('(b) direkt numeriskt =', I, ' jfr 23pi/20 =', 23*np.pi/20)
