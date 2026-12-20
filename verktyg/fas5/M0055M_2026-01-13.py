"""Fas 5 steg 3: svårighetsgrad för M0055M 2026-01-13 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Tentan saknar officiell lösning: bedömt ur uppgiften och den egna omräkningen (fas 4), därför högst säkerheten medel."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2026-01-13_u"
P = {
    T + "1": B((0, 0, 1, 0, 0), ["maj u2", "okt u2"],
               r"Isfiskeberättelse kring $f = 20 - 3x^2y^2$: (a) går i gradientens riktning $\nabla f(1, -2) = (-24, 12)$, och (b) vinkelrätt mot den. Insikten är gradientens två egenskaper; räkningen är en derivering. Lättare än (a) i maj u2 och okt u2 tillsammans med kritiska punkter.",
               "medel", {"a": 1, "b": 1}),
    T + "2": B((1, 1, 0, 0, 0), ["maj u2", "okt u2"],
               r"Kritiska punkter till $4xy - 2y^2 - x^4$: $x = y$ ger $x^3 = x$, alltså tre punkter, som klassificeras med hessianen (en sadelpunkt och två maxpunkter). Ren mall; lättare än maj u2.",
               "medel"),
    T + "3": B((1, 0, 1, 0, 0), ["maj u1", "aug u2"],
               r"Max och min av en linjär funktion på sfären $x^2 + y^2 + z^2 = 9$: Lagrange ger $(x, y, z) \parallel (2, 1, -2)$ direkt, och värdena blir $\pm 9$. Kort; lättare än max/min på område (maj u1, aug u2).",
               "medel"),
    T + "4": B((1, 1, 1, 1, 0), ["okt u3", "aug u3"],
               r"Triangeln $|x| \le y \le \frac{x + 4}{3}$ med hörnen $(0, 0)$, $(-1, 1)$ och $(2, 2)$: absolutbeloppet kräver uppdelning vid $x = 0$ (eller $x$-integration först). Arean och $\iint y\,dA$ är polynomintegraler. Ungefär som okt u3.",
               "medel", {"a": 2, "b": 3}),
    T + "5": B((1, 1, 1, 1, 0), ["okt u3", "aug u3"],
               r"Volymen $\iiint_U dV$ i given ordning ($\int_0^1 \sqrt x(1 - x)\,dx = \frac{4}{15}$), och sedan en ny beskrivning med $x$ innerst: $y^2 \le x \le z$. Insikten är att läsa av gränserna ur olikheterna (figuren hjälper). Ungefär som okt u3.",
               "medel", {"a": 2, "b": 3}),
    T + "6": B((1, 0, 1, 0, 0), ["okt u5", "maj u5"],
               r"$\int -y\,dx + x\,dy$: (a) längs en sträcka med enkel parametrisering ger 1. (b) runt romben går snabbast med Green, som ger två gånger arean, alltså 4 (eller fyra likadana sträckor). Lättare än maj u5.",
               "medel", {"a": 1, "b": 2}),
    T + "7": B((2, 1, 2, 2, 0), ["maj u6", "okt u4"],
               r"Divergensen $z$ och flöde genom konen $z = \sqrt{x^2 + y^2}$, $0 \le z \le 2$, utan ledning om Gauss. Man måste själv sluta ytan med locket $z = 2$ (flödet blir $4\pi e^{-2}$) och integrera $z$ över konkroppen ($4\pi$). Orienteringen bort från axeln med negativ $z$-komponent är utåtriktad för konkroppen, men lätt att missförstå. Svårare än maj u6, som har ledning.",
               "medel", {"a": 1, "b": 4}),
}
skriv(P)
