# M0055M 2026-03-12 u6: C: x = 4t^3 + 3t^2 - 3t, y = -4t^3 + t^2 + 3t, -1 <= t <= 1
import sympy as sp, numpy as np
from scipy import integrate
t = sp.symbols('t', real=True)
xt = 4*t**3 + 3*t**2 - 3*t
yt = -4*t**3 + t**2 + 3*t
print('(a) start', (xt.subs(t, -1), yt.subs(t, -1)), '  slut', (xt.subs(t, 1), yt.subs(t, 1)))
Ib = sp.integrate((xt + yt)*sp.diff(yt, t), (t, -1, 1))
print('(b) int (x+y) dy =', Ib)
# (c) direkt numerisk kurvintegral (utan potential)
integrand = sp.log(1 + sp.exp(yt))*sp.diff(xt, t) + xt*sp.exp(yt)/(1 + sp.exp(yt))*sp.diff(yt, t)
Ic = integrate.quad(sp.lambdify(t, integrand), -1, 1, epsabs=1e-12)[0]
print('(c) direkt numeriskt =', Ic, '  jfr 4 ln2 - 2 ln(1+e^2) =', 4*np.log(2) - 2*np.log(1 + np.e**2))
