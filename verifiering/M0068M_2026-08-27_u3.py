# M0068M_2026-08-27_u3
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
# (a) integrera i y först (motsatt ordning mot lösningen): 1<=y<=4/x, 1<=x<=4
Ia = sp.integrate(sp.integrate(4*y*sp.sin(2*x*y), (y, 1, 4/x)), (x, 1, 4))
print('(a) =', sp.simplify(Ia), '~', float(Ia), ' jfr -6cos8+sin8-sin2 =', float(-6*sp.cos(8)+sp.sin(8)-sp.sin(2)))
# (b) numeriskt med hela integranden (inklusive den udda termen)
Ib = integrate.tplquad(lambda zz, rr, tt: (6*zz + zz**2*np.sin(2*rr*np.cos(tt)*rr*np.sin(tt)))*rr, 0, 2*np.pi, 0, 2, lambda tt, rr: 2*rr, lambda tt, rr: 4)[0]
print('(b) numeriskt =', Ib, ' jfr 96pi =', 96*np.pi)
