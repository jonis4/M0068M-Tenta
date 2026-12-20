"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 4 (u1–u6) mot ankarna (bedömning 2026-12-18).
Kopia: u5 ← M0055M_2025-05-28_u6 (ordagrann-med-tillagg: bara "(se figur nedan)"; bedömd självständigt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)

S = "M0068M_seminarie_PS4_u"
P = {
    S + "1": B((1, 1, 0, 0, 0), ["okt u5", "aug u5"],
               r"Fem fält: avgör om fältet är konservativt och bestäm i så fall en potential. (a) ger $x^2y - \tfrac{y^3}{3}$; (b) och (e) faller på villkoret $\partial F_1/\partial y \ne \partial F_2/\partial x$ (respektive en rotationskomponent); (c) ger $xe^{xy}$, lättast genom att integrera $F_2$ i $y$; (d) är tredimensionellt och ger $y\ln(x^2 + e^z)$. Varje del är en kort rutinuppgift; samlat blir det mer räkning, men varje del är lättare än okt u5.",
               "hog", {"a": 1, "b": 1, "c": 2, "d": 2, "e": 1}),
    S + "2": B((1, 0, 1, 0, 0), ["okt u5", "aug u5"],
               r"Välj $A$ och $B$ så att $(Axy - z^3,\ x^2,\ Bxz^2)$ blir konservativt: korsderivatorna ger $A = 2$ och $B = -3$, och sedan potentialen $x^2y - xz^3$. Insikten är att villkoren bestämmer konstanterna; räkningen är kort. Lättare än okt u5.",
               "hog"),
    S + "3": B((0, 1, 0, 0, 0), ["okt u5", "maj u5"],
               r"$\int_C y^2\, dx + (xy + y)\, dy$ längs sträckan från $(-1, 0)$ till $(1, 3)$. Tipset säger att fältet inte är konservativt och att $C$ ska parametriseras; $\mathbf r(t) = (2t - 1, 3t)$ ger integranden $36t^2$ och svaret $12$. Ren rutin; klart lättare än ankarna.",
               "hog"),
    S + "4": B((0, 0, 1, 1, 0), ["okt u5", "aug u5"],
               r"Kurvintegral av fältet från u1(c) längs en krånglig rationell parametrisering. Insikten (som tipset ger) är att använda potentialen $xe^{xy}$ och bara räkna start- och slutpunkt, $(-1, 0)$ och $(1, 2)$, vilket ger $e^2 + 1$. Fällan är att börja parametrisera direkt. Lättare än okt u5, där potentialen ska tas fram.",
               "hog"),
    S + "5": B((1, 1, 1, 0, 0), ["okt u5", "aug u5"],
               r"Kopia av M0055M_2025-05-28_u6; tillägget är bara hänvisningen ”(se figur nedan)”, så tillägget påverkar inte bedömningen. (a): $\int_C x\, dy$ direkt med den givna parametriseringen, ett polynom av grad tre. (b): man ska känna igen $\frac{2x\, dx + 2y\, dy}{x^2 + y^2}$ som $d\ln(x^2 + y^2)$ och få $\ln 5 - \ln 10 = -\ln 2$ ur ändpunkterna. Det är den insikten som bär (b). Ungefär som okt u5, lättare än aug u5.",
               "hog", {"a": 1, "b": 2}),
    S + "6": B((0, 0, 1, 0, 0), ["maj u5", "aug u5"],
               r"$\oint_C (x - y)\, dx + (x + y)\, dy$ runt triangeln med hörn $(0, 0)$, $(1, 3)$ och $(-2, 1)$. Tipset nämner Greens sats; integranden blir konstant $2$, så svaret är $2 \cdot \tfrac72 = 7$ via triangelns area. Klart lättare än Green-ankarna maj u5 och aug u5.",
               "hog"),
}
skriv(P)
