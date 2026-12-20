# M0055M_2024-10-23_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
G = x*sp.log(y) + y*sp.log(z) - x + y; P = {x: 2, y: 1, z: sp.E}; n = sp.Matrix([G.diff(q) for q in (x, y, z)]).subs(P)
print('G(P) =', sp.simplify(G.subs(P)), ' n =', list(sp.simplify(n)), ' plan:', sp.simplify(sp.expand(n.dot(sp.Matrix([x-2, y-1, z-sp.E])))), '= 0')
print('(b) kontroll: (1,0,e).n =', sp.simplify(n.dot(sp.Matrix([1, 0, sp.E]))), ' (4,1,0).n =', sp.simplify(n.dot(sp.Matrix([4, 1, 0]))))
