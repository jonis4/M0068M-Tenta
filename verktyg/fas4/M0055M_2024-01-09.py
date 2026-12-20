"""Fas 4: M0055M 2024-01-09 (u1–u7). Svaren är jämförda med verifieringsskripten (körda 2026-12-18)
och figurerna med tenta240109_losn.pdf (75–80 dpi översikt, 200–250 dpi detaljer)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta240109_losn.pdf s. {}, sidan som bild (75–80 dpi, detaljer 200–250 dpi), 2026-12-18"
P = {}

P["M0055M_2024-01-09_u1"] = {
    "titel": "Gradient, riktningsderivata och en riktning där två riktningsderivator är noll",
    "kort": "Gradient + riktningsderivata + riktning vinkelrät mot två gradienter",
    "svar": [S("a", r"$3\,\hat{\imath} + 0\,\hat{\jmath} + 12\,\hat{k}$", r"$\nabla f(P) = (3, 0, 12)$", "[3, 0, 12]", ["vektor"], "s. 7, under a), understruket"),
             S("b", r"$\frac{42}{\sqrt{14}}$", r"$\dfrac{42}{\sqrt{14}} = 3\sqrt{14}$", "3*sqrt(14)", ["rotuttryck"], "s. 7, under b), understruket"),
             S("c", r"$\bar{v} = t\begin{pmatrix} 4 \\ 5 \\ -1 \end{pmatrix}$ ($t \in \mathbb{R}$), t ex $\bar{v} = 4\hat{\imath} + 5\hat{\jmath} - \hat{k}$.",
               r"$\mathbf{v} = t(4, 5, -1)$ med $t \ne 0$, till exempel $\mathbf{v} = (4, 5, -1)$.", "[4, 5, -1]", ["vektor"], "s. 7, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradient och riktningsderivata; en riktning vinkelrät mot båda gradienterna fås med kryssprodukt.")]},
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"Svaret på (c) skriver $t \in \mathbb{R}$, men uppgiften kräver $\mathbf{v} \ne \mathbf{0}$, alltså $t \ne 0$. Snabbsvarstabellen skriver $t \ne 0$. Facit (`korrekt_md`) skriver $t \ne 0$; det officiella svaret står kvar ordagrant."}],
}

P["M0055M_2024-01-09_u2"] = {
    "titel": "Tangentlinje till ellips och extremvärden på ellipsen (Lagrange)",
    "kort": "Tangentlinje till nivåkurva + Lagrange på ellips",
    "svar": [S("a", r"$2x - y = 5$", r"$2x - y = 5$", "Eq(2*x - y, 5)", ["linjeekvation"], "s. 8, inramat under a)"),
             S("b", r"Största värdet är $f(3, 1) = 5$. Minsta värdet är $f(-3, -1) = -5$.",
               r"Största värdet är $f(3, 1) = 5$ och minsta värdet är $f(-3, -1) = -5$.", "[5, -5]", ["heltal", "punkter"], "s. 9, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", ["b"], "Extremvärden av 2x − y under bivillkoret att punkten ligger på ellipsen, med Lagranges metod."),
                                   KAP("13.7", "ocksa", ["a"], "Gradienten är normal till nivåkurvan och ger tangentlinjen.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-3, 3.2], "y": [-2.2, 2.2]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "Ellipsen E, snedställd med storaxeln uppåt åt höger, centrerad i origo.", r"$x^2 - 2xy + 2y^2 = 5$", exakt="exakt-ur-texten", stil="ljusblå, heldragen")],
            [("E", "inne i ellipsen till höger om y-axeln, ljusblå, med pil mot ellipsens övre högra del"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["snedställd ellips runt origo, axlarna genom mitten"],
            ["storaxelns lutning, ungefär 32° (ur ekvationen: riktningen (1, (√5 − 1)/2))", "skärningarna med axlarna, x = ±√5 och y = ±√(5/2)"], [],
            KOLL.format(2)),
          besk=r"En snedställd ellips $E$ centrerad i origo, med storaxeln uppåt åt höger (lutning ungefär $32^\circ$ enligt ekvationen). Inga koordinater är utskrivna."),
        F("l1", R("skiss", dict(AX2, skalstreck="Inga siffror utöver punkten."),
            [O("kurva", "Ellipsen E.", r"$x^2 - 2xy + 2y^2 = 5$", exakt="exakt-ur-texten", stil="blå"),
             O("punkt", "Punkten (3, 1) på ellipsen, markerad med prick.", koord=[3, 1], exakt="exakt-i-figuren", stil="prick"),
             O("linje", "Tangentlinjen genom (3, 1), lutande uppåt åt höger.", r"$2x - y = 5$", exakt="exakt-ur-texten", stil="blå")],
            [("E", "uppe till höger, med streck mot ellipsen"), ("tangentlinje", "uppe till höger"), ("(3,1)", "vid punkten"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["ellips med en markerad punkt och en tangentlinje genom den"], ["tangentlinjens ekvation (ur lösningen)"], [], KOLL.format(8))),
    ],
}

P["M0055M_2024-01-09_u3"] = {
    "titel": r"Kritiska punkter till $xye^{-x-y}$",
    "kort": "Bestäm och klassificera kritiska punkter",
    "svar": [S(None, r"$(0, 0)$ sadelpunkt, $(1, 1)$ lok. max.",
               r"$(0, 0)$ är en sadelpunkt och $(1, 1)$ är en lokal maximipunkt (med $f(1, 1) = e^{-2}$).", None, ["punkter-med-typ"], "s. 10, första raderna (Svar)")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter klassificeras med Hessianens kvadratiska form.")]},
}

P["M0055M_2024-01-09_u4"] = {
    "titel": r"Dubbelintegral av $x$ över en triangel",
    "kort": "Dubbelintegral över triangel (dela upp området)",
    "svar": [S(None, r"$\displaystyle\iint_T x\, dA = \iint_{T_1} x\, dA + \iint_{T_2} x\, dA = \frac{1}{2} + 1 = \frac{3}{2}$",
               r"$\dfrac{3}{2}$", "3/2", ["rationellt"], "s. 10, Svar")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral; triangeln delas vid x = 1 i två y-enkla delar.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-0.2, 2.4], "y": [-0.2, 2.3]}, skalstreck="Inga skalstreck; hörnen har koordinatetiketter."),
            [O("omrade", "Triangeln T, fylld.", koord=[[1, 0], [2, 2], [0, 1]], exakt="exakt-i-figuren", stil="ljusblå fyllning, svart kontur"),
             O("punkt", "Hörnen markerade med prickar.", koord=[[1, 0], [2, 2], [0, 1]], exakt="exakt-i-figuren", stil="svarta prickar")],
            [("(0,1)", "till vänster om y-axeln vid hörnet"), ("(1,0)", "under x-axeln vid hörnet"), ("(2,2)", "uppe till höger vid hörnet"), ("T", "i triangeln"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["fylld triangel med två hörn på axlarna och ett i (2, 2)"], [], [], KOLL.format(3))),
        F("l1", R("skiss", dict(AX2, skalstreck="Hörnens koordinater utskrivna."),
            [O("omrade", "Skiss 1: triangeln T, skrafferad.", koord=[[0, 1], [1, 0], [2, 2]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("linje", "Skiss 1: sidornas ekvationer utskrivna vid sidorna.", exakt="exakt-i-figuren"),
             O("omrade", "Skiss 2 (till höger): samma triangel utan axlar, delad av en lodrät linje genom (1, 0).", stil="blå"),
             O("linje", "Skiss 2: delningslinjen x = 1.", r"$x = 1$", exakt="exakt-i-figuren", stil="blå, tunn")],
            [("y = x/2 + 1", "skiss 1, ovanför övre sidan, med pil"), ("y = 2x − 2", "skiss 1, till höger, med pil"), ("x + y = 1", "skiss 1, under figuren"), ("T", "skiss 1, nere till vänster, med pil"),
             ("(0,1)", "vid hörnet"), ("(1,0)", "vid hörnet"), ("(2,2)", "vid hörnet"), ("T₁", "skiss 2, vänster del, med pil"), ("T₂", "skiss 2, höger del, med pil"), ("x = 1", "skiss 2, under delningslinjen")],
            ["triangeln med sidornas ekvationer", "samma triangel delad i T₁ och T₂ av x = 1"], [], [], KOLL.format(10))),
        F("l2", R("skiss", {"axlar": ["x", "y", "u", "v"], "axlar_syns": True, "skalstreck": "Hörnens koordinater utskrivna."},
            [O("omrade", "Triangeln T i xy-planet, skrafferad.", koord=[[0, 1], [1, 0], [2, 2]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("ovrigt", "Böjd pil från xy-planet till uv-planet (avbildningen).", stil="blå"),
             O("omrade", "Triangeln T′ i uv-planet, skrafferad.", koord=[[-1, 1], [1, 1], [0, 4]], exakt="exakt-i-figuren", stil="blå skraffering")],
            [("T", "vid triangeln i xy-planet"), ("(0,1)", "xy-planet"), ("(1,0)", "xy-planet"), ("(2,2)", "xy-planet"), ("T′", "vid triangeln i uv-planet"),
             ("(-1,1)", "uv-planet"), ("(1,1)", "uv-planet"), ("(0,4)", "uv-planet"), ("x", "x-axeln"), ("y", "y-axeln"), ("u", "u-axeln"), ("v", "v-axeln")],
            ["två trianglar med en pil emellan; T′ har en vågrät sida"], ["att avbildningen är u = x − y, v = x + y (ur texten bredvid)"], [], KOLL.format(11))),
    ],
}

P["M0055M_2024-01-09_u5"] = {
    "titel": "Tolka en trippelintegral som massa och skriv den som itererad integral",
    "kort": "Trippelintegral: tolkning (massa) + integrationsgränser",
    "svar": [S("a", r"*den totala massan av kroppen $U$ med densitet $f(x, y, z)$*",
               r"$M$ är den totala massan (i kg) av kroppen $U$ om $f$ är dess densitet: $f\,dV$ är massan av ett litet volymelement, och integralen summerar dem.",
               None, ["ord"], "s. 11, sista meningen under a)", status="ej-verifierbar"),
             S("b", r"$\int_0^1 \left( \int_0^{1-x} \left( \int_{x+y}^1 f(x, y, z)\, dz \right) dy \right) dx$",
               r"$M = \displaystyle\int_0^1 \int_0^{1-x} \int_{x+y}^{1} f(x, y, z)\,dz\,dy\,dx$ (en av sex möjliga integrationsordningar).",
               None, ["integrationsgranser"], "s. 11, under b)")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", ["b"], "Kroppen beskrivs med olikheter och trippelintegralen skrivs som itererad integral."),
                                   KAP("15.7", "ocksa", ["a"], "Massa som integralen av en densitet.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Kub sedd snett ovanifrån; det lodräta i bilden är z."},
            [O("ovrigt", "Enhetskub ritad som trådmodell med svarta kanter.", stil="svart, tunn"),
             O("kropp", "Tetraedern U, blåfylld, med ett hörn i kubens nedre främre vänstra hörn och tre hörn i kubens översida.", koord=[[0, 0, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1]], exakt="exakt-ur-texten", stil="blå fyllning"),
             O("stracka", "En tunn linje inne i den blå ytan från det nedre hörnet till ett av de övre bakre hörnen.", stil="mörkare blå, tunn"),
             O("punkt", "Tetraederns hörn markerade med små prickar.", stil="svarta prickar")],
            [], ["kub i trådmodell", "blå tetraeder med en lodrät kant längs kubens främre vänstra kant och en triangel i kubens översida"],
            ["hörnens koordinater (ur olikheterna; inga koordinater eller axlar i figuren)", "vilket hörn som är origo och vilka kanter som är x, y och z"],
            ["Vilka av kubens bakre kanter som är ritade och vilka som är dolda går inte att avgöra säkert."], KOLL.format(4)),
          besk=r"En enhetskub ritad som trådmodell, utan axlar och koordinater, med den blåfyllda kroppen $U$ inritad: en tetraeder med en lodrät kant längs kubens främre vänstra kant och en triangel i kubens översida. Enligt olikheterna är hörnen $(0,0,0)$, $(0,0,1)$, $(1,0,1)$ och $(0,1,1)$."),
        F("l1", R("skiss", None,
            [O("kropp", "Ett litet rätblock med skrafferade sidor.", stil="blå")],
            [("dV", "ovanför till höger"), ("dz", "vid den lodräta kanten"), ("dx", "under, vänster"), ("dy", "under, höger")],
            ["litet volymelement med kantlängderna dx, dy, dz"], [], [], KOLL.format(11))),
        F("l2", R("skiss", dict(AX2, skalstreck="(0,1) och (1,0) utskrivna."),
            [O("omrade", "Triangeln i xy-planet, skrafferad.", koord=[[0, 0], [1, 0], [0, 1]], exakt="exakt-i-figuren", stil="blå skraffering")],
            [("(0,1)", "vid övre hörnet"), ("(1,0)", "vid högra hörnet"), ("x + y = 1", "vid hypotenusan"), ("x = 0", "till vänster om y-axeln"), ("y = 0", "under x-axeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["rätvinklig triangel i första kvadranten"], [], [], KOLL.format(11))),
        F("l3", R("skiss", {"axlar": ["y", "z", "x"], "axlar_syns": True, "skalstreck": "Skiss 1: y = 1 − x och y = 1 på y-axeln, z = 1 utskrivet. Skiss 2: (0, z) och (z, 0)."},
            [O("omrade", "Skiss 1 (yz-planet, x fixt): området mellan linjen z = y + x och z = 1, skrafferat.", exakt="exakt-i-figuren", stil="blå skraffering"),
             O("linje", "Skiss 1: linjen z = y + x.", r"$z = y + x$", exakt="exakt-i-figuren", stil="blå"),
             O("linje", "Skiss 1: linjen z = 1.", r"$z = 1$", exakt="exakt-i-figuren", stil="blå"),
             O("punkt", "Skiss 1: punkterna (0, x) och (1 − x, 1).", koord=None, exakt="exakt-i-figuren", stil="prickar"),
             O("omrade", "Skiss 2 (xy-planet, z fixt): triangeln under linjen x + y = z, skrafferad.", exakt="exakt-i-figuren", stil="blå skraffering"),
             O("linje", "Skiss 2: linjerna x + y = z och x + y = 1.", exakt="exakt-i-figuren", stil="blå, den ena streckad")],
            [("z = y + x", "skiss 1, uppe till höger"), ("z = 1", "skiss 1, till höger"), ("(1−x,1)", "skiss 1"), ("(0,x)", "skiss 1"), ("y = 1−x", "skiss 1, under y-axeln"), ("y = 1", "skiss 1, under y-axeln"),
             ("(0,z)", "skiss 2"), ("(z,0)", "skiss 2"), ("x + y = 1", "skiss 2"), ("x + y = z", "skiss 2"), ("z", "skiss 1, axel"), ("y", "skiss 1, axel och skiss 2, axel"), ("x", "skiss 2, axel")],
            ["två snitt av kroppen: ett för fixt x och ett för fixt z"], [], ["Vilken av linjerna i skiss 2 som är streckad går inte att avgöra säkert i 75 dpi."], KOLL.format(12))),
    ],
}

P["M0055M_2024-01-09_u6"] = {
    "titel": "Konservativt fält och kurvintegral längs en krånglig parameterkurva",
    "kort": "Konservativt fält: potential + kurvintegral (bara ändpunkterna)",
    "svar": [S("a", r"$\phi(x, y) = xy^2 + x^3 + D$",
               r"Ja, $\mathbf{F}$ är konservativt med potentialen $\phi(x, y) = x^3 + xy^2$ (plus en godtycklig konstant).", "x**3 + x*y**2", ["ja-nej", "polynom"], "s. 12, inramat under a)"),
             S("b", r"$30 - 5 = \underline{25}$", r"$25$", "25", ["heltal"], "s. 13, sista raden under b)")],
    "klassificering": {"kapitel": [KAP("16.2", "huvud", ["a"], "Villkor för konservativt fält och bestämning av potential."),
                                   KAP("16.4", "ocksa", ["b"], "Kurvintegralen fås som potentialens slutvärde minus startvärde.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [0, 3.6], "y": [0, 2.6]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "Kurvan C.", r"$x = 3t(2t - 1) + (t - 1)^2,\ y = t(2t - 1) + 2(t - 1)^2,\ 0 \le t \le 1$", exakt="exakt-ur-texten", stil="ljusblå, heldragen", orient="ingen riktning utritad"),
             O("punkt", "Ändpunkterna markerade med prickar.", koord=[[1, 2], [3, 1]], exakt="exakt-ur-texten", stil="ljusblå prickar"),
             O("ovrigt", "Kurvans vänstra vändpunkt nära y-axeln, ungefär (0,11; 0,98) (t = 5/14).", exakt="exakt-ur-texten")],
            [("C", "inne i kurvans båge, ljusblå, med pil mot kurvans nedre del")],
            ["blå kurva från en prick uppe till vänster ned mot y-axeln och sedan svagt stigande åt höger till en prick", "inga riktningspilar"],
            ["ändpunkternas koordinater (1, 2) och (3, 1) och vändpunkten (ur parametriseringen); mätning i bilden ger samma skala i båda leden"], [], KOLL.format(5))),
        F("l1", R("skiss", dict(AX2, skalstreck="Ändpunkternas koordinater utskrivna."),
            [O("kurva", "Kurvan C från (1, 2) ned åt vänster, runt och åt höger till (3, 1).", stil="blå", orient="från (1, 2) till (3, 1): en pil nedåt vänster nära startpunkten och en pil åt höger på den nedre delen"),
             O("punkt", "Ändpunkterna.", koord=[[1, 2], [3, 1]], exakt="exakt-i-figuren", stil="prickar")],
            [("(1,2)", "vid startpunkten"), ("(3,1)", "vid slutpunkten"), ("C", "ovanför kurvan, med streck"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["kurva från (1, 2) till (3, 1) med två riktningspilar"], [], [], KOLL.format(13))),
    ],
}

P["M0055M_2024-01-09_u7"] = {
    "titel": "Divergens och flöde genom paraboloid med Gauss sats",
    "kort": "Divergens + flöde genom paraboloid (Gauss, lock)",
    "svar": [S("a", r"$0 + x + 2 = \underline{x + 2}$", r"$\nabla \cdot \mathbf{F} = x + 2$", "x + 2", ["polynom"], "s. 13, under a), understruket"),
             S("b", r"$81\pi - \left( -\frac{81\pi}{4} \right) = 81 \cdot \frac{5\pi}{4} = \underline{\underline{\frac{405\pi}{4}}}$", r"$\dfrac{405\pi}{4}$", "405*pi/4", ["pi-multipel"], "s. 14, sista raden")],
    "klassificering": {"kapitel": [
        KAP("17.4", "huvud", ["b"], "Gauss sats efter att paraboloiden slutits med bottenskivan z = 0."),
        KAP("17.1", "ocksa", ["a"], "Divergensen av ett vektorfält."),
        KAP("16.6", "ocksa", ["b"], "Flödet genom bottenskivan med nedåtriktad normal räknas direkt."),
        KAP("15.5", "ocksa", ["b"], "Volymintegralen räknas med skivor i z-led (arean π(9 − z) per skiva); x-termen försvinner av symmetri."),
        KAP("15.4", "ocksa", ["b"], "Integralen av y² över bottenskivan räknas i polära koordinater.")]},
    "figurer": [
        F("l1", R("skiss", {"axlar": ["x", "z"], "axlar_syns": True, "skalstreck": "Inga siffror.", "vy": "Från sidan, något ovanifrån: z uppåt, x snett nedåt höger."},
            [O("yta", "Paraboloidkupolen Y med vågräta skuggningslinjer.", r"$z = 9 - x^2 - y^2,\ z \ge 0$", exakt="exakt-ur-texten", stil="blå"),
             O("vektor", "Flera normalpilar ut från kupolen.", stil="blå, kraftiga pilspetsar", orient="utåt från kupolen; de övre pekar uppåt-utåt, de nedre ser ut att peka snett nedåt-utåt")],
            [("Y: z = 9 − x² − y², z ≥ 0", "till höger, med streck mot kupolen"), ("N̂ (N̂·k̂ > 0)", "till höger, med streck mot en normal"), ("z", "överst"), ("x", "nere till höger")],
            ["kupol med utåtriktade normalpilar"], [],
            ["De nedre normalpilarna ser ut att peka snett nedåt, fast N̂ enligt texten har positiv z-komponent; troligen en perspektivskiss."], KOLL.format(13))),
        F("l2", R("skiss", None,
            [O("yta", "Kupolens kontur, streckad.", stil="blå, streckad"),
             O("omrade", "Bottenskivan B, skrafferad.", r"$z = 0,\ x^2 + y^2 \le 9$", exakt="exakt-ur-texten", stil="blå skraffering"),
             O("vektor", "Normalen N̂ på B, rakt nedåt.", koord=[0, 0, -1], exakt="exakt-i-figuren", stil="blå pil", orient="nedåt")],
            [("B: z = 0, x² + y² ≤ 9", "till höger, med streck mot skivan"), ("N̂ = (0, 0, −1)", "under skivan"), ("dS = dxdy", "under skivan, till höger")],
            ["streckad kupol över en skrafferad bottenskiva med en nedåtriktad normal"], [], [], KOLL.format(13))),
    ],
}

skriv(P, "M0055M 2024-01-09, 2026-12-18")
