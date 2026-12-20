# M0068M_seminarie_PS1_u9
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a, c = sp.symbols('a c'); g = sp.Matrix([a, c]); print(sp.solve([g.dot(sp.Matrix([1, 1])/sp.sqrt(2)) - 3*sp.sqrt(2), g.dot(sp.Matrix([3, -4])/5) - 5], [a, c]))
