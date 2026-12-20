# M0068M 2026-05-29 u3: gamma(t) = (2t cos(pi t), t sin(pi t), 4t^2), Y: z = x^2 + 4y^2, P = (2, 0, 4)
import sympy as sp
t = sp.symbols('t', real=True)
x, y, z = sp.symbols('x y z', real=True)
r = sp.Matrix([2*t*sp.cos(sp.pi*t), t*sp.sin(sp.pi*t), 4*t**2])
print('(a) z - (x^2 + 4y^2) längs kurvan =', sp.simplify(r[2] - (r[0]**2 + 4*r[1]**2)))
P = sp.Matrix([2, 0, 4])
tP = [tv for tv in sp.solve(r[2] - 4, t) if sp.simplify(r.subs(t, tv) - P) == sp.zeros(3, 1)]
print('(b) parametervärde för P:', tP)
G = z - x**2 - 4*y**2
n = sp.Matrix([G.diff(v) for v in (x, y, z)]).subs({x: 2, y: 0, z: 4})
v = sp.simplify(r.diff(t).subs(t, tP[0]))
print('    n =', list(n), '  v =', list(v), '  n.v =', sp.simplify(n.dot(v)))
w = sp.simplify(n.cross(v))
print('(c) w = n x v =', list(w), '  w.n =', sp.simplify(w.dot(n)), '  w.v =', sp.simplify(w.dot(v)))
