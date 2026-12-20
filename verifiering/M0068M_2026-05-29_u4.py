# M0068M 2026-05-29 u4: D: x^2+y^2+z^2 <= 13, z >= 2; volym och massa för rho = z*sqrt(x^2+y^2)
# Självständigt: skivning i z-led (officiella lösningen projicerar på xy-planet).
import sympy as sp, numpy as np
from scipy import integrate
r, z = sp.symbols('r z', nonnegative=True)
V = sp.integrate(sp.pi*(13 - z**2), (z, 2, sp.sqrt(13)))
print('(a) volym =', sp.simplify(V), '~', float(V),
      '  jfr 2pi(13sqrt13-35)/3 ~', float(2*sp.pi*(13*sp.sqrt(13) - 35)/3))
M = sp.integrate(z*2*sp.pi*sp.integrate(r*r, (r, 0, sp.sqrt(13 - z**2))), (z, 2, sp.sqrt(13)))
print('(b) massa =', sp.simplify(M), '~', float(M),
      '  jfr 162pi/5 ~', float(162*sp.pi/5), '  och 262pi/5 ~', float(262*sp.pi/5))
Vn = integrate.tplquad(lambda zz, rr, tt: rr, 0, 2*np.pi, 0, 3, lambda tt, rr: 2, lambda tt, rr: np.sqrt(13 - rr**2))[0]
Mn = integrate.tplquad(lambda zz, rr, tt: zz*rr*rr, 0, 2*np.pi, 0, 3, lambda tt, rr: 2, lambda tt, rr: np.sqrt(13 - rr**2))[0]
print('numeriskt: volym', Vn, '  massa', Mn)
