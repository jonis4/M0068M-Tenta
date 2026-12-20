# M0055M_2024-10-23_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
print('(a) =', sp.integrate((x - y).subs({x: r*sp.cos(th), y: r*sp.sin(th)})*r, (r, 0, 1), (th, 0, 2*sp.pi)))
b = integrate.dblquad(lambda rr, tt: abs(rr*np.cos(tt) - rr*np.sin(tt))*rr, 0, 2*np.pi, 0, 1)[0]; print('(b) numeriskt =', b, ' jfr 4sqrt2/3 =', 4*np.sqrt(2)/3)
