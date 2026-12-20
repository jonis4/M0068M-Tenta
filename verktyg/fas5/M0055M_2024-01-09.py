"""Fas 5 steg 3: svårighetsgrad för M0055M 2024-01-09 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och den handskrivna lösningen (tenta240109_losn)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2024-01-09_u"
P = {
    T + "1": SV(1, 0, 1, 0, 0, [("maj u2", "lattare"), ("okt u2", "lattare")],
                "Tre korta delar à 1 p: gradient, riktningsderivata (riktningen måste normeras) och en riktning vinkelrät mot två gradienter, som fås med kryssprodukt. Insikten i (c) är den enda tröskeln; räkningen är minimal. Lättare än riktningsderivatadelen plus kritiska punkter i maj u2.",
                "hog", {"a": 1, "b": 2, "c": 2}),
    T + "2": SV(2, 1, 1, 1, 0, [("maj u1", "ungefar-som"), ("aug u2", "ungefar-som")],
                "(a) Tangentlinje till ellipsen via gradienten (rutin). (b) Lagranges metod för en linjär funktion på en sned ellips: λ elimineras genom kvoten av två ekvationer, sedan insättning i bivillkoret. Två delar men ingen ovanlig idé; ungefär som maj u1/aug u2 i arbetsmängd.",
                "medel", {"a": 2, "b": 3}),
    T + "3": SV(1, 1, 0, 1, 0, [("maj u2", "ungefar-som"), ("okt u2", "lattare")],
                "Kritiska punkter till $xye^{-x-y}$: produktregeln med exponentialfaktor ger två punkter, $(0,0)$ och $(1,1)$. Hessianen i $(0,0)$ har nollor på diagonalen ($Q = 2hk$), vilket kräver att man ser teckenväxlingen. Mindre räkning än okt u2 (b), som har två exponentialklassificeringar och en riktningsderivata.",
                "hog"),
    T + "4": SV(1, 1, 1, 1, 0, [("okt u3", "ungefar-som"), ("aug u1", "svarare")],
                "$\\iint_T x\\,dA$ över en triangel utan hörn på axlarna: tre linjeekvationer ska tas fram och området delas vid $x = 1$ i två delar. Integranden är enkel. Insikten är uppdelningen; fällan är fel gränslinje i någon del.",
                "hog"),
    T + "5": SV(1, 0, 1, 0, 1, [("okt u3", "lattare"), ("aug u1", "ungefar-som")],
                "(a) Förklara med ord att integralen är massan (ovanligt för Thomas tentor, men lätt). (b) Skriv integralen som itererad integral över tetraedern; projektionen är triangeln $x + y \\le 1$. Ingen integral ska räknas ut.",
                "hog", {"a": 1, "b": 2}),
    T + "6": SV(1, 1, 1, 0, 0, [("okt u5", "ungefar-som")],
                "Samma mall som okt u5: villkoret för konservativt fält, potential steg för steg, och kurvintegralen som potentialskillnad mellan ändpunkterna (parametriseringen behövs bara för start- och slutpunkt). Figuren saknar riktningspilar, men riktningen följer av parametriseringen.",
                "hog", {"a": 2, "b": 2}),
    T + "7": SV(2, 1, 2, 1, 0, [("maj u6", "ungefar-som"), ("okt u4", "svarare")],
                "Flöde genom en paraboloidkupol: uppgiften ger ingen ledning om Gauss sats, så man måste själv sluta ytan med bottenskivan. Divergensen $x + 2$ ger en udda term som försvinner av symmetri; bottenflödet $-\\iint y^2\\,dA$ räknas polärt. Svårare än okt u4, som har ledningen.",
                "medel", {"a": 1, "b": 4}),
}
skriv(P)
