# M0068M_seminarie_PS1_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
k = sp.symbols('k'); sol = sp.solve([2*x - 6*k, -2*y + 4*k, -1 + k], [x, y, k], dict=True)[0]; zz = sol[x]**2 - sol[y]**2
print('tangeringspunkt', (sol[x], sol[y], zz), ' C =', 6*sol[x] - 4*sol[y] - zz)
