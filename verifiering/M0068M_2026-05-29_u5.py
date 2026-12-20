# M0068M 2026-05-29 u5: int_gamma -y^3 dx + (2x^3 + 2x + cos y) dy,
# gamma = moturs rand till sektorn x^2+y^2 <= 1, 0 <= y <= x.
# Självständigt: direkt kurvintegral längs de tre delarna (inte Greens sats).
import sympy as sp
t = sp.symbols('t', real=True)

def line(xt, yt, a, b):
    P = -yt**3
    Q = 2*xt**3 + 2*xt + sp.cos(yt)
    return sp.integrate(P*sp.diff(xt, t) + Q*sp.diff(yt, t), (t, a, b))

c = sp.sqrt(2)/2
I1 = line(t, 0*t, 0, 1)                       # (0,0) -> (1,0)
I2 = line(sp.cos(t), sp.sin(t), 0, sp.pi/4)   # bågen moturs
I3 = line(c*(1 - t), c*(1 - t), 0, 1)         # (c,c) -> (0,0)
I = sp.simplify(I1 + I2 + I3)
print('delar:', sp.simplify(I1), '|', sp.simplify(I2), '|', sp.simplify(I3))
print('direkt kurvintegral =', I, '~', float(I), '  jfr (17pi+6)/32 ~', float((17*sp.pi + 6)/32))
