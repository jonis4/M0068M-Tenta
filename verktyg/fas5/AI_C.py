"""Fas 5 steg 3: svårighetsgrad för AI-tentan C (u1–u6), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömd som den är, ur uppgiften och AI-lösningsförslaget (inte officiellt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "AI_C_u"
P = {
    T + "1": B((1, 1, 1, 1, 0), ["aug u2", "maj u1"],
               r"Max och min av $xy^2 + x^2 - 3x$ på den halva cirkelskivan: en inre kritisk punkt, cirkelbågen (där $y^2 = 4 - x^2$ ger en funktion av $x$) och sträckan $x = 0$. Samma mall som aug u2.",
               "hog"),
    T + "2": B((2, 1, 1, 1, 1), ["aug u4"],
               r"Berättelse (Hypatia). (a) kedjeregeln för $h_r$ och $h_\theta$ uttryckta i $x$ och $y$. (b) ett linjärt ekvationssystem baklänges för att få $h_x$ och $h_y$ ur de uppmätta $h_r$ och $h_\theta$, med enheter. (c) gradientens riktning och belopp. Ovanlig vändning; ungefär som aug u4.",
               "medel", {"a": 3, "b": 3, "c": 2}),
    T + "3": B((2, 1, 1, 1, 0), ["aug u3", "okt u3"],
               r"(a) $\iint x^2\sin(xy)\,dA$ under hyperbeln $xy = \frac{\pi}{2}$: med $y$ innerst går det direkt (resultatet $\frac32$), men den som väljer fel ordning fastnar. (b) mellan två paraboloider, där $x^3e^{yz}$ försvinner av symmetri och $z$ ger en polär integral. Lättare än aug u3, där ordningen måste bytas.",
               "medel", {"a": 3, "b": 3}),
    T + "4": B((1, 2, 1, 1, 0), ["maj u5"],
               r"Greens sats på sektorn $0 \le x \le y$ i cirkelskivan med radie 2: $Q_x - P_y = 6x^2 + 3y^2 + 1$, polärt över $\frac{\pi}{4} \le \theta \le \frac{\pi}{2}$, där $\cos^2\theta$ och $\sin^2\theta$ inte tar ut varandra. Ger $5\pi - 3$. Samma mall som maj u5.",
               "hog"),
    T + "5": B((2, 1, 1, 1, 0), ["okt u4", "maj u6"],
               r"Flöde genom konen $z = 3 - \sqrt{x^2 + y^2}$ med Gauss sats, med ledning. Man sluter med bottenskivan ($\mathbf F \cdot (-\mathbf k) = -1$) och integrerar $\operatorname{div}\mathbf F = 2z$ över konkroppen. Samma mall som okt u4.",
               "hog"),
    T + "6": B((2, 0, 1, 1, 2), ["aug u5", "okt u6"],
               r"(a) rotationen blir konstant, $(2, 1, 3)$. (b) Stokes sats med ledning: välj den plana ellipsskivan i $y + z = 3$ som yta, med $\hat{\mathbf N}\,dS = (0, 1, 1)\,dx\,dy$ uppåt. Då blir integralen $4 \cdot$ projektionens area $4\pi$, alltså $16\pi$. Nästan ingen räkning, men Stokes förekommer inte bland ankarna och kräver att man väljer yta och orientering själv.",
               "medel", {"a": 1, "b": 4}),
}
skriv(P)
