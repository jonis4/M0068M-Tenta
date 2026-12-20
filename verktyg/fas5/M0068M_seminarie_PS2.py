"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 2 (u1–u12) mot ankarna (bedömning 2026-12-18).
Kopior: u2 ← M0055M_2025-03-13_u2, u3 ← M0055M_2026-01-13_u2, u4 ← M0055M_2025-01-14_u3 (bedömda självständigt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)

S = "M0068M_seminarie_PS2_u"
P = {
    S + "1": B((1, 1, 0, 0, 0), ["maj u2", "okt u5"],
               r"Taylorpolynom av ordning ett till $\arctan(y/x)$ kring $(1, \sqrt3)$: två partiella derivator via kedjeregeln, $f(P) = \pi/3$ och insättning. Mekaniskt; lättare än maj u2.",
               "hog"),
    S + "2": B((1, 1, 0, 0, 0), ["maj u2", "okt u5"],
               r"Ordagrann kopia av M0055M_2025-03-13_u2. Taylorpolynom av ordning två till $\ln(x + y) + x^2 - y$ kring $(-\tfrac12, \tfrac32)$: fem partiella derivator i punkten och insättning; $x + y = 1$ gör värdena enkla. Inget knep; lättare än maj u2, som också kräver klassificering.",
               "hog"),
    S + "3": B((1, 1, 0, 1, 0), ["maj u2", "okt u2"],
               r"Kopia av M0055M_2026-01-13_u2 med tillägget att tipset nämner hessianen. Kritiska punkter till $4xy - 2y^2 - x^4$: $y = x$ ger $x^3 = x$ och tre punkter, sedan klassificering med hessianen (en sadel, två maxima). Fällan är att tappa $x = 0$ eller teckenfel i determinanten. Ungefär som maj u2, lättare än okt u2 där ekvationerna är svårare. Tipset ändrar inte summan, eftersom hessianen är standardmetoden.",
               "hog"),
    S + "4": B((1, 1, 0, 0, 0), ["maj u2", "okt u2"],
               r"Ordagrann kopia av M0055M_2025-01-14_u3. $\ln(x + y) + x^2 - y$: $f_x = 0$ och $f_y = 0$ ger direkt $x + y = 1$ och $x = -\tfrac12$, alltså en kritisk punkt, och hessianen visar en sadelpunkt. Kort; lättare än maj u2.",
               "hog"),
    S + "5": B((1, 1, 1, 1, 1), ["okt u2", "maj u2"],
               r"Fyra kritiska punkter till $(x^2 + y)e^{-x^2 - 4y^2}$: faktorn $e^{\ldots}$ ska brytas ut, och systemet $x(1 - x^2 - y) = 0$, $1 - 8y(x^2 + y) = 0$ ger en fallindelning med andragradsekvationer. Klassificeringen sker ovanligt nog ur en nivåkurvefigur i stället för med hessianen. Ungefär som okt u2 ($e^{x+y}$-typ), svårare än maj u2."),
    S + "6": B((0, 0, 1, 0, 0), ["aug u2", "maj u1"],
               r"$T = 5xy + 20$ på cirkeln $x^2 + y^2 = 4$; tipset säger att man ska parametrisera, och $xy = 2\sin 2t$ ger svaret direkt. Bara randen och ingen inre analys; klart lättare än aug u2 och maj u1.",
               "hog"),
    S + "7": B((1, 1, 0, 1, 0), ["maj u1", "aug u2"],
               r"$x^2 + 4y$ på ellipsen $3x^2 + 4y^2 = 12$: parametrisera eller eliminera $x^2 = 4 - \tfrac43 y^2$, vilket ger en andragradsfunktion i $y$ på $[-\sqrt3, \sqrt3]$. Fällan är intervallet för $y$, så att toppen jämförs med ändpunkterna. Bara randen; lättare än maj u1 och aug u2.",
               "hog"),
    S + "8": B((2, 1, 0, 1, 0), ["okt u1", "maj u1"],
               r"Max och min av $y(1 - 3xy)$ på triangeln $0 \le y \le x \le 1$: inre kritiska punkter (inga i det inre) och tre randsträckor, varav $y = x$ ger $x - 3x^3$ och $x = 1$ ger $y - 3y^2$, plus hörnen. Samma typ och omfattning som triangeln i okt u1 och ellipshalvan i maj u1.",
               "hog"),
    S + "9": B((2, 1, 0, 1, 0), ["okt u1", "aug u2"],
               r"Max och min av $x^3 - xy + \tfrac12 y^2$ på $x^2 \le y \le 1$: inre punkter ur $3x^2 = y$ och $y = x$ (där $(0, 0)$ hamnar på randen och $(\tfrac13, \tfrac13)$ ligger inne), randen $y = x^2$ ger ett fjärdegradspolynom och $y = 1$ ett tredjegradspolynom, plus hörnen $(\pm1, 1)$. Ungefär som okt u1 och aug u2.",
               "hog"),
    S + "10": B((1, 1, 1, 0, 0), ["maj u1", "aug u2"],
                r"Lagrange för $x + 3y$ på ellipsen $x^2 + 3xy + 4y^2 = 4$: $\lambda$ elimineras ur $1 = \lambda(2x + 3y)$ och $3 = \lambda(3x + 8y)$, vilket ger $y = -3x$, och insättning i bivillkoret. En kurva utan inre del; lättare än maj u1 och aug u2, där både inre och rand ska undersökas."),
    S + "11": B((1, 1, 1, 1, 1), ["maj u1", "okt u2"],
                r"Största $x$ på slingan $x^3 - 3xy + y^3 = 0$ i första kvadranten: Lagrange ger $x = y^2$ ($3y^2 - 3x = 0$), och insättning ger $y^3 = 2$, alltså $x = \sqrt[3]{4}$. Ovanligt upplägg: $f = x$ och en implicit kurva där origo är singulärt och måste uteslutas för hand. Svårare än maj u1, ungefär som okt u2."),
    S + "12": B((2, 1, 1, 1, 0), ["okt u1", "okt u2"],
                r"Lagrange i tre variabler, $x^2 + y^2 + 3(z - 1)^2$ på ellipsoiden $\tfrac{x^2}{4} + y^2 + z^2 = 4$: ekvationerna ger fallen $x = 0$ eller $\lambda = 4$, och $y = 0$ eller $\lambda = 1$, vilket ger flera fall att kombinera och kandidater att jämföra. Fallanalysen är fällan. Svårare än okt u1, ungefär som okt u2."),
}
skriv(P)
