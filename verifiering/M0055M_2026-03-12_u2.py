# M0055M 2026-03-12 u2: w = f(xz, yz); uttryck w_x, w_y, w_z och visa x w_x + y w_y = z w_z
import sympy as sp
x, y, z = sp.symbols('x y z')
f = sp.Function('f')
w = f(x*z, y*z)
wx, wy, wz = [sp.simplify(sp.diff(w, v)) for v in (x, y, z)]
print('w_x =', wx)
print('w_y =', wy)
print('w_z =', wz)
print('x w_x + y w_y - z w_z =', sp.simplify(x*wx + y*wy - z*wz))
