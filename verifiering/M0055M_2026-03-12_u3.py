# M0055M 2026-03-12 u3: max/min av f = 1 + xy - 2x + y på triangeln (-2,1), (2,1), (-2,5)
import sympy as sp, numpy as np
x, y = sp.symbols('x y', real=True)
f = 1 + x*y - 2*x + y
cand = []
for s in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    if s[x] > -2 and s[y] > 1 and s[x] + s[y] < 3:
        cand.append((s[x], s[y]))
cand += [(-2, 1), (2, 1), (-2, 5)]
edges = [(f.subs(y, 1), x, (-2, 2), lambda a: (a, 1)),
         (f.subs(y, 3 - x), x, (-2, 2), lambda a: (a, 3 - a)),
         (f.subs(x, -2), y, (1, 5), lambda a: (-2, a))]
for g, var, rng, sub in edges:
    for r in sp.solve(sp.diff(g, var), var):
        if rng[0] <= r <= rng[1]:
            cand.append(sub(r))
vals = sorted({(f.subs({x: a, y: b}), (a, b)) for a, b in cand}, key=lambda v: v[0])
print('kandidater:', vals)
X, Y = np.meshgrid(np.linspace(-2, 2, 2001), np.linspace(1, 5, 2001))
m = X + Y <= 3
Fv = 1 + X*Y - 2*X + Y
print('numeriskt max/min:', Fv[m].max(), Fv[m].min())
