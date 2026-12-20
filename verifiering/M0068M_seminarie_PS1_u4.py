# M0068M_seminarie_PS1_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = (z**2 + x*y)**2 - x**2 - z**3; Pt = {x: 1, y: -1, z: 2}; n = sp.Matrix([f.diff(q) for q in (x, y, z)]).subs(Pt)
print('f(P) =', f.subs(Pt), ' n =', list(n), ' plan:', sp.expand(n.dot(sp.Matrix([x-1, y+1, z-2]))), '= 0')
