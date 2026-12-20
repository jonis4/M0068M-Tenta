# M0055M_2025-01-14_u4
# Självständig verifiering (fas 3). Räknar fram svaret med sympy/numpy utan att följa den officiella lösningens steg.
import sympy as sp
import numpy as np
from scipy import integrate
x, y, z, t, s, u, v, r, th, ph, R = sp.symbols('x y z t s u v r theta phi R', real=True)
def tri_num(fn, A, B, C):
    J = abs((B[0]-A[0])*(C[1]-A[1]) - (C[0]-A[0])*(B[1]-A[1]))
    return integrate.dblquad(lambda bb, aa: fn(A[0]+aa*(B[0]-A[0])+bb*(C[0]-A[0]), A[1]+aa*(B[1]-A[1])+bb*(C[1]-A[1]))*J, 0, 1, 0, lambda aa: 1-aa)[0]
fn = lambda X, Y: np.sin(X)**5 + Y
print('numeriskt (drake = OAB + OBC) =', tri_num(fn, (0, 0), (1, 1), (0, 3)) + tri_num(fn, (0, 0), (0, 3), (-1, 1)))
