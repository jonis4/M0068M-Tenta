"""Fas 5 steg 3: svårighetsgrad för M0055M 2025-03-13 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Källan har bara svar (tenta250313_svar.pdf), så räknemängden bedöms ur uppgiften och en egen lösning."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2025-03-13_u"
P = {
    T + "1": B((0, 0, 0, 1, 0), ["maj u2", "okt u2"],
               r"Ren rutin på 3 poäng: gradienten i $P$ och riktningsderivatan med normerad riktning. Den enda fällan är att normera $\mathbf v$ ($\lVert\mathbf v\rVert = 3$). Lättare än deluppgift (a) plus kritiska punkter i maj u2 och okt u2.",
               "hog", {"a": 1, "b": 1}),
    T + "2": B((1, 1, 0, 0, 0), ["maj u2"],
               r"Taylorpolynom av ordning två kring $(-\tfrac12, \tfrac32)$: fem partiella derivator av $\ln(x + y) + x^2 - y$ i punkten och insättning i formeln. Mekaniskt utan knep; lättare än maj u2, som också kräver klassificering.",
               "hog"),
    T + "3": B((1, 2, 1, 1, 0), ["maj u1", "okt u1"],
               r"Lagrange med bivillkoret $17x^2 + 12xy + 8y^2 = 100$: systemet kräver att $\lambda$ elimineras och ger fallet $x = 0$ plus en andragradsekvation, med fyra punkter att jämföra. Mer räkning än randgenomsökningen i maj u1 och okt u1."),
    T + "4": B((1, 0, 1, 1, 0), ["okt u3", "aug u3"],
               r"Bara integrationsgränser, i båda ordningarna, mellan $y = \frac{4}{x+1}$ och $y = 7 - 2x$. Kräver skärningspunkterna och att hyperbeln löses ut som $x = \frac4y - 1$; inget ska räknas ut. Lättare än integraluppgifterna okt u3 och aug u3.",
               "hog", {"a": 2, "b": 2}),
    T + "5": B((1, 1, 1, 1, 1), ["maj u4", "aug u1"],
               r"Volym genom skivning: tvärsnittet $D(z)$ är en kvadrat för $z \le 2$ och en kvadrat minus en triangel för $z \ge 2$, vilket ger en styckvis area. Insikten är fallindelningen (figuren hjälper); integralerna är enkla polynom. Ovanligare upplägg än standardvolymerna, ungefär som maj u4.",
               "medel", {"a": 3, "b": 2}),
    T + "6": B((1, 1, 1, 1, 0), ["maj u5", "okt u6"],
               r"Greens sats runt en triangel ger $\iint_T (x + 3)\,dA$; integralen av $x$ blir noll (tyngdpunkten har $x = 0$) eller räknas med två delområden. Orienteringen $A \to B \to P$ måste kontrolleras. Mindre räkning än sektorn i maj u5."),
    T + "7": B((2, 1, 1, 1, 0), ["okt u4", "maj u6"],
               r"Divergens, ytelement för en graf och flöde genom ett paraboloidstycke. Svaret föreslår att sluta ytan och använda Gauss sats, men med (b) går även direkt beräkning snabbt ($\iint (zx + x^2 + 2z)\,dx\,dy$ över enhetsskivan). Tre delsteg, ungefär som okt u4.",
               "medel", {"a": 1, "b": 2, "c": 3}),
}
skriv(P)
