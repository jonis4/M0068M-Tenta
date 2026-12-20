# M0055M 2026-03-12 u4: D: sqrt(x)/2 <= y <= 1, x >= 0; area och int_D e^{y^3} dA
import sympy as sp, numpy as np
from scipy import integrate
x, y = sp.symbols('x y', nonnegative=True)
A = sp.integrate(1 - sp.sqrt(x)/2, (x, 0, 4))
print('(a) area =', A)
I = sp.integrate(sp.integrate(sp.exp(y**3), (x, 0, 4*y**2)), (y, 0, 1))
print('(b) integral =', sp.simplify(I), '~', float(I))
# numerisk kontroll i den givna ordningen (y inre), där elementär primitiv saknas
In = integrate.dblquad(lambda yy, xx: np.exp(yy**3), 0, 4, lambda xx: np.sqrt(xx)/2, lambda xx: 1)[0]
print('numeriskt (y inre):', In, '  jfr 4(e-1)/3 =', 4*(np.e - 1)/3)
