"""Fas 5 steg 3: svårighetsgrad för M0055M 2024-05-28 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och den handskrivna lösningen (tenta240528_losn)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2024-05-28_u"
P = {
    T + "1": SV(1, 1, 0, 1, 0, [("maj u2", "ungefar-som"), ("okt u2", "lattare")],
                "Gradient med kvotregeln, riktningen där $f$ avtar snabbast ($-\\nabla f(P)$, teckenfälla) och taylorpolynom av ordning ett. Tre rutinsteg; kvotregeln ger lite räkning. Ungefär som riktningsderivatadelen i maj u2.",
                "hog", {"a": 2, "b": 2, "c": 2}),
    T + "2": SV(1, 1, 1, 1, 0, [("aug u4", "lattare")],
                "Kedjeregeln för $g(x) = f(x, x^2, x^3)$: (a) är rutin, (b) kräver produktregeln och att derivatoperatorn tillämpas på $f_1, f_2, f_3$, så att nio andraderivator samlas ihop (blandade är lika). Ren kedjeregel utan berättelse; lättare än aug u4.",
                "hog", {"a": 2, "b": 3}),
    T + "3": SV(1, 0, 0, 0, 0, [("maj u2", "lattare"), ("okt u2", "lattare")],
                "En kritisk punkt till $2\\ln x + \\ln y - 4x - y$ fås direkt ur två separata ekvationer, och hessianen är diagonal och negativt definit. Inga fällor; klart lättare än alla ankaruppgifter med kritiska punkter.",
                "hog"),
    T + "4": SV(2, 1, 2, 1, 1, [("aug u3", "ungefar-som"), ("okt u3", "svarare")],
                "(a) Triangeln $O, (1,0), (0,1)$ är symmetrisk i $y = x$, så $\\iint(3x - 2y) = \\iint x$. (b) En sned triangel transformeras till standardtriangeln med en linjär avbildning och jacobianen $|\\det L|$. Variabelbyte med jacobian förekommer inte i Thomas tentor och kräver att man själv hittar avbildningen. 6 p.",
                "medel", {"a": 3, "b": 4}),
    T + "5": SV(1, 1, 1, 1, 0, [("maj u4", "lattare"), ("aug u1", "svarare")],
                "(a) Skärningskurvan mellan två sfärer: subtraktion ger $z = 1/2$ och en cirkel. (b) Linsens volym genom skivning i $z$-led, med symmetri kring $z = 1/2$ (halva linsen gånger två). Integralerna är enkla polynom; mindre räkning än kalotten i maj u4.",
                "hog", {"a": 2, "b": 3}),
    T + "6": SV(1, 1, 1, 0, 0, [("okt u5", "ungefar-som")],
                "Samma mall som okt u5: rotationen räknas (blir noll), en potential $\\phi = xe^{y+2z}$ tas fram och kurvintegralen blir potentialskillnaden mellan ändpunkterna. Exponentialfaktorn kräver lite noggrannhet men ingen ny idé.",
                "hog", {"a": 2, "b": 2}),
    T + "7": SV(2, 1, 1, 1, 0, [("aug u6", "lattare"), ("okt u4", "ungefar-som")],
                "Ytan är en graf, så $x, y$ som parametrar (tipset ges) ger $\\hat{\\mathbf N}dS = (2x, 4y, 1)\\,dx\\,dy$. I (b) förenklas $\\mathbf F \\cdot \\hat{\\mathbf N}$ till konstanten 4 på ytan, och projektionen ($z \\ge x^2$ ger $x^2 + y^2 \\le 1$) måste hittas; (c) ställer upp en areaintegral. Tre delar men inga tunga integraler.",
                "medel", {"a": 2, "b": 3, "c": 3}),
}
skriv(P)
