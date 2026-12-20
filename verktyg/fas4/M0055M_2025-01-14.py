"""Fas 4: M0055M 2025-01-14 (u1–u7). Lösningsförslaget är handskrivet (tenta250114_losn.pdf s. 6–13).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (90 dpi, detaljer i 200 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta250114_losn.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0055M_2025-01-14_u1"] = {
    "titel": "Normalvektor, tangentvektor och tangentlinje till en nivåkurva",
    "kort": "Normal + tangentvektor + tangentlinje till kurva",
    "svar": [S("a", r"$\begin{pmatrix} 1 \\ 4 \end{pmatrix}$", r"$\mathbf{n} = \nabla f(2, 5) = (1, 4)$ (eller varje nollskild multipel)", "[1, 4]", ["vektor"], "s. 6, a), understruket"),
             S("b", r"$\begin{pmatrix} -4 \\ 1 \end{pmatrix}$", r"$\mathbf{v} = (-4, 1)$ (eller varje nollskild multipel)", "[-4, 1]", ["vektor"], "s. 6, b), understruket"),
             S("c", r"$x + 4y = 22$", r"$x + 4y = 22$", "Eq(x + 4*y, 22)", ["linjeekvation"], "s. 6, c), inramat")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåkurvan; tangentvektor och tangentlinje följer av den.")]},
    "figurer": [
        F("l1", R("skiss", None,
            [O("kurva", "Kurvan C, en båge som går nedåt från vänster till höger.", stil="blå"),
             O("punkt", "Punkten P på kurvan.", stil="ring"),
             O("vektor", "Normalen n̄ från P, snett uppåt höger.", stil="blå pil", orient="bort från kurvan"),
             O("vektor", "Tangenten v̄ från P, snett uppåt vänster längs kurvan.", stil="blå pil", orient="åt vänster längs tangenten"),
             O("ovrigt", "Rätvinkelmarkering mellan n̄ och v̄.", stil="blå")],
            [("n̄", "vid normalens spets"), ("v̄", "till vänster under tangentpilen"), ("P", "under punkten"), ("C", "vid kurvans högra ände")],
            ["kurva genom P med två vinkelräta pilar (normal och tangent)"], [],
            ["Etiketten vid tangentpilen är handskriven och liknar en liggande triangel; den tolkas som v̄."], KOLL.format(6, "90 och 200"))),
    ],
}

P["M0055M_2025-01-14_u2"] = {
    "titel": r"Kedjeregeln för $g(x, y) = f(x, x^2 y)$, första och blandad andraderivata",
    "kort": "Kedjeregeln: g_x och g_xy uttryckta i f:s derivator",
    "svar": [S("a", r"$f_1(u, v) + 2xy\, f_2(u, v)$", r"$g_x = f_1(x, x^2y) + 2xy\, f_2(x, x^2y)$", None, ["partiella-derivator"], "s. 7, a), sista ledet"),
             S("b", r"$x^2 f_{12}(u, v) + 2x\, f_2(u, v) + 2x^3 y\, f_{22}(u, v)$", r"$g_{xy} = x^2 f_{12} + 2x\, f_2 + 2x^3 y\, f_{22}$, alla derivator tagna i $(x, x^2y)$", None, ["partiella-derivator"], "s. 7, b), inramat")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln för en sammansatt funktion av två variabler."),
                                   KAP("13.4", "ocksa", ["b"], "Blandad andraderivata.")]},
}

P["M0055M_2025-01-14_u3"] = {
    "titel": "Kritisk punkt och dess typ för en funktion med logaritm",
    "kort": "Kritisk punkt + klassificering",
    "svar": [S(None, r"$\left( -\frac{1}{2}, \frac{3}{2} \right)$ sadelpunkt.", r"$\left(-\tfrac12, \tfrac32\right)$ är den enda kritiska punkten, och den är en sadelpunkt.",
               None, ["punkter-med-typ"], "s. 8, Svar (inramat)")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med hessianen (kvadratisk form).")]},
}

P["M0055M_2025-01-14_u4"] = {
    "titel": "Dubbelintegral över ett drakformat område med symmetri",
    "kort": "Dubbelintegral med symmetri (udda/jämn i x)",
    "svar": [S(None, r"$9 - 6 + 1 = \underline{4}$", r"$4$", "4", ["heltal"], "s. 9, översta uträkningen")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral; symmetri i y-axeln gör att den udda delen sin⁵x ger noll.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen är markerade med prickar och bokstäver."),
            [O("omrade", "Det fyrhörnade området U (drakform), fyllt.", koord=[[0, 0], [1, 1], [0, 3], [-1, 1]], exakt="exakt-ur-texten", stil="ljusblå fyllning, mörka kanter"),
             O("linje", "Den del av y-axeln som ligger i U, ritad som en linje genom området från O till B.", stil="mörkare blå"),
             O("punkt", "Hörnen A, B och C.", koord=[[1, 1], [0, 3], [-1, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("B", "till höger om översta hörnet"), ("A", "till höger om högra hörnet"), ("C", "till vänster om vänstra hörnet"), ("U", "mitt i området, till höger om y-axeln"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["fylld drake med spetsen i origo och toppen i B", "y-axeln delar området mitt itu"],
            ["hörnens koordinater (ur texten)"], ["O är inte utskriven i figuren; det nedersta hörnet ligger i origo."], KOLL.format(2, 90)),
          besk=r"Det fyrhörnade området $U$, fyllt i ljusblått, med hörnen $O = (0, 0)$ (i origo, utan etikett), $A = (1, 1)$, $B = (0, 3)$ och $C = (-1, 1)$. Området har formen av en drake med spetsen nedåt i origo, och $y$-axeln går mitt igenom det från $O$ till $B$, så att det är symmetriskt kring $y$-axeln."),
        F("l1", R("skiss", dict(AX2, skalstreck="Inga skalstreck; hörnen markerade med prickar."),
            [O("omrade", "Draken U, skrafferad.", koord=[[0, 0], [1, 1], [0, 3], [-1, 1]], exakt="exakt-ur-texten", stil="blå skraffering"),
             O("linje", "Kanten OA.", r"$y = x$", exakt="exakt-i-figuren", stil="blå"),
             O("linje", "Kanten AB.", r"$y = 3 - 2x$", exakt="exakt-i-figuren", stil="blå"),
             O("omrade", "U₁, högra halvan (mellan y = x och y = 3 − 2x).", stil="pil med etikett"),
             O("omrade", "U₂, vänstra halvan.", stil="pil med etikett")],
            [("B", "vid översta hörnet"), ("A", "nedanför högra hörnet"), ("C", "till vänster om vänstra hörnet"), ("O", "under origo"), ("U₁", "uppe till höger, pil in i högra halvan"), ("U₂", "uppe till vänster, pil in mot mitten"),
             ("y = 3 − 2x", "uppe till höger, pil mot kanten AB"), ("y = x", "under x-axeln, pil mot kanten OA"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["skrafferad drake delad av y-axeln", "etiketterna U₁ och U₂ med pilar", "kanternas ekvationer y = 3 − 2x och y = x"], [],
            ["Vid spetsen av pilen från U₁ finns ett litet kryss; dess betydelse framgår inte."], KOLL.format(8, "90 och 200"))),
    ],
}

P["M0055M_2025-01-14_u5"] = {
    "titel": "Volymen mellan två paraboloider",
    "kort": "Skärningskurvans projektion (ellips) + volym med variabelbyte",
    "svar": [S("a", r"$\frac{x^2}{4} + \frac{y^2}{2} = 1$", r"Projektionen är $\dfrac{x^2}{4} + \dfrac{y^2}{2} = 1$, en ellips med halvaxlarna $2$ och $\sqrt{2}$.",
               None, ["visa"], "s. 9, a), inramat"),
             S("b", r"$16\sqrt{2} \cdot \frac{\pi}{2} = \underline{8\sqrt{2}\pi}$", r"$V = 8\sqrt{2}\,\pi$", "8*sqrt(2)*pi", ["pi-multipel", "rotuttryck"], "s. 10, b), sista raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", ["b"], "Volymen som trippelintegral mellan två ytor över ellipsskivan."),
                                   KAP("15.4", "ocksa", ["b"], "Variabelbyte x = 2u, y = √2 v (jacobian) och sedan polära koordinater."),
                                   KAP("12.3", "ocksa", ["a"], "Skärningskurvans projektion i xy-planet identifieras som en ellips.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån; z-axeln lodrät."},
            [O("kropp", "Kroppen mellan paraboloiderna: avlång, spetsig nedtill och rundad upptill.", r"$x^2 + 3y^2 \le z \le 8 - x^2 - y^2$", exakt="exakt-ur-texten", stil="blå, skuggad 3D-rendering"),
             O("kurva", "Skärningskurvan C, en sluten kurva som böljar runt kroppen (lutande, sadelliknande).", exakt="exakt-ur-texten", stil="röd, streckad")],
            [], ["blå avlång kropp", "röd streckad sluten kurva runt kroppen", "inga axlar eller etiketter"],
            ["ytornas ekvationer (ur texten)"], [], KOLL.format(3, 90)),
          besk=r"3D-rendering (blå, utan axlar och etiketter) av kroppen mellan paraboloiderna $z = x^2 + 3y^2$ (nedtill, uppåtöppen) och $z = 8 - x^2 - y^2$ (upptill, nedåtöppen). Kroppen är avlång och lodrät, och skärningskurvan $C$ är ritad som en röd streckad sluten kurva som böljar runt kroppen."),
        F("l1", R("skiss", {"axlar": ["x", "z", "x", "y"], "axlar_syns": True, "skalstreck": "Skiss 2: punkterna (2, 0) och (0, √2) utskrivna."},
            [O("kurva", "Skiss 1 (snitt i xz-planet): uppåtöppen parabel, heldragen.", r"$z = x^2 + 3x^2$ (så står det)", exakt="exakt-i-figuren", stil="blå"),
             O("kurva", "Skiss 1: nedåtöppen parabel, streckad.", r"$z = 8 - x^2 - y^2$", exakt="exakt-i-figuren", stil="blå, streckad"),
             O("punkt", "Skiss 1: parablernas två skärningspunkter, med C utpekad.", stil="prickar"),
             O("kurva", "Skiss 2: ellipsen i xy-planet.", r"$x^2 + 2y^2 = 4$", exakt="exakt-i-figuren", stil="blå"),
             O("punkt", "Skiss 2: punkterna (2, 0) och (0, √2) på ellipsen.", koord=[[2, 0], [0, 1.4142]], exakt="exakt-i-figuren", stil="prickar")],
            [("z", "skiss 1"), ("x", "skiss 1"), ("C", "skiss 1, med pil mot skärningspunkten"), ("z = x² + 3x²", "skiss 1, till höger"), ("z = 8 − x² − y²", "skiss 1, till höger"),
             ("y", "skiss 2"), ("x", "skiss 2"), ("(0,√2)", "skiss 2, överst"), ("(2,0)", "skiss 2, till höger"), ("C", "skiss 2, uppe till höger"), ("x² + 2y² = 4", "skiss 2, nederst till höger")],
            ["skiss 1: två parabler som skär varandra", "skiss 2: ellipsen med halvaxlarna utmärkta"], [],
            ["Etiketten z = x² + 3x² är originalets skrivfel (AV-9); den uppåtöppna parabeln är z = x² + 3y²."], KOLL.format(9, 90))),
    ],
}

P["M0055M_2025-01-14_u6"] = {
    "titel": "Rotation, potential och kurvintegral för ett fält med logaritm",
    "kort": "Rotation + potential + kurvintegral (konservativt fält)",
    "svar": [S("a", r"$\begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix} = \underline{\bar{0}}$", r"$\nabla \times \mathbf{F} = \mathbf{0}$", "[0, 0, 0]", ["vektor"], "s. 11, a), sista ledet"),
             S("b", r"$\boxed{\phi(x, y, z) = x^2\ln y - xyz + C}$", r"$\phi(x, y, z) = x^2\ln y - xyz + C$", "x**2*log(y) - x*y*z", ["uttryck-ln"], "s. 11, b), Svar"),
             S("c", r"$25\ln 2 - 29$", r"$25\ln 2 - 29$", "25*log(2) - 29", ["uttryck-ln"], "s. 12, c), sista raden")],
    "klassificering": {"kapitel": [KAP("16.2", "huvud", ["b", "c"], "Konservativt fält: potential och kurvintegral som potentialskillnad."),
                                   KAP("17.1", "ocksa", ["a"], "Rotationen räknas uttryckligen."),
                                   KAP("16.4", "ocksa", ["c"], "Kurvintegral av ett vektorfält.")]},
}

P["M0055M_2025-01-14_u7"] = {
    "titel": "Orienterat ytelement och flöde genom en sfärisk kalott",
    "kort": "Ytelement N̂ dS för parameteryta + flöde av konstant fält",
    "svar": [S("a", r"$\begin{pmatrix} x \\ y \\ z \end{pmatrix}\sin s\, ds\, dt$", r"$\hat{\mathbf{N}}\,dS = (x, y, z)\sin s\,ds\,dt = \sin s\,(\sin s\cos t, \sin s\sin t, \cos s)\,ds\,dt$",
               "[sin(s)**2*cos(t), sin(s)**2*sin(t), sin(s)*cos(s)]", ["vektor"], "s. 12, a), sista ledet"),
             S("b", r"$\underline{\frac{3\pi c}{4}}$", r"$\dfrac{3\pi c}{4}$", "3*pi*c/4", ["pi-multipel"], "s. 13, b), första lösningen")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Orienterat ytelement för en parameteryta och flödesintegral."),
                                   KAP("17.4", "ocksa", ["b"], "Alternativ lösning: Gauss sats med en sluten yta (skivan B).")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån; z-axeln lodrät."},
            [O("yta", "Enhetssfären.", r"$x^2 + y^2 + z^2 = 1$", exakt="exakt-ur-texten", stil="ljusgrå, skuggad"),
             O("yta", "Den översta kalotten Y.", r"$z \ge \tfrac12$", exakt="exakt-ur-texten", stil="blå"),
             O("kurva", "Kalottens rand, cirkeln där z = 1/2, sedd snett som en ellips.", r"$z = \tfrac12,\ x^2 + y^2 = \tfrac34$", exakt="exakt-ur-texten", stil="streckad")],
            [], ["grå sfär med blå kalott upptill", "streckad randcirkel", "inga axlar eller etiketter"],
            ["kalottens läge (ur texten)"], [], KOLL.format(5, 90)),
          besk=r"Enhetssfären i grått, där den översta kalotten ($z \ge \tfrac12$) är blå. Det är ytan $Y$. Kalottens rand är en streckad cirkel, som syns snett ovanifrån som en ellips. Figuren har inga axlar eller etiketter."),
        F("l1", R("skiss", None,
            [O("ovrigt", "Tredje komponenten z i (x, y, z) streckat inringad, med en pil till texten \"Skall vara > 0\".", stil="blå, streckad"),
             O("ovrigt", "Under sin s en klammer med \"≥ 0\"; tecknet ± i samma rad står inom parentes.", stil="blå")],
            [("Skall vara > 0", "under den inringade komponenten"), ("≥ 0", "under sin s")], ["streckad markering i uträkningen av N̂ dS"], [], [], KOLL.format(12, 90))),
        F("l2", R("skiss", None,
            [O("omrade", "Skivan B, ritad snett som en skrafferad ellips.", r"$z = \tfrac12,\ x^2 + y^2 \le \tfrac34$", exakt="exakt-ur-texten", stil="blå skraffering"),
             O("kurva", "En streckad båge ovanför skivan.", stil="blå, streckad"),
             O("vektor", "Normalen N̂ från skivans mitt.", stil="blå pil", orient="nedåt")],
            [("B", "uppe till höger, med streck till skivan"), ("N̂ = (0, 0, −1)", "under skivan, vid pilen")],
            ["skrafferad skiva med en normal nedåt"], [],
            ["Den streckade bågen ovanför skivan är troligen skivans bortre kant eller kalotten antydd; det framgår inte."], KOLL.format(13, "90 och 200"))),
    ],
}

# Fas 6 (2026-12-19), steg 5: konverteringen rättade ett skrivfel tyst.
P["M0055M_2025-01-14_u7"]["anmarkningar"] = [{"typ": "ovrigt", "avvikelse": None, "synlig": False, "text_md": r"Fas 6 (2026-12-19): pdf:en har ”den del del av enhetssfären” (ordet dubblerat). Konverteringen, och därmed uppgiftstexten, har rättat det tyst till ”den del av”. Innehållet påverkas inte."}]

skriv(P, "M0055M 2025-01-14, 2026-12-18")
