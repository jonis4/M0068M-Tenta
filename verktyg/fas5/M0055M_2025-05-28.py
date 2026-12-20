"""Fas 5 steg 3: svårighetsgrad för M0055M 2025-05-28 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömt ur uppgiften och det handskrivna lösningsförslaget (tenta250528_losn.pdf)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2025-05-28_u"
P = {
    T + "1": B((1, 0, 1, 0, 0), ["maj u3", "maj u2"],
               r"Tangentplan till ellipsoiden via gradienten, och tangentvektor till skärningskurvan som $\mathbf N_1 \times \mathbf N_2$. Insikten är kryssprodukten av de två normalerna; räkningen är kort. Klart lättare än kurva-på-yta i maj u3.",
               "hog", {"a": 1, "b": 2}),
    T + "2": B((1, 1, 0, 0, 0), ["maj u2", "okt u2"],
               r"Kritiska punkter till ett tredjegradspolynom: $y = x$ ger två punkter, som klassificeras med kvadratkomplettering. Ren mall; som (b) i maj u2 men utan riktningsderivatan.",
               "hog"),
    T + "3": B((1, 0, 1, 0, 0), ["maj u1", "aug u2"],
               r"Max och min av $x + y$ på ellipsen $x^2 + 4y^2 = 4$, löst genom att parametrisera ellipsen ($x = 2\cos t$, $y = \sin t$) eller med Lagrange. En variabel och två punkter; lättare än max/min på område (maj u1, aug u2), där också det inre och flera randdelar ska undersökas.",
               "hog"),
    T + "4": B((1, 1, 1, 1, 0), ["okt u3", "aug u3"],
               r"(a) kräver att triangeln delas vid $x = 0$, med sidornas ekvationer $y = 2x + 1$, $x + y = 1$ och $y = \frac{x - 1}{2}$, och två polynomintegraler. (b) följer direkt av symmetrin kring $y = x$, om man ser den. Ungefär som okt u3.",
               "medel", {"a": 3, "b": 2}),
    T + "5": B((1, 0, 1, 0, 1), ["aug u1", "maj u4"],
               r"Tältet: arean av en liksidig triangel, sidan $L(x) = 2\sqrt{a^2 - x^2}$ ur basytan och volymen som $\int_{-a}^{a} \frac{\sqrt3}{4}L(x)^2\,dx$. Deluppgifterna leder steg för steg och integralen är ett polynom. Ovanligare inramning, men lätt; ungefär som aug u1.",
               "medel", {"a": 1, "b": 2, "c": 2}),
    T + "6": B((1, 1, 1, 0, 0), ["okt u5", "aug u5"],
               r"(a) är en direkt kurvintegral $\int x\,dy$ längs en polynomkurva. (b) kräver att man ser potentialen $\ln(x^2 + y^2)$ och sätter in ändpunkterna $t = 0$ och $t = 1$. Ungefär som okt u5; lättare än aug u5, där kurvan måste slutas.",
               "hog", {"a": 2, "b": 2}),
    T + "7": B((2, 2, 1, 1, 0), ["okt u4", "maj u6"],
               r"Divergensen $3x^2$ och flöde genom halvsfären med Gauss sats, utan ledning i uppgiften. $\iiint_H 3x^2\,dV$ kräver symmetri ($x^2 \to \frac13 R^2$) och sfäriska koordinater, och bottenskivan med nedåtriktad normal ger $-\frac{3\pi}{4}$. Fler och tyngre integraler än okt u4; ungefär som maj u6.",
               "medel", {"a": 1, "b": 4}),
}
skriv(P)
