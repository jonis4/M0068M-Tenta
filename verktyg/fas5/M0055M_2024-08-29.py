"""Fas 5 steg 3: svårighetsgrad för M0055M 2024-08-29 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och den handskrivna lösningen (tenta240829_losn)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2024-08-29_u"
P = {
    T + "1": SV(1, 0, 1, 0, 0, [("maj u3", "lattare")],
                "(a) Tangentplan till en nivåyta via gradienten. (b) Tangentvektor till skärningskurvan med ett plan, som kryssprodukten av de två normalerna. Kort och rutinartat; maj u3 har samma tema men en parameterfälla och fler steg.",
                "hog", {"a": 2, "b": 2}),
    T + "2": SV(1, 1, 0, 1, 0, [("maj u2", "ungefar-som"), ("okt u2", "lattare")],
                "Kritiska punkter till ett tredjegradspolynom: två punkter, och i $(0,0)$ är $f_{xx} = 0$, så klassificeringen kräver kvadratkomplettering av $Q = -12hk + 2k^2$. Samma typ och arbetsmängd som maj u2 (b).",
                "hog"),
    T + "3": SV(1, 1, 1, 1, 0, [("maj u1", "ungefar-som"), ("aug u2", "ungefar-som")],
                "Lagranges metod för $x + 4y$ på en sned ellips: λ elimineras genom att kombinera ekvationerna ($2y = 5x$), sedan insättning i bivillkoret. Standardmall för extremvärden under bivillkor, med en enda kurva och ingen rand att dela upp.",
                "hog"),
    T + "4": SV(1, 0, 1, 0, 1, [("aug u1", "ungefar-som"), ("okt u3", "lattare")],
                "Dubbelintegral av $\\min\\{x, y\\}$ över enhetskvadraten: insikten är att dela längs $y = x$, sedan är integralerna elementära. Min-funktionen är ovanlig men räkningen är kort.",
                "hog"),
    T + "5": SV(1, 0, 1, 1, 0, [("aug u1", "ungefar-som"), ("maj u4", "lattare")],
                "Volym där gränserna för $x$ och $y$ måste härledas: $0 \\le z \\le 1 - y$ ger $y \\le 1$ och därmed $-1 \\le x \\le 1$. Sedan en polynomintegral. Fällan är att missa att $y \\le 1$ följer av $z$-gränserna.",
                "hog"),
    T + "6": SV(1, 1, 2, 1, 1, [("aug u5", "ungefar-som"), ("okt u5", "svarare")],
                "Fältet är inte konservativt, men det kan delas i en konservativ del ($\\nabla e^{y - x^2}$) och en enkel rest $(y, x^2)$. Resten integreras direkt längs parabelbågen, och den konservativa delen ger potentialskillnaden. Uppdelningen är en ovanlig idé, jämförbar med att sluta kurvan i aug u5.",
                "medel"),
    T + "7": SV(2, 1, 1, 1, 0, [("okt u4", "ungefar-som"), ("maj u6", "lattare")],
                "(a) Divergensen är 1. (b) Gauss sats ger flödet ut ur tetraedern = dess volym (formel). (c) Flödet genom en sida räknas direkt med $\\hat{\\mathbf N}dS = (2, 1, 1)\\,dx\\,dy$ över projektionstriangeln. Tre delar, orienteringen är fällan; inga tunga integraler.",
                "hog", {"a": 1, "b": 2, "c": 3}),
}
skriv(P)
