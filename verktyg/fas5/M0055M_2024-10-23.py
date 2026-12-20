"""Fas 5 steg 3: svårighetsgrad för M0055M 2024-10-23 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och svaren (tenta241023_svar har svar med korta uträkningar)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2024-10-23_u"
P = {
    T + "1": SV(1, 1, 0, 0, 0, [("maj u3", "lattare")],
                "Tangentplan till nivåytan $x\\ln y + y\\ln z = x - y$ i $(2, 1, e)$: gradienten med logaritmderivator, och i (b) valfri vektor vinkelrät mot normalen. Rutin; maj u3 har samma tema med fler steg och en fälla.",
                "hog", {"a": 2, "b": 1}),
    T + "2": SV(1, 0, 0, 0, 0, [("maj u2", "lattare"), ("okt u2", "lattare")],
                "Tre rutinsteg à 1 p för $\\sqrt{2x + 3y}$: gradient, riktningen för snabbast växande ($\\nabla f(P)$) och taylorpolynom av ordning ett. Ingen fälla; lättare än alla ankarna.",
                "hog", {"a": 1, "b": 1, "c": 1}),
    T + "3": SV(1, 1, 1, 1, 0, [("aug u2", "ungefar-som"), ("maj u1", "ungefar-som")],
                "(a) Visa genom insättning att två givna punkter är kritiska (kvotregeln). (b) Max/min på skivan $x^2 + y^2 \\le 100$: randen parametriseras och $f$ förenklas till $\\tfrac{2}{25}(3\\cos t + 4\\sin t)$, som jämförs med de inre värdena $\\pm\\tfrac12$. Samma mall som aug u2.",
                "medel", {"a": 2, "b": 3}),
    T + "4": SV(1, 1, 2, 1, 1, [("maj u5", "svarare"), ("okt u6", "lattare")],
                "(a) är noll av symmetri. (b) $|x - y|$ kräver att man delar skivan längs $y = x$ (eller utnyttjar spegelsymmetrin) och integrerar polärt över $-3\\pi/4 \\le \\theta \\le \\pi/4$. Absolutbeloppet och de förskjutna vinkelgränserna gör (b) svårare än polära integralen i maj u5.",
                "medel", {"a": 1, "b": 4}),
    T + "5": SV(1, 0, 1, 1, 1, [("okt u3", "ungefar-som"), ("aug u3", "lattare")],
                "Fyll i integrationsgränser för samma kropp i tre ordningar; ingen integral räknas. (a) och (b) är korta, (c) kräver att man ser att $x^2 \\le y \\le 1 - z$ ger $|x| \\le \\sqrt{1 - z}$. Ovanligt format men ingen räkning.",
                "medel", {"a": 1, "b": 2, "c": 3}),
    T + "6": SV(1, 2, 1, 1, 0, [("okt u5", "svarare"), ("aug u5", "lattare")],
                "Direkt kurvintegral längs $\\mathbf r(t) = (t^2, t^3, t^4)$: logaritmerna förenklas till multipler av $\\ln t$, och integranden blir $12t\\ln t$, som kräver partiell integration. Ingen potential att utnyttja, så hela arbetet är räkning.",
                "medel"),
    T + "7": SV(2, 2, 1, 1, 1, [("maj u6", "svarare"), ("okt u4", "svarare")],
                "(a) Formulera Gauss sats och motivera att den får användas (ovanligt för Thomas tentor). (b) Flödet ut ur linsen mellan två sfärer: divergensen $z$ integreras genom skivning, med olika tvärsnittsradie under och över $z = 1/2$, vilket ger två integraler. Mer räkning än Gaussuppgifterna maj u6 och okt u4.",
                "medel", {"a": 2, "b": 4}),
}
skriv(P)
