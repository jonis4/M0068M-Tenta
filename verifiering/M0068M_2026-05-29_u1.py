# M0068M 2026-05-29 u1: max/min av f = 2x^2 - x + 8y^2 på K: x^2+4y^2<=4, x>=0
# Självständigt: randen parametriseras (x = 2cos t, y = sin t) i stället för att sätta in bivillkoret.
import sympy as sp, numpy as np
x, y, t = sp.symbols('x y t', real=True)
f = 2*x**2 - x + 8*y**2
cand = []
for s in sp.solve([sp.diff(f, x), sp.diff(f, y)], [x, y], dict=True):
    if s[x]**2 + 4*s[y]**2 < 4 and s[x] > 0:
        cand.append((s[x], s[y]))
g = sp.simplify(f.subs({x: 2*sp.cos(t), y: sp.sin(t)}))
ts = [-sp.pi/2, sp.pi/2] + [r for r in sp.solve(sp.diff(g, t), t) if -sp.pi/2 <= r <= sp.pi/2]
cand += [(2*sp.cos(r), sp.sin(r)) for r in ts]
h = f.subs(x, 0)
ys = [-1, 1] + [r for r in sp.solve(sp.diff(h, y), y) if -1 <= r <= 1]
cand += [(0, r) for r in ys]
vals = sorted({(sp.nsimplify(f.subs({x: a, y: b})), (sp.nsimplify(a), sp.nsimplify(b))) for a, b in cand},
              key=lambda v: float(v[0]))
print('kandidater:', vals)
print('MAX =', vals[-1], '  MIN =', vals[0])
X, Y = np.meshgrid(np.linspace(0, 2, 2001), np.linspace(-1, 1, 2001))
m = X**2 + 4*Y**2 <= 4
F = 2*X**2 - X + 8*Y**2
print('numeriskt max/min:', F[m].max(), F[m].min())
