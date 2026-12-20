# M0068M_seminarie_PS2_u11
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
l = sp.symbols('l'); g = x**3 - 3*x*y + y**3
sols = sp.solve([1 - l*g.diff(x), -l*g.diff(y), g], [x, y, l], dict=True)
print([(sp.nsimplify(sl[x]), sp.nsimplify(sl[y])) for sl in sols if sl[x].is_real and sl[x] >= 0 and sl[y] >= 0])
