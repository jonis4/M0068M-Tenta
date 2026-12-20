"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 3b (u1–u6) mot ankarna (bedömning 2026-12-18).
Kopia: u5 ← M0055M_2025-01-14_u5 (ordagrann-med-tillagg: tipset i (b); bedömd självständigt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)

S = "M0068M_seminarie_PS3b_u"
P = {
    S + "1": B((1, 0, 0, 0, 0), ["okt u3", "aug u1"],
               r"Volymen av $0 \le x \le y \le z \le 1$ som trippelintegral. Tipset skriver ut gränserna ($0 \le x \le 1$, $x \le y \le 1$, $y \le z \le 1$), så det som återstår är tre enkla integrationer till $\tfrac16$. Klart lättare än okt u3 (b) och aug u1.",
               "hog"),
    S + "2": B((1, 1, 2, 0, 1), ["okt u3", "aug u3"],
               r"$\iiint_T (x + y + z)\, dV$ över tetraedern $ABCD$, utan tips. Insikten är dubbel: speglingen $y \mapsto -y$ tar bort $y$-termen, och speglingen i planet $z = x$ (som byter $A$ och $D$) ger $\iiint z = \iiint x$, så att det räcker med $2\iiint_T x\, dV$ över en tetraeder som delas i två standardtetraedrar. Utan symmetrierna blir gränserna besvärliga (två plan). Svårare än okt u3, lättare än aug u3, där symmetrin kombineras med ett ordningsbyte."),
    S + "3": B((1, 0, 1, 0, 0), ["okt u3", "okt u4"],
               r"$\iiint_K (xy + z)\, dV$ över konen $0 \le z \le 1 - \sqrt{x^2 + y^2}$. Tipset pekar ut båda idéerna: $xy$ är udda och ger $0$, och skivning i $z$-led ger $\int_0^1 z\,\pi(1 - z)^2\, dz = \tfrac{\pi}{12}$. Kort räkning när idéerna är givna; lättare än okt u3 (b) och okt u4.",
               "hog"),
    S + "4": B((1, 1, 0, 0, 0), ["okt u3", "okt u4"],
               r"$\iiint_H z\sqrt{x^2 + y^2}\, dV$ över halvklotet, och tipset föreslår cylindriska eller sfäriska koordinater. I cylindriska koordinater blir det $2\pi\int_0^1 r^2\,\tfrac{1 - r^2}{2}\, dr = \tfrac{2\pi}{15}$. Rutin med lite räkning; lättare än okt u3 och okt u4.",
               "hog"),
    S + "5": B((2, 1, 1, 1, 0), ["aug u1", "maj u4"],
               r"Kopia av M0055M_2025-01-14_u5 med tillägget att (b) har tipset om integrationsgränserna. (a): likställ $x^2 + 3y^2 = 8 - x^2 - y^2$ och få ellipsen $\frac{x^2}{4} + \frac{y^2}{2} = 1$. (b): volymen $\iint_D (8 - 2x^2 - 4y^2)\, dA$ över ellipsskivan, som kräver det elliptiska bytet $x = 2u$, $y = \sqrt2\, v$ (jacobian $2\sqrt2$), med svaret $8\sqrt2\,\pi$. Tipset ger bara det (a) redan visat och hjälper inte med variabelbytet, så summan blir densamma med och utan tips. Svårare än aug u1, eftersom ellipsen kräver ett eget byte med jacobian före de polära koordinaterna (fällor: jacobianen och integranden $4(u^2 + v^2)$); ungefär som maj u4.",
               "medel", {"a": 1, "b": 3}),
    S + "6": B((2, 1, 0, 1, 0), ["okt u3", "okt u4"],
               r"$z^*$ för skålen $\frac{x^2}{16} + \frac{y^2}{9} \le 1 + \frac{z^2}{4}$, $0 \le z \le 1$. Tipset ger bytet $x = 4u$, $y = 3v$, $z = 2w$ (jacobian $24$). Sedan ska två trippelintegraler, volymen $|S| = 13\pi$ och momentet $\iiint z\, dV = \tfrac{27\pi}{4}$, beräknas genom skivning, där tvärsnitten är cirkelskivor med radien $\sqrt{1 + w^2}$, vilket ger $z^* = \tfrac{27}{52}$. Fällorna är de nya gränserna $0 \le w \le \tfrac12$ och att $z = 2w$ i integranden. Ungefär som okt u3, lättare än okt u4."),
}
skriv(P)
