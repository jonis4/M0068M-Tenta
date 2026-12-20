# M0055M 2026-03-12 u1: yta x + y^3 z = y + x z^2, P = (1, -1, -2); linje L: 2x + y = 1, z = -2
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
F = x + y**3*z - y - x*z**2
P = {x: 1, y: -1, z: -2}
print('P på ytan:', F.subs(P) == 0)
n = sp.Matrix([F.diff(v) for v in (x, y, z)]).subs(P)
plane = sp.expand(n.dot(sp.Matrix([x - 1, y + 1, z + 2])))
print('(a) normal', list(n), '  tangentplan:', sp.Eq(plane, 0))
start = sp.Matrix([0, 1, -2])          # L skär planet x = 0 här
v = sp.Matrix([1, -1, -2]) - start     # riktning mot P
print('(b) start', list(start), '  v =', list(v), '  n.v =', n.dot(v),
      '-> linjen korsar tangentplanet (fastnar)' if n.dot(v) != 0 else '-> tangerar')
