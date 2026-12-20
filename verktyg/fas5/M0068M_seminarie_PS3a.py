"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 3a (u1–u8) mot ankarna (bedömning 2026-12-18).
Kopia: u2 ← M0055M_2025-03-13_u4 (samma-uppgift-omformulerad; bedömd självständigt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)

S = "M0068M_seminarie_PS3a_u"
P = {
    S + "1": B((1, 0, 0, 0, 0), ["okt u3", "aug u1"],
               r"$\iint_U x\, dA$ mellan $y = x^2$ och $y = x + 2$; tipset pekar ut skärningspunkterna $x = -1, 2$, och sedan återstår en $y$-enkel integral av ett polynom. Klart lättare än okt u3 (a) och aug u1.",
               "hog"),
    S + "2": B((1, 1, 1, 0, 0), ["okt u3", "aug u3"],
               r"Samma uppgift som M0055M_2025-03-13_u4, omformulerad (gränserna fylls i i en given mall). Gränser i båda ordningarna för $\frac{4}{x + 1} \le y \le 7 - 2x$: skärningspunkterna ur $2x^2 - 5x - 3 = 0$, och för den $x$-enkla beskrivningen ska hyperbeln lösas ut som $x = \frac4y - 1$ och $y$-gränserna $1$ och $8$ hittas. Inget ska räknas ut; lättare än okt u3 och aug u3.",
               "hog"),
    S + "3": B((1, 0, 1, 0, 0), ["okt u3", "aug u1"],
               r"$\iint_T (5 + 3y)\, dA$ över triangeln med hörn $(-1, 0)$, $(0, 0)$ och $(1, 2)$. Insikten är att den tredje sidan är $y = x + 1$ och att en $x$-enkel beskrivning ($y - 1 \le x \le \frac y2$) undviker uppdelning; konstanttermen blir $5|T|$. Kort räkning; lättare än okt u3.",
               "hog"),
    S + "4": B((1, 0, 1, 0, 0), ["aug u3", "okt u3"],
               r"$\int_0^3\int_{x^2}^9 x\cos(y^2)\, dy\, dx$: ordningen måste bytas till $0 \le x \le \sqrt y$, vilket ger $\tfrac12\int_0^9 y\cos(y^2)\, dy = \tfrac14\sin 81$. Tipset säger att gränserna ska ändras, så insikten är bara halv. Samma idé som aug u3 (a) men utan symmetridelen, alltså lättare än aug u3.",
               "hog"),
    S + "5": B((0, 0, 0, 0, 0), ["aug u1", "okt u3"],
               r"$\iint 2xy\, dA$ över en kvarts cirkelskiva med radie 3, och uppgiften säger att polära koordinater ska användas: integranden blir $r^3\sin 2\theta$, och integralen faktoriserar direkt till $\tfrac{81}{4}$. Ren rutin; klart lättare än alla ankare.",
               "hog"),
    S + "6": B((0, 1, 0, 0, 0), ["aug u1", "okt u3"],
               r"$\iint \frac{x + y}{(x^2 + y^2)^{3/2}}\, dA$ över den övre halva cirkelringen $1 \le r \le 2$, i polära koordinater: integranden blir $\frac{\cos\theta + \sin\theta}{r}$, alltså $\int_0^\pi(\cos\theta + \sin\theta)\, d\theta \cdot \ln 2 = \ln 4$. Lite mer räkning än u5 men samma rutin; klart lättare än ankarna.",
               "hog"),
    S + "7": B((1, 1, 1, 0, 1), ["okt u3", "aug u3"],
               r"$\iint_Q (7x^2 + 3xy + 5y^2)\, dA$ över romben $|x| + |y| \le 1$. Tipset räknar upp symmetrilinjerna, men man måste själv använda dem: $3xy$ är udda och försvinner, och speglingen i $y = x$ ger $\iint y^2 = \iint x^2$, så integralen blir $12\iint_Q x^2 = 48\int_0^1 (x^2 - x^3)\, dx = 4$. Symmetriargument av samma slag som i aug u3 (b), men utan ordningsbytet; ungefär som okt u3."),
    S + "8": B((1, 0, 0, 1, 1), ["okt u3", "aug u1"],
               r"$\iint_T (2x + y)\, dA$ över triangeln med hörn $(0, 0)$, $(2, 3)$ och $(-1, 2)$, med det givna variabelbytet $x = 2u - v$, $y = 3u + 2v$: hörnen avbildas på standardtriangeln, jacobianen är $7$ och integranden blir $7u$, vilket ger $\tfrac{49}{6}$. Bytet är givet, så insikten är liten. Fällan är att förenkla integranden: lösningen i källan skriver $4u$ (se konverteringsanmärkningen). Variabelbyte med jacobian förekommer inte i ankarna, därav ovanlighet 1. Lättare än okt u3."),
}
skriv(P)
