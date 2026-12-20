# M0068M_seminarie_PS4_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
curl = lambda F: [sp.simplify(F[2].diff(y)-F[1].diff(z)), sp.simplify(F[0].diff(z)-F[2].diff(x)), sp.simplify(F[1].diff(x)-F[0].diff(y))]

F2 = lambda P_, Q_: sp.simplify(Q_.diff(x) - P_.diff(y))
print('(a)', F2(2*x*y, x**2 - y**2), ' (b)', F2(1 + x*y, x**2), ' (c)', F2((1 + x*y)*sp.exp(x*y), x**2*sp.exp(x*y)))
print('(d) rot =', curl(sp.Matrix([2*x*y/(x**2 + sp.exp(z)), sp.log(x**2 + sp.exp(z)), y*sp.exp(z)/(x**2 + sp.exp(z))])), ' (e) rot =', curl(sp.Matrix([2*x*z, -3*y*x, z*y])))
for name, phi, F in [('a', x**2*y - y**3/3, [2*x*y, x**2 - y**2]), ('c', x*sp.exp(x*y), [(1 + x*y)*sp.exp(x*y), x**2*sp.exp(x*y)]), ('d', y*sp.log(x**2 + sp.exp(z)), [2*x*y/(x**2 + sp.exp(z)), sp.log(x**2 + sp.exp(z)), y*sp.exp(z)/(x**2 + sp.exp(z))])]:
    print('  potential', name, phi, ':', [sp.simplify(phi.diff(q) - Fi) for q, Fi in zip((x, y, z), F)])
