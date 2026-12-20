# M0068M_seminarie_PS2_u1
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
f = sp.atan(y/x); g = [f.diff(q).subs({x: 1, y: sp.sqrt(3)}) for q in (x, y)]; print('f(P) =', f.subs({x: 1, y: sp.sqrt(3)}), ' grad =', g)
