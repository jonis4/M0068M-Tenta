# M0068M 2026-05-29 u6: flöde av F = (e^{y+z}, 4e^{xz}, z^2+2) genom konen z = sqrt(x^2+y^2), z <= 1,
# med utåtriktad normal (bort från konens axel, alltså negativ z-komponent).
# Självständigt: direkt numerisk ytintegral (inte Gauss sats).
import numpy as np
from scipy import integrate

def integrand(th, r):
    x, y, z = r*np.cos(th), r*np.sin(th), r
    F = np.array([np.exp(y + z), 4*np.exp(x*z), z**2 + 2])
    N = np.array([r*np.cos(th), r*np.sin(th), -r])   # = -(r_r x r_th): pekar utåt/nedåt
    return F @ N

val = integrate.dblquad(integrand, 0, 1, 0, 2*np.pi, epsabs=1e-11)[0]
print('direkt flöde =', val, '  jfr -5pi/2 =', -5*np.pi/2)
