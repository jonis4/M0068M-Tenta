# M0068M_seminarie_PS3b_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# tetraeder A(1,0,0), B(0,1,0), C(0,-1,0), D(0,0,1) via affin parametrisering
a, bb, c = sp.symbols('a b c', nonnegative=True); A0 = sp.Matrix([1, 0, 0]); B0 = sp.Matrix([0, 1, 0]); C0 = sp.Matrix([0, -1, 0]); D0 = sp.Matrix([0, 0, 1])
p = A0 + a*(B0 - A0) + bb*(C0 - A0) + c*(D0 - A0); J = abs(sp.Matrix.hstack(B0 - A0, C0 - A0, D0 - A0).det())
I = sp.integrate(sum(p)*J, (c, 0, 1 - a - bb), (bb, 0, 1 - a), (a, 0, 1)); print('=', sp.simplify(I))
