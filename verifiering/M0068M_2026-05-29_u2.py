# M0068M 2026-05-29 u2: f = 3x^2 + 3xy + y^2 + y^3
# Självständigt: klassificering via Hessianens egenvärden (inte kvadratkomplettering).
import sympy as sp
x, y = sp.symbols('x y', real=True)
f = 3*x**2 + 3*x*y + y**2 + y**3
g = sp.Matrix([f.diff(x), f.diff(y)]).subs({x: 1, y: -1})
print('(a) grad f(1,-1) =', list(g), '  u =', list(-g/g.norm()), '  minsta D_u f =', -g.norm())
H = sp.hessian(f, (x, y))
for s in sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True):
    ev = [sp.nsimplify(e) for e in H.subs(s).eigenvals()]
    if all(e > 0 for e in ev): typ = 'lokalt minimum'
    elif all(e < 0 for e in ev): typ = 'lokalt maximum'
    elif any(e > 0 for e in ev) and any(e < 0 for e in ev): typ = 'sadelpunkt'
    else: typ = 'obestämt'
    print('(b) kritisk punkt', (s[x], s[y]), ' egenvärden', ev, '->', typ)
