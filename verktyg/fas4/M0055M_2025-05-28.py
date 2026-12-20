"""Fas 4: M0055M 2025-05-28 (u1–u7). Lösningsförslaget är handskrivet (tenta250528_losn.pdf s. 6–11).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (90–100 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta250528_losn.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0055M_2025-05-28_u1"] = {
    "titel": "Tangentplan till ellipsoid och tangentvektor till en skärningskurva",
    "kort": "Tangentplan + tangentvektor via kryssprodukt",
    "svar": [S("a", r"$2x + 3y - 3z = 10$", r"$2x + 3y - 3z = 10$", "Eq(2*x + 3*y - 3*z, 10)", ["planekvation"], "s. 6, (a), inramat"),
             S("b", r"$\begin{pmatrix} 18 \\ -11 \\ 1 \end{pmatrix}$", r"$\mathbf{v} = \mathbf{N}_1 \times \mathbf{N}_2 = (18, -11, 1)$ (eller varje nollskild multipel)", "[18, -11, 1]", ["vektor"], "s. 6, (b), understruket")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåytan: tangentplan och normalvektorer."),
                                   KAP("12.3", "ocksa", ["b"], "Tangentvektor till skärningskurvan mellan två ytor, vinkelrät mot båda normalerna.")]},
}

P["M0055M_2025-05-28_u2"] = {
    "titel": "Kritiska punkter till ett tredjegradspolynom i två variabler",
    "kort": "Kritiska punkter + klassificering",
    "svar": [S(None, r"$\boxed{(0, 0) \text{ sadelpunkt}}$" + "\n\n" + r"$\boxed{(-2, -2) \text{ lok. max.}}$",
               r"$(0, 0)$ är en sadelpunkt och $(-2, -2)$ är en lokal maximipunkt.", None, ["punkter-med-typ"], "s. 7, de två inramade svaren")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med hessianen (kvadratisk form).")]},
}

P["M0055M_2025-05-28_u3"] = {
    "titel": r"Största och minsta värde av $x + y$ på en ellips",
    "kort": "Extremvärden på ellips (parametrisering)",
    "svar": [S(None, r"$\frac{4 + 1}{\sqrt{5}} = \underline{\sqrt{5}}$" + "\n\n" + r"$\frac{-4 - 1}{\sqrt{5}} = \underline{-\sqrt{5}}$",
               r"Största värdet $\sqrt5$ antas i $\left(\tfrac{4}{\sqrt5}, \tfrac{1}{\sqrt5}\right)$ och minsta värdet $-\sqrt5$ i $\left(-\tfrac{4}{\sqrt5}, -\tfrac{1}{\sqrt5}\right)$.",
               "[sqrt(5), -sqrt(5)]", ["rotuttryck", "punkter"], "s. 8, f_max och f_min (understrukna)")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor (ellipsen)."),
                                   KAP("14.2", "ocksa", [], "Lösningen parametriserar kurvan och söker extremvärden i en variabel, i stället för Lagranges metod.")]},
}

P["M0055M_2025-05-28_u4"] = {
    "titel": r"Dubbelintegralerna av $x^2$ och $y^2$ över en triangel",
    "kort": "Dubbelintegral över triangel (uppdelning + spegelsymmetri)",
    "svar": [S("a", r"$\underline{\frac{1}{4}}$", r"$\dfrac14$", "1/4", ["rationellt"], "s. 8, (a), sista raden"),
             S("b", r"$\iint_T y^2\, dA = \iint_T x^2\, dA = \underline{\frac{1}{4}}$", r"$\dfrac14$ (triangeln är symmetrisk kring linjen $y = x$)", "1/4", ["rationellt"], "s. 9, (b)")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral med området delat i två; (b) med spegelsymmetri i y = x.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen markerade med prickar och bokstäver."),
            [O("omrade", "Triangeln T, fylld.", koord=[[1, 0], [0, 1], [-1, -1]], exakt="exakt-ur-texten", stil="blå fyllning, svarta kanter"),
             O("punkt", "Hörnen A, B och C.", koord=[[1, 0], [0, 1], [-1, -1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("A", "ovanför högra hörnet, på x-axeln"), ("B", "till höger om översta hörnet, på y-axeln"), ("C", "nedanför hörnet nere till vänster"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["blå triangel med A på positiva x-axeln, B på positiva y-axeln och C i tredje kvadranten"],
            ["hörnens koordinater (ur texten)"], [], KOLL.format(2, 100)),
          besk=r"Ett koordinatsystem med den blå triangeln $T$: hörnet $A = (1, 0)$ ligger på positiva $x$-axeln, $B = (0, 1)$ på positiva $y$-axeln och $C = (-1, -1)$ i tredje kvadranten. Axlarna går genom triangeln."),
        F("l1", R("skiss", {"axlar": [], "axlar_syns": False, "skalstreck": "Inga axlar; bara linjen x = 0 är utritad."},
            [O("omrade", "Triangeln T, skrafferad.", koord=[[1, 0], [0, 1], [-1, -1]], exakt="exakt-ur-texten", stil="blå skraffering"),
             O("linje", "Den lodräta linjen x = 0 genom B, som delar triangeln i T₁ (vänster) och T₂ (höger).", r"$x = 0$", exakt="exakt-i-figuren", stil="blå, streckad"),
             O("stracka", "Sidan CB.", r"$y = 2x + 1$", exakt="exakt-i-figuren", stil="blå"),
             O("stracka", "Sidan AB.", r"$x + y = 1$", exakt="exakt-i-figuren", stil="blå"),
             O("stracka", "Sidan CA.", r"$y = \frac{x - 1}{2}$", exakt="exakt-i-figuren", stil="blå")],
            [("B", "ovanför översta hörnet"), ("A", "under högra hörnet"), ("C", "nere till vänster"), ("T₁", "till vänster, pil in i vänstra delen"), ("T₂", "uppe till höger, pil in i högra delen"),
             ("y = 2x + 1", "uppe till vänster, pil mot CB"), ("x + y = 1", "till höger, pil mot AB"), ("y = (x − 1)/2", "under triangeln, pil mot CA"), ("x = 0", "under triangeln, vid den streckade linjen")],
            ["skrafferad triangel delad av den streckade linjen x = 0", "sidornas ekvationer utskrivna"], [], [], KOLL.format(8, 90))),
    ],
}

P["M0055M_2025-05-28_u5"] = {
    "titel": "Volymen av ett tält med liksidiga triangulära tvärsnitt",
    "kort": "Area av liksidig triangel + volym genom skivning",
    "svar": [S("a", r"$\underline{\frac{\sqrt{3}L^2}{4}}$", r"$A = \dfrac{\sqrt3}{4}L^2$", "sqrt(3)*L**2/4", ["uttryck"], "s. 9, (a), understruket"),
             S("b", r"$L(x) = 2\sqrt{a^2 - x^2}.$", r"$L(x) = 2\sqrt{a^2 - x^2}$ för $-a \le x \le a$", "2*sqrt(a**2 - x**2)", ["uttryck"], "s. 9, (b)"),
             S("c", r"$\underline{\frac{4\sqrt{3}a^3}{3}}$", r"$V = \dfrac{4\sqrt3}{3}a^3$", "4*sqrt(3)*a**3/3", ["uttryck"], "s. 10, c), sista raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Volymen genom skivning i x-led: tvärsnittsarean (a, b) integreras (c).")]},  # fas 6: 15.7 borttaget (ren volym)
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"I den handritade skissen till (b) (s. 9) står toppen på den största triangeln (vid $x = 0$, bas från $-a$ till $a$) som $(0, \frac{\sqrt3 a}{2})$. Med sidan $2a$ är höjden $\sqrt3\,a$, så toppen bör vara $(0, \sqrt3\,a)$. Svaret påverkas inte: arean räknas med formeln från (a). Ej rättat i källan."}],
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan; z uppåt, y åt höger, x snett mot betraktaren."},
            [O("kropp", "Tältet: många tunna, blå liksidiga trianglar i plan parallella med yz-planet, uppställda i x-led; störst i mitten och mindre mot kanterna.", exakt="exakt-ur-texten", stil="blå, svarta kanter"),
             O("kurva", "Den cirkulära basytans rand i xy-planet.", r"$x^2 + y^2 = a^2$", exakt="exakt-ur-texten", stil="svart, sedd snett som en ellips")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axelns pil")],
            ["tältformad kropp av blå triangelskivor", "cirkulär bas", "axlarna x, y, z"],
            ["att skivorna är liksidiga trianglar (ur texten)"], [], KOLL.format(3, 100)),
          besk=r"3D-figur av tältet: många tunna blå liksidiga trianglar som står i plan parallella med $yz$-planet och är uppställda efter varandra i $x$-led. Den största triangeln står vid $x = 0$ och trianglarna blir mindre mot kanten av den cirkulära basytan $x^2 + y^2 \le a^2$ i $xy$-planet. Axlarna $x$, $y$ och $z$ är utritade."),
        F("l1", R("skiss", None,
            [O("ovrigt", "Liksidig triangel med sidorna L.", stil="blå"),
             O("stracka", "Höjden h från toppen ned till basens mitt, med rätvinkelmarkering.", stil="blå, streckad"),
             O("pil", "Basens två halvor, var och en markerad med en dubbelpil.", stil="blå")],
            [("L", "vid vänstra sidan"), ("L", "vid högra sidan"), ("h", "vid höjden"), ("L/2", "under vänstra halvan av basen"), ("L/2", "under högra halvan av basen")],
            ["liksidig triangel med höjd och halverad bas"], [], [], KOLL.format(9, 90))),
        F("l2", R("skiss", {"axlar": ["y", "z", "x", "y"], "axlar_syns": True, "skalstreck": "Ändpunkternas koordinater utskrivna."},
            [O("stracka", "Skiss 1 (yz-planet): den största triangeln, med bas från −a till a.", exakt="exakt-ur-texten", stil="blå"),
             O("omrade", "Skiss 1: en mindre triangel T(x) inuti, skrafferad, med bas från (−√(a² − x²), 0) till (√(a² − x²), 0).", stil="blå skraffering"),
             O("kurva", "Skiss 2 (xy-planet): basytans rand, cirkeln.", r"$x^2 + y^2 = a^2$", exakt="exakt-i-figuren", stil="blå"),
             O("stracka", "Skiss 2: en lodrät korda vid ett positivt x, mellan (x, −√(a² − x²)) och (x, √(a² − x²)), kraftig.", exakt="exakt-i-figuren", stil="blå, kraftig")],
            [("z", "skiss 1"), ("y", "skiss 1"), ("(0, √3a/2)", "skiss 1, vid den största triangelns topp"), ("T(x)", "skiss 1, pil mot den mindre triangeln"), ("−a", "skiss 1"), ("a", "skiss 1"),
             ("(−√(a²−x²), 0)", "skiss 1, under"), ("(√(a²−x²), 0)", "skiss 1, under"),
             ("y", "skiss 2"), ("x", "skiss 2"), ("(x, √(a²−x²))", "skiss 2, överst"), ("x² + y² = a²", "skiss 2, till höger"), ("T(x)", "skiss 2, pil mot kordan"), ("(x, −√(a²−x²))", "skiss 2, nederst")],
            ["två triangeltvärsnitt i yz-planet", "cirkeln sedd uppifrån med kordan T(x)"], [],
            ["Etiketten (0, √3a/2) vid den största triangelns topp stämmer inte med en liksidig triangel med sidan 2a (toppen bör vara (0, √3 a)); se anmärkningen."], KOLL.format(9, 90))),
    ],
}

P["M0055M_2025-05-28_u6"] = {
    "titel": "Två kurvintegraler längs en parameterkurva",
    "kort": "Kurvintegral direkt + med potential",
    "svar": [S("a", r"$\underline{\frac{7}{6}}$", r"$\dfrac76$", "7/6", ["rationellt"], "s. 10, (a), sista ledet"),
             S("b", r"$\underline{-\ln 2}$", r"$-\ln 2$", "-log(2)", ["uttryck-ln"], "s. 10, (b), sista ledet")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegraler av vektorfält längs en parametriserad kurva."),
                                   KAP("16.2", "ocksa", ["b"], "Fältet i (b) är konservativt med potentialen ln(x² + y²).")]},
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"Figurbeskrivningen i den konverterade texten säger att figuren saknar etiketter, men axlarna är märkta $x$ och $y$ (s. 4). Figurposten (`beskrivning_md`) säger detta. Den konverterade texten är inte ändrad."}],
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck eller koordinater."),
            [O("kurva", "Kurvan C: från den vänstra ändpunkten sjunker bågen, planar ut och stiger svagt mot den högra.", exakt="exakt-ur-texten", stil="svart"),
             O("punkt", "Ändpunkterna: (1, 2) uppe till vänster (t = 1) och (3, 1) nere till höger (t = 0).", koord=[[1, 2], [3, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["kurvbåge i första kvadranten mellan två prickar", "inga riktningspilar"],
            ["ändpunkterna och genomloppsriktningen (ur parametriseringen)"], [], KOLL.format(4, 100)),
          besk=r"Ett koordinatsystem med axlarna $x$ och $y$ och kurvan $C$ i första kvadranten mellan två markerade ändpunkter: $(1, 2)$ uppe till vänster och $(3, 1)$ nere till höger. Från den vänstra ändpunkten sjunker bågen, planar ut och stiger svagt mot den högra. Figuren har inga koordinater eller riktningspilar; enligt parametriseringen går kurvan från $(3, 1)$ ($t = 0$) till $(1, 2)$ ($t = 1$)."),
    ],
}

P["M0055M_2025-05-28_u7"] = {
    "titel": "Divergens och flöde genom en halvsfär (slut ytan, Gauss)",
    "kort": "Divergens + flöde genom halvsfär med Gauss sats",
    "svar": [S("a", r"$\underline{3x^2}$", r"$\nabla \cdot \mathbf{F} = 3x^2$", "3*x**2", ["polynom"], "s. 11, (a)"),
             S("b", r"$I_1 = I_3 - I_2 = \dfrac{2\pi}{5} - \left( -\dfrac{3\pi}{4} \right) = \underline{\dfrac{23\pi}{20}}$", r"$\dfrac{23\pi}{20}$", "23*pi/20", ["pi-multipel"], "s. 11, Svar")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", ["b"], "Gauss sats för halvklotet; ytan sluts med bottenskivan."),
                                   KAP("17.1", "ocksa", ["a"], "Divergensen räknas uttryckligen."),
                                   KAP("15.6", "ocksa", ["b"], "Volymintegralen räknas i sfäriska koordinater."),
                                   KAP("16.6", "ocksa", ["b"], "Flödet genom bottenskivan räknas direkt."),
                                   KAP("15.4", "ocksa", ["b"], "Integralen över bottenskivan räknas i polära koordinater.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan, något ovanifrån; z uppåt."},
            [O("yta", "Övre halvan av enhetssfären.", r"$x^2 + y^2 + z^2 = 1,\ z \ge 0$", exakt="exakt-ur-texten", stil="blå"),
             O("kurva", "Randcirkeln i xy-planet, sedd snett som en ellips; axlarna syns genom ytan.", exakt="exakt-ur-texten", stil="svart")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axelns pil")],
            ["blå halvsfär på xy-planet", "axlarna x, y, z"], ["ytans ekvation (ur texten)"], [], KOLL.format(5, 100)),
          besk=r"3D-figur av den övre halvan av enhetssfären ($z \ge 0$) i blått, med randcirkeln i $xy$-planet och axlarna $x$, $y$ och $z$ utritade (axlarna syns genom ytan)."),
        F("l1", R("skiss", None,
            [O("yta", "Skiss 1: halvsfären Y, skrafferad, med normalpilar N̂ utåt.", stil="blå skraffering, pilar"),
             O("omrade", "Skiss 2: bottenskivan B, skrafferad, med en streckad båge ovanför och normalen N̂ nedåt.", stil="blå skraffering, pil nedåt"),
             O("kropp", "Skiss 3: halvklotet med hela randen ∂H skrafferad.", stil="blå skraffering"),
             O("text", "Skisserna är förbundna med tecknen ∪ och =.", stil="blå")],
            [("N̂", "skiss 1, uppe till höger"), ("Y", "skiss 1, nedanför"), ("∪", "mellan skiss 1 och 2"), ("B", "skiss 2, nedanför"), ("N̂", "skiss 2, vid pilen nedåt"), ("=", "mellan skiss 2 och 3"), ("∂H", "skiss 3, till höger med pil")],
            ["Y ∪ B = ∂H som tre små skisser"], [], [], KOLL.format(11, 90))),
    ],
}

skriv(P, "M0055M 2025-05-28, 2026-12-18")
