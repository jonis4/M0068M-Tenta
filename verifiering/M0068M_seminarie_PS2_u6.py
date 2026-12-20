# M0068M_seminarie_PS2_u6
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
g = 5*(2*sp.cos(t))*(2*sp.sin(t)) + 20; print('max/min =', sp.maximum(g, t, sp.Interval(0, 2*sp.pi)), sp.minimum(g, t, sp.Interval(0, 2*sp.pi)))
