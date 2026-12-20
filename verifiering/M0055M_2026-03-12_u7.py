# M0055M 2026-03-12 u7: Y: (s cos t, s sin t, 3e^{-s}), 0<=s<=1, 0<=t<=2pi; F = (-yz, xz, z)
import sympy as sp, numpy as np
from scipy import integrate
s, t = sp.symbols('s t', real=True)
r = sp.Matrix([s*sp.cos(t), s*sp.sin(t), 3*sp.exp(-s)])
N = sp.simplify(r.diff(s).cross(r.diff(t)))
print('(a) r_s x r_t =', list(N), '  (z-komponent', N[2], '>= 0, alltså plustecken)')
xx, yy, zz = r
F = sp.Matrix([-yy*zz, xx*zz, zz])
dot = sp.simplify(F.dot(N))
flux = sp.integrate(dot, (s, 0, 1), (t, 0, 2*sp.pi))
print('    F.N =', dot)
print('(b) flöde =', sp.simplify(flux), '~', float(flux), '  jfr 6pi(1-2/e) =', float(6*sp.pi*(1 - 2/sp.E)))
print('numeriskt:', integrate.dblquad(sp.lambdify((t, s), dot), 0, 1, 0, 2*np.pi)[0])
