# M0068M_seminarie_PS1_u11
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
a1, a2, a3 = sp.symbols('a1 a2 a3'); f = sp.exp(a1)*a2**2 + sp.sin(a3)*a1; yf = sp.sin(x) + x**2; uf = lambda p, q: p*q**2 + sp.exp(p)
g = f.subs({a1: x, a2: yf, a3: uf(x, yf)}); D = lambda q: sp.diff(f, q).subs({a1: x, a2: yf, a3: uf(x, yf)})
ux = sp.diff(uf(a1, a2), a1).subs({a1: x, a2: yf}); uy = sp.diff(uf(a1, a2), a2).subs({a1: x, a2: yf})
print("g' - [f1 + f2 y' + f3 (u_x + u_y y')] =", sp.simplify(g.diff(x) - (D(a1) + D(a2)*yf.diff(x) + D(a3)*(ux + uy*yf.diff(x)))))
