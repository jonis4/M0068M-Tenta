"""Fas 5 steg 3: svårighetsgrad för AI-tentan A (u1–u6), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömd som den är, ur uppgiften och AI-lösningsförslaget (inte officiellt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "AI_A_u"
P = {
    T + "1": B((1, 1, 1, 1, 0), ["maj u1", "aug u2"],
               r"Max och min av $4x^2 + y^2 - 6y$ på den halva ellipsskivan: en inre kritisk punkt $(0, 3)$, ellipsbågen (där $4x^2 = 16 - y^2$ ger en funktion av $y$) och sträckan $y = 0$. Samma mall och omfång som maj u1.",
               "hog"),
    T + "2": B((1, 1, 0, 1, 0), ["maj u2", "okt u2"],
               r"(a) gradienten $\nabla f(2, 1) = (3, 4)$ ger riktningen $\frac15(3, 4)$ och värdet 5. (b) $y = \frac32 x$ ger två kritiska punkter, som klassificeras med hessianen. Ren mall, som maj u2.",
               "hog", {"a": 2, "b": 3}),
    T + "3": B((2, 2, 1, 1, 1), ["aug u3", "okt u3"],
               r"(a) variabelbytet $u = x + y$, $v = 2x - y$ är givet, men man måste själv lösa ut $x = \frac{u + v}{3}$ och ta fram jacobianen $\frac13$. Integralen av $(u + v)\sin v$ kräver partiell integration. (b) sfäriska koordinater mellan kon och sfär, där $y^3e^{xz}$ försvinner av symmetri. Variabelbyte med jacobian är ovanligt i Thomas tentor. Ungefär som aug u3.",
               "medel", {"a": 4, "b": 3}),
    T + "4": B((2, 1, 1, 1, 0), ["okt u4", "maj u6"],
               r"Flöde genom paraboloiden $z = 4 - x^2 - y^2$ med Gauss sats, med ledning. Man sluter ytan med bottenskivan (flödet $-8\pi$ med nedåtriktad normal) och integrerar $\operatorname{div}\mathbf F = 3x^2 + 3y^2 - 1$ polärt. Samma mall som okt u4.",
               "hog"),
    T + "5": B((1, 1, 1, 0, 0), ["okt u5"],
               r"(a) $a = 2$ ur villkoren på blandade derivator. (b) potentialen $x^2y + xz^3 + 2yz$ fås genom integration. (c) ändpunkterna insatta. Kurvan är medvetet krånglig, så insikten är att använda potentialen. Samma idé som okt u5.",
               "hog", {"a": 1, "b": 2, "c": 2}),
    T + "6": B((1, 2, 1, 1, 0), ["maj u5", "okt u6"],
               r"Greens sats på den halva ringen: $Q_x - P_y = 2 + 2x^2 + y^2$, polärt över $1 \le r \le 2$, $0 \le \theta \le \pi$, med $\cos^2\theta$ och $r^3$ som ger $3\pi + \frac{45\pi}{8}$. Orienteringen (inre bågen medurs) är förklarad i texten. Ungefär som maj u5.",
               "medel"),
}
skriv(P)
