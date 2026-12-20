# M0068M_2026-10-20_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
Ia = sp.integrate(3 + x*y**2, (x, y/2, sp.sqrt(y)), (y, 0, 4))   # x-led först (motsatt ordning)
print('(a) =', Ia)
Ib = integrate.tplquad(lambda zz, rr, tt: (4*zz + np.sin(rr*np.cos(tt)*(rr*np.sin(tt))**2))*rr, 0, 2*np.pi, 0, 1, lambda tt, rr: rr**2, lambda tt, rr: 1)[0]
print('(b) numeriskt =', Ib, ' jfr 4pi/3 =', 4*np.pi/3)
