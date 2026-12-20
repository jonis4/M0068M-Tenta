# M0068M_2026-08-27_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
rr = sp.Matrix([r*sp.cos(th), r*sp.sin(th), th]); N = sp.simplify(rr.diff(r).cross(rr.diff(th)))
print('(b) r_r x r_th =', list(N), '(tredje komp r>0)')
F = sp.Matrix([th, r*sp.cos(th), r**2*sp.cos(th)*sp.sin(th)])
print('(c) flöde =', sp.simplify(sp.integrate(F.dot(N), (r, 0, 2), (th, 0, sp.pi))))
print('(a) ej-verifierbar (identifiera ytan); x^2+y^2=r^2, z=theta: höjden växer med vinkeln -> helikoid')
