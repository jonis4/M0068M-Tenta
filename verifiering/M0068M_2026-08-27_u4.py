# M0068M_2026-08-27_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
Tx, Ty = sp.symbols('Tx Ty')
# T_r = Tx cos + Ty sin, T_th = -Tx r sin + Ty r cos, i P=(4,3): r=5
sol = sp.solve([Tx*sp.Rational(4,5) + Ty*sp.Rational(3,5) - 2, Ty - 5], [Tx, Ty])
Tth = -sol[Tx]*3 + sol[Ty]*4
grad = sp.Matrix([sol[Tx], sol[Ty]]); d = sp.Matrix([1, 2]) / sp.sqrt(5)
print('T_x =', sol[Tx], ' T_theta =', Tth, ' D_v T =', sp.simplify(grad.dot(d)))
