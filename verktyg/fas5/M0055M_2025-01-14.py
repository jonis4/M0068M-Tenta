"""Fas 5 steg 3: svårighetsgrad för M0055M 2025-01-14 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och den handskrivna lösningen (tenta250114_losn).
Kopior: u3 → M0068M_seminarie_PS2_u4 och u5 → M0068M_seminarie_PS3b_u5 (bedöms av en annan agent; samma nivå bör gälla)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2025-01-14_u"
P = {
    T + "1": SV(1, 0, 0, 0, 0, [("maj u3", "lattare"), ("maj u2", "lattare")],
                "Normalvektor (gradienten), tangentvektor (vinkelrät mot normalen) och tangentlinje till en nivåkurva i planet. Tre rutinsteg à 1 p utan fällor; lättare än alla ankarna.",
                "hog", {"a": 1, "b": 1, "c": 1}),
    T + "2": SV(1, 1, 1, 1, 0, [("aug u4", "lattare")],
                "Kedjeregeln för $g(x, y) = f(x, x^2y)$: (a) $g_x$ är rutin, (b) den blandade derivatan $g_{xy}$ kräver produktregeln på $2xy\\,f_2$ och att derivatoperatorn tillämpas på $f_1$ och $f_2$. Ren kedjeregel; lättare än aug u4.",
                "hog", {"a": 2, "b": 3}),
    T + "3": SV(1, 1, 0, 0, 0, [("maj u2", "lattare"), ("okt u2", "lattare")],
                "En kritisk punkt till $\\ln(x + y) + x^2 - y$ fås direkt ur $f_y = 0$ ($x + y = 1$) och $f_x = 0$; hessianen ger en sadelpunkt via kvadratisk form. En punkt och inga exponentialfaktorer, så lättare än maj u2 (b). Kopierad till PS2 u4.",
                "hog"),
    T + "4": SV(1, 1, 2, 1, 0, [("okt u3", "svarare"), ("aug u3", "lattare")],
                "Dubbelintegral av $\\sin^5 x + y$ över en drake: $\\sin^5 x$ saknar praktisk primitiv i den här ordningen, så insikten att den är udda och området symmetriskt i $y$-axeln är nödvändig. Resten är en enkel itererad integral över halva draken.",
                "hog"),
    T + "5": SV(2, 1, 2, 1, 0, [("aug u1", "svarare"), ("maj u4", "svarare")],
                "(a) Skärningskurvans projektion är en ellips. (b) Volymen mellan två paraboloider över ellipsskivan: variabelbytet $x = 2u$, $y = \\sqrt2 v$ med jacobian, och sedan polära koordinater. Som aug u1 men med ellips i stället för cirkel, vilket kräver ett eget variabelbyte. Kopierad till PS3b u5.",
                "medel", {"a": 2, "b": 4}),
    T + "6": SV(1, 1, 1, 0, 0, [("okt u5", "ungefar-som")],
                "Samma mall som okt u5: rotationen (noll), en potential $x^2\\ln y - xyz$ steg för steg, och kurvintegralen som potentialskillnad mellan ändpunkterna.",
                "hog", {"a": 2, "b": 2, "c": 2}),
    T + "7": SV(1, 1, 1, 1, 0, [("aug u6", "lattare"), ("okt u4", "lattare")],
                "Sfärisk kalott given som parameteryta: $\\mathbf r_s \\times \\mathbf r_t = \\sin s\\,(x, y, z)$, och tecknet väljs så att $z$-komponenten blir positiv. (b) Flödet av $c\\,\\mathbf k$ blir en enkel integral av $\\sin s\\cos s$. Standardkryssprodukt utan ovanlig yta; lättare än aug u6.",
                "hog", {"a": 3, "b": 3}),
}
skriv(P)
