"""Fas 5 steg 3: svårighetsgrad för M0055M 2025-08-28 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömt ur uppgiften och det handskrivna lösningsförslaget (tenta250828_losn.pdf)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2025-08-28_u"
P = {
    T + "1": B((1, 0, 1, 1, 0), ["maj u3", "maj u2"],
               r"(a) är ett rutintangentplan. (b) kräver insikten att tangentplanen är parallella när $\nabla f = t\,\mathbf N_p$, och att $t$ bestäms genom insättning i ytans ekvation; båda tecknen på $t$ ger en punkt. Lättare än maj u3.",
               "hog", {"a": 1, "b": 3}),
    T + "2": B((1, 0, 0, 1, 0), ["maj u1", "okt u1"],
               r"Max och min av $x + 2y - xy$ på en rektangel: en inre kritisk punkt och fyra randsidor där $f$ blir linjär. Inga knep; fällan är att glömma hörnen. Lättare än maj u1 och okt u1, eftersom randfunktionerna är linjära.",
               "hog"),
    T + "3": B((1, 1, 1, 1, 0), ["aug u4"],
               r"Kedjeregeln för $g = f(e^x\cos y, e^x\sin y)$: (a) ger $g_x = uf_u + vf_v$, och (b) kräver att operatorn tillämpas igen med produktregeln, så att termerna $uf_u$ och $vf_v$ inte glöms bort. Andraderivatan är den klassiska svårigheten; lättare än aug u4, som har fler steg.",
               "medel", {"a": 1, "b": 3}),
    T + "4": B((1, 2, 2, 0, 0), ["aug u3", "okt u3"],
               r"(a) är en rak itererad integral. (b) saknar primitiv funktion i given ordning, så man måste byta integrationsordning över triangeln och sedan göra två substitutioner ($u = 1 + 3xy$, $v = 1 + 3x^2$). Deluppgift (b) är lika krävande som (a) i aug u3, men uppgiften som helhet är lättare.",
               "medel", {"a": 1, "b": 4}),
    T + "5": B((1, 0, 2, 1, 1), ["aug u3", "okt u6"],
               r"Trippelintegraler av $\max\{x, y, z\}$. (a) är lätt när man ser att $f = z$ i området. (b) kräver insikten att dela kuben i tre symmetriska delar där max är $x$, $y$ respektive $z$, och att (a) då ger svaret $3 \cdot \frac14$. Ingen räkning – en ren idéuppgift. Ovanlighet 1, inte 2: samma mall som M0055M 2024-08-29 u4 ($\min\{x, y\}$), som också har 1 (konsistenskontrollen 2026-12-18).",
               "medel", {"a": 2, "b": 4}),
    T + "6": B((1, 1, 1, 1, 0), ["maj u5", "okt u6"],
               r"Greens sats runt enhetscirkeln ger $\iint_D (x^2 - 6xy + 3y^2)\,dA$; $xy$-termen försvinner av symmetri och $x^2$, $y^2$ ger lika bidrag, så resten är en enkel polär integral. Mindre räkning än sektorn i maj u5.",
               "hog"),
    T + "7": B((2, 1, 1, 0, 0), ["okt u4", "maj u6"],
               r"Divergensen $5e^z$ och flödet ut ur tetraedern med Gauss sats. Ytan är redan sluten, så ingen bit behöver läggas till eller dras ifrån; volymintegralen räknas med triangulära tvärsnitt ($z^2/2$) och två partiella integrationer. Lättare än okt u4 och maj u6, där ytan måste slutas.",
               "medel", {"a": 1, "b": 3}),
}
skriv(P)
