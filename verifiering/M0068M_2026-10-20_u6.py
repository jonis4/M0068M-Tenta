# M0068M_2026-10-20_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
P = x**3*sp.cos(x) + x**2*y; Q = 4*x - x*y**2
print('Q_x - P_y =', sp.expand(Q.diff(x) - P.diff(y)))
# jämför kurvintegralen (direkt) för cirklar med olika radie a: max ska ligga vid a=2
a = sp.symbols('a', positive=True)
I = sp.integrate(sp.simplify((P*sp.diff(a*sp.cos(t), t) + Q*sp.diff(a*sp.sin(t), t)).subs({x: a*sp.cos(t), y: a*sp.sin(t)})), (t, 0, 2*sp.pi))
I = sp.simplify(I); print('I(a) för cirkel med radie a =', I, '  max vid a =', sp.solve(sp.diff(I, a), a), ' I(2) =', I.subs(a, 2))
