# M0068M_2026-08-27_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (x**2+y**2)**2 + 32*y
c = [(a, b) for (a, b) in [(sl[x], sl[y]) for sl in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True)] if a.is_real and b.is_real and a**2+b**2 <= 9 and b <= 0]
g = f.subs({x: 3*sp.cos(t), y: 3*sp.sin(t)})
c += [(3*sp.cos(tt), 3*sp.sin(tt)) for tt in [sp.pi, 2*sp.pi] + [q for q in sp.solve(g.diff(t), t) if q.is_real]]
h = f.subs(y, 0); c += [(q, 0) for q in [-3, 3] + sp.solve(h.diff(x), x)]
vals = sorted({(sp.simplify(f.subs({x: a, y: b})), (sp.simplify(a), sp.simplify(b))) for a, b in c if sp.simplify(b) <= 0}, key=lambda q: float(q[0]))
print('kandidater', vals)
X, Y = np.meshgrid(np.linspace(-3, 3, 1801), np.linspace(-3, 0, 901)); m = X**2+Y**2 <= 9; F = (X**2+Y**2)**2+32*Y
print('numeriskt max/min', F[m].max(), F[m].min())
