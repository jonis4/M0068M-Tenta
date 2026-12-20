# M0055M_2024-05-28_u2
# Självständig verifiering (fas 3): g(x) = f(x, x^2, x^3). Formeln i den officiella lösningen testas mot
# direkt derivering för konkreta testfunktioner f (två olika val, så att alla partialderivator är nollskilda).
import sympy as sp
x, a, b, c = sp.symbols('x a b c')
for f in [sp.exp(a)*sp.sin(b)*c**2 + a*b*c**3, sp.cos(a*b) + b**2*c + a**3*c**2]:
    g = f.subs({a: x, b: x**2, c: x**3})
    D = lambda *v: sp.diff(f, *v).subs({a: x, b: x**2, c: x**3})
    g1 = D(a) + 2*x*D(b) + 3*x**2*D(c)
    g2 = (2*D(b) + 6*x*D(c) + D(a, a) + 4*x*D(a, b) + 6*x**2*D(a, c)
          + 4*x**2*D(b, b) + 12*x**3*D(b, c) + 9*x**4*D(c, c))
    print("g' - formel =", sp.simplify(sp.diff(g, x) - g1), "   g'' - formel =", sp.simplify(sp.diff(g, x, 2) - g2))
