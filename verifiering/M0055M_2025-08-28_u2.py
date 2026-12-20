# M0055M_2025-08-28_u2
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
X, Y = np.meshgrid(np.linspace(0, 3, 3001), np.linspace(0, 2, 2001)); F = X + 2*Y - X*Y
i = np.unravel_index(F.argmax(), F.shape); j = np.unravel_index(F.argmin(), F.shape)
print('numeriskt max', F.max(), 'i', (X[i], Y[i]), ' min', F.min(), 'i', (X[j], Y[j]))
