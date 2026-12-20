# M0068M_seminarie_PS5_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
div = lambda F: sp.simplify(sum(F[i].diff(q) for i, q in enumerate((x, y, z))))
print('(a)', div([2*x*z, -3*y*x, z*y]), ' (b)', div([sp.exp(x)*sp.cos(y), -sp.exp(x)*sp.sin(y), z*sp.exp(x)]), ' (c)', div([y*sp.exp(z), y*sp.exp(z)/(x**2 + sp.exp(z)), -sp.log(x**2 + sp.exp(z))]))
