# M0068M_seminarie_PS2_u9
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = np.meshgrid(np.linspace(-1, 1, 2001), np.linspace(0, 1, 2001)); m = Y >= X**2; F = X**3 - X*Y + Y**2/2
print('numeriskt max/min', F[m].max(), F[m].min())
f = x**3 - x*y + y**2/2; print('kritiska punkter', sp.solve([f.diff(x), f.diff(y)], [x, y], dict=True))
