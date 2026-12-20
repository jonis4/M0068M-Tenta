"""Fas 4: M0055M 2024-05-28 (u1–u7). Svaren är jämförda med verifieringsskripten (körda 2026-12-18)
och figurerna med tenta240528_losn.pdf (75–100 dpi översikt, 150 dpi detalj)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta240528_losn.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0055M_2024-05-28_u1"] = {
    "titel": "Gradient, snabbast avtagande och taylorpolynom av ordning ett",
    "kort": "Gradient + riktning för snabbast avtagande + linjärt taylorpolynom",
    "svar": [S("a", r"$\nabla f(x, y) = \frac{1}{(xy + 2)^2}\begin{pmatrix} 2 + y^2 \\ -2 - x^2 \end{pmatrix}$",
               r"$\nabla f(x, y) = \dfrac{1}{(xy + 2)^2}\left(2 + y^2,\ -2 - x^2\right)$", "[(2 + y**2)/(x*y + 2)**2, (-2 - x**2)/(x*y + 2)**2]", ["vektorfalt"], "s. 6, under a)"),
             S("b", r"$f$ avtar snabbast i riktningen $-\nabla f(P)$, dvs i riktningen $\bar{v} = -\hat{\imath} + \hat{\jmath} = \begin{pmatrix} -1 \\ 1 \end{pmatrix}$.",
               r"I riktningen $-\nabla f(P) = (-3, 3)$, alltså längs $(-1, 1)$ (enhetsvektorn $\tfrac{1}{\sqrt2}(-1, 1)$).", "[-1, 1]", ["vektor"], "s. 6, Svar under b)"),
             S("c", r"$-4 + 3x - 3y$", r"$p(x, y) = -4 + 3x - 3y$", "-4 + 3*x - 3*y", ["polynom"], "s. 6, sista raden under c), understruket")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", ["a", "b"], "Gradienten och riktningen för snabbast avtagande, −∇f(P)."),
                                   KAP("13.9", "ocksa", ["c"], "Taylorpolynomet av ordning ett kring P.")]},
}

P["M0055M_2024-05-28_u2"] = {
    "titel": r"Kedjeregeln för $g(x) = f(x, x^2, x^3)$: första- och andraderivata",
    "kort": "Kedjeregeln: g′ och g″ uttryckta i partiella derivator",
    "svar": [S("a", r"$f_1 + 2x \cdot f_2 + 3x^2 \cdot f_3$", r"$g'(x) = f_1 + 2xf_2 + 3x^2f_3$, där derivatorna beräknas i $(x, x^2, x^3)$.", None, ["partiella-derivator"], "s. 7, under a)"),
             S("b", r"$2f_2 + 6xf_3 + f_{11} + 4xf_{12} + 6x^2 f_{13}$" + "\n\n" + r"$+ 4x^2 f_{22} + 12x^3 f_{23} + 9x^4 f_{33}$",
               r"$g''(x) = f_{11} + 4xf_{12} + 6x^2f_{13} + 4x^2f_{22} + 12x^3f_{23} + 9x^4f_{33} + 2f_2 + 6xf_3$, där derivatorna beräknas i $(x, x^2, x^3)$ och de blandade derivatorna antas kontinuerliga ($f_{ij} = f_{ji}$).",
               None, ["partiella-derivator"], "s. 7, de två sista raderna")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln för g(x) = f(x, u(x), v(x))."),
                                   KAP("13.4", "ocksa", ["b"], "Andra ordningens partiella derivator; de blandade slås ihop (f₁₂ = f₂₁).")]},
    "figurer": [
        F("l1", R("skiss", None,
            [O("ovrigt", "Variabelträd: f överst med tre grenar till x, u och v; under u och v en gren var till x.", stil="blå")],
            [("Variabelträd", "ovanför trädet"), ("f", "överst"), ("x", "första nivån, vänster"), ("u", "första nivån, mitten"), ("v", "första nivån, höger"), ("x", "under u"), ("x", "under v")],
            ["beroendeträd f → (x, u, v), u → x, v → x"], [], [], KOLL.format(7, 75))),
    ],
}

P["M0055M_2024-05-28_u3"] = {
    "titel": r"Kritisk punkt till $2\ln x + \ln y - 4x - y$",
    "kort": "Bestäm och klassificera kritiska punkter",
    "svar": [S(None, r"$\left( \frac{1}{2}, 1 \right)$ är ett lokalt maximum.", r"$\left(\tfrac12, 1\right)$ är den enda kritiska punkten och en lokal maximipunkt.", None, ["punkter-med-typ"], "s. 8, Svar")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritisk punkt klassificeras med Hessianens kvadratiska form.")]},
}

P["M0055M_2024-05-28_u4"] = {
    "titel": "Dubbelintegral över två trianglar: symmetri och linjärt variabelbyte",
    "kort": "Dubbelintegral över triangel: symmetri + linjärt variabelbyte (jacobian)",
    "svar": [S("a", r"$\frac{1}{2} - \frac{1}{3} = \frac{3 - 2}{6} = \underline{\frac{1}{6}}$", r"$\dfrac{1}{6}$", "1/6", ["rationellt"], "s. 8, sista raden"),
             S("b", r"$100 \cdot \iint_{T'} u\, du\, dv = 100 \cdot \frac{1}{6} = \underline{\frac{50}{3}}$", r"$\dfrac{50}{3}$", "50/3", ["rationellt"], "s. 9, sista raden")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", ["a"], "Itererad dubbelintegral över triangeln; symmetrin i y = x ger ∬x dA = ∬y dA."),
                                   KAP("15.4", "ocksa", ["b"], "Linjärt variabelbyte till standardtriangeln med jacobianen 10 (avsnittet Change of Variables in Double Integrals).")]},
    "figurer": [
        F("u1", R("2d", {"axlar": ["x", "y"], "axlar_syns": True, "skalstreck": "Inga skalstreck; hörnen har etiketter.", "vy": "Två separata koordinatsystem bredvid varandra."},
            [O("omrade", "Vänster: triangeln med hörn i origo, A och B, fylld.", koord=[[0, 0], [1, 0], [0, 1]], exakt="exakt-i-figuren", stil="rosa fyllning, svart kontur"),
             O("omrade", "Höger: triangeln med hörn i origo, A och B, fylld.", koord=[[0, 0], [4, 1], [2, 3]], exakt="exakt-i-figuren", stil="ljusblå fyllning, svart kontur"),
             O("punkt", "Hörnen markerade med prickar i båda figurerna.", stil="svarta prickar")],
            [("B = (0,1)", "vänster figur, vid övre hörnet"), ("A = (1,0)", "vänster figur, under högra hörnet"), ("B = (2,3)", "höger figur, ovanför övre hörnet"), ("A = (4,1)", "höger figur, till höger om hörnet"),
             ("x", "x-axlarna"), ("y", "y-axlarna")],
            ["rosa rätvinklig triangel till vänster, blå triangel med ett hörn i origo till höger", "origo har ingen etikett"], [], [], KOLL.format(2, 100))),
        F("l1", R("skiss", dict(AX2, skalstreck="Hörnens koordinater utskrivna."),
            [O("omrade", "Triangeln T, skrafferad.", koord=[[0, 0], [1, 0], [0, 1]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("linje", "Linjen y = x genom triangeln.", r"$y = x$", exakt="exakt-i-figuren", stil="blå, tunn")],
            [("B = (0,1)", "vid övre hörnet"), ("A = (1,0)", "vid högra hörnet"), ("O", "vid origo"), ("y = x", "vid diagonalen"), ("x + y = 1", "vid hypotenusan"), ("T", "vid triangeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["triangel med symmetrilinjen y = x inritad"], [], [], KOLL.format(8, 75))),
        F("l2", R("skiss", {"axlar": ["x", "y", "u", "v"], "axlar_syns": True, "skalstreck": "Hörnens koordinater utskrivna."},
            [O("omrade", "Triangeln T i xy-planet, skrafferad.", koord=[[0, 0], [4, 1], [2, 3]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("omrade", "Triangeln T′ i uv-planet, skrafferad.", koord=[[0, 0], [1, 0], [0, 1]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("vektor", "Basvektorerna e₁ och e₂ längs u- och v-axeln.", stil="blå"),
             O("ovrigt", "Böjd pil märkt L från uv-planet till xy-planet.", stil="blå")],
            [("B = (2,3)", "xy-planet"), ("A = (4,1)", "xy-planet"), ("O", "xy-planet, origo"), ("T", "xy-planet"), ("L", "vid pilen"), ("(0,1)", "uv-planet"), ("(1,0)", "uv-planet"), ("u + v = 1", "uv-planet"), ("T′", "uv-planet"), ("ē₁", "uv-planet"), ("ē₂", "uv-planet"),
             ("x", "x-axeln"), ("y", "y-axeln"), ("u", "u-axeln"), ("v", "v-axeln")],
            ["triangeln T och standardtriangeln T′ med en pil L från T′ till T"], [], [], KOLL.format(9, 75))),
    ],
}

P["M0055M_2024-05-28_u5"] = {
    "titel": "Två sfärers skärningscirkel och volymen av linsen mellan dem",
    "kort": "Visa att skärningskurvan är en cirkel + volym av lins (skivning)",
    "svar": [S("a", r"$C$ är en cirkel i planet $z = \frac{1}{2}$ med radie $\frac{\sqrt{3}}{2}$ och sentrum i punkten $\left( 0, 0, \frac{1}{2} \right)$.",
               r"Visat: subtraktion av ekvationerna ger $z = \tfrac12$, och sedan $x^2 + y^2 = \tfrac34$. Alltså är $C$ en cirkel i planet $z = \tfrac12$ med radie $\tfrac{\sqrt3}{2}$ och centrum $\left(0, 0, \tfrac12\right)$.",
               None, ["visa"], "s. 10, sista meningen under a)"),
             S("b", r"$2\pi \cdot \frac{16 - 12 + 1}{24} = \underline{\frac{5\pi}{12}} \text{ v.e.}$", r"$\dfrac{5\pi}{12}$ v.e.", "5*pi/12", ["pi-multipel"], "s. 10, sista raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", ["b"], "Volymen som trippelintegral, räknad med symmetri och skivor i z-led (cirkelskivor med radie √(1 − z²))."),
                                   KAP("12.3", "ocksa", ["a"], "Skärningskurvan mellan två ytor bestäms och känns igen som en cirkel.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån; den gemensamma axeln lodrät."},
            [O("kropp", "Två grå sfärer med radie 1 ovanför varandra, som överlappar.", r"$x^2 + y^2 + z^2 = 1$ och $x^2 + y^2 + (z - 1)^2 = 1$", exakt="exakt-ur-texten", stil="ljusgrå, halvgenomskinliga"),
             O("kropp", "Det linsformade överlappet U.", exakt="exakt-ur-texten", stil="blå"),
             O("kurva", "Skärningscirkeln C, sedd snett som en ellips mitt i linsen.", r"$z = \tfrac12,\ x^2 + y^2 = \tfrac34$", exakt="exakt-ur-texten", stil="röd, kraftig")],
            [], ["två överlappande grå klot, blå lins i mitten, röd ellips längs linsens mitt", "inga axlar eller etiketter"],
            ["vilken sfär som är vilken och att den röda kurvan är C (ur texten)", "cirkelns läge och radie (ur lösningen)"], [], KOLL.format(3, 100)),
          besk=r"Två överlappande grå sfärer med radie 1, den ena ovanför den andra (centrum i origo och i $(0, 0, 1)$). Det linsformade överlappet (området $U$) är blått, och skärningscirkeln $C$ är ritad i rött som en ellips (en cirkel sedd snett) mitt i linsen. Figuren har inga axlar eller etiketter."),
    ],
}

P["M0055M_2024-05-28_u6"] = {
    "titel": "Virvelfritt fält: rotation, potential och kurvintegral längs sträcka",
    "kort": "Rotation + potential + kurvintegral (slutpunkt minus startpunkt)",
    "svar": [S("a", r"$\nabla \times \bar{F} = 0\hat{\imath} + 0\hat{\jmath} + 0\hat{k} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}$, dvs fältet är virvelfritt.",
               r"$\nabla \times \mathbf{F} = \mathbf{0}$", "[0, 0, 0]", ["vektor"], "s. 11, Svar under a)"),
             S("b", r"$1 \cdot e^{1 + 2 \cdot 1} - 1 \cdot e^{0 + 0} = \underline{e^3 - 1}$", r"$e^3 - 1$ (med potentialen $\phi = xe^{y + 2z}$)", "exp(3) - 1", ["uttryck-e"], "s. 12, sista raden under b)")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", ["b"], "Kurvintegral av ett vektorfält, beräknad med potentialen (slutpunkt minus startpunkt)."),
                                   KAP("16.2", "ocksa", ["b"], "Potentialen xe^{y+2z} bestäms, så fältet är konservativt."),
                                   KAP("17.1", "ocksa", ["a"], "Rotationen ∇ × F räknas komponentvis.")]},
}

P["M0055M_2024-05-28_u7"] = {
    "titel": "Paraboloid ovanför parabolisk cylinder: ytelement, flöde och area",
    "kort": "Parametriserad yta (x, y): ytelement + flöde + ställ upp area",
    "svar": [S("a", r"$\bar{r}(x, y) = \begin{pmatrix} x \\ y \\ 2 - x^2 - 2y^2 \end{pmatrix}$" + "\n\n" + r"$\hat{N}\, dS = \begin{pmatrix} 2x \\ 4y \\ 1 \end{pmatrix} dx\, dy$",
               r"$\mathbf{r}(x, y) = (x,\ y,\ 2 - x^2 - 2y^2)$ med $x^2 + y^2 \le 1$, och $\hat{\mathbf{N}}\,dS = (2x,\ 4y,\ 1)\,dx\,dy$ (plustecken, eftersom $z$-komponenten ska vara positiv).",
               "[2*x, 4*y, 1]", ["parametrisering", "vektor"], "s. 12, första raden under a) och understruket sist"),
             S("b", r"$4 \cdot \pi \cdot 1^2 = \underline{4\pi}$", r"$4\pi$", "4*pi", ["pi-multipel"], "s. 13, sista raden under b)"),
             S("c", r"$\iint_{x^2 + y^2 \le 1} \sqrt{4x^2 + 16y^2 + 1}\, dx\, dy$", r"$\operatorname{Area}(Y) = \displaystyle\iint_{x^2 + y^2 \le 1} \sqrt{4x^2 + 16y^2 + 1}\,dx\,dy$", None, ["integral"], "s. 13, under c)")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", ["a", "b"], "Orienterat ytelement och flöde genom en graf z = f(x, y) över enhetsskivan."),
                                   KAP("16.5", "ocksa", ["a", "c"], "Ytan parametriseras med x och y, och arean ställs upp som ∬‖r_x × r_y‖ dx dy.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan, något ovanifrån."},
            [O("yta", "Kupolen Y, blå och skuggad, med en böjd sadelliknande nederkant där den skärs av den paraboliska cylindern.", r"$z = 2 - x^2 - 2y^2,\ z \ge x^2$", exakt="exakt-ur-texten", stil="blå, skuggad 3D-rendering, ljusare upptill"),
             O("vektor", "Många normalpilar ut från ytan.", stil="röda pilar", orient="utåt/uppåt från kupolen; pilarna på den bortre delen syns förkortade")],
            [], ["blå kupol med böjd nederkant", "röda normalpilar utåt", "inga axlar eller etiketter"],
            ["ytans ekvationer (ur texten)"], [], KOLL.format(5, 110)),
          besk=r"3D-rendering av ytan $Y$: en blå kupolformad del av paraboloiden $z = 2 - x^2 - 2y^2$, avskuren underifrån av den paraboliska cylindern $z = x^2$, så att nederkanten är böjd och sadelliknande. Röda normalpilar pekar utåt och uppåt från ytan. Figuren har inga axlar eller etiketter."),
        F("l1", R("skiss", None,
            [O("ovrigt", "Tredje komponenten 1 i (±)(2x, 4y, 1) streckat inringad, med en pil till ordet \"positiv!\".", stil="blå, streckad"),
             O("ovrigt", "Tecknet ± i samma rad står inom parentes.", stil="blå")],
            [("positiv !", "under till höger om den inringade komponenten")], ["streckad markering i uträkningen av N̂ dS"], [], [], KOLL.format(12, 110))),
    ],
}

skriv(P, "M0055M 2024-05-28, 2026-12-18")
