# M0055M 2026-03-12 u5: U: 0 <= z <= 1 - y^2, 0 <= x <= 2 - y - z
import sympy as sp, numpy as np
x, y, z = sp.symbols('x y z', real=True)
print('(a) 1 - y^2 >= 0 ger', sp.solve_univariate_inequality(1 - y**2 >= 0, y))
# x-intervallet är icke-tomt om 2 - y - z >= 0 för alla tillåtna z; värst är z = 1 - y^2
worst = sp.minimum(2 - y - (1 - y**2), y, sp.Interval(-1, 1))
print('    min av 2 - y - (1 - y^2) på [-1,1] =', worst, '(>= 0, alltså ingen ytterligare begränsning)')
V = sp.integrate(2 - y - z, (z, 0, 1 - y**2), (y, -1, 1))
print('(b) volym =', V)
rng = np.random.default_rng(1)
N = 4000000
X, Y, Z = rng.uniform(0, 3, N), rng.uniform(-1, 1, N), rng.uniform(0, 1, N)
inside = (Z <= 1 - Y**2) & (X <= 2 - Y - Z)
print('Monte Carlo:', inside.mean()*6, '  jfr', float(V))
