"""Fas 4: M0055M 2024-10-23 (u1–u7). Källan har bara svar (tenta241023_svar.pdf s. 6–8).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (110 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta241023_svar.pdf s. {}, sidan som bild (110 dpi), 2026-12-18"
P = {}

P["M0055M_2024-10-23_u1"] = {
    "titel": "Tangentplan och tangentvektor till en nivåyta med logaritmer",
    "kort": "Tangentplan + en tangentvektor till ytan",
    "svar": [S("a", r"$-x + 4y + z/e = 3$", r"$-x + 4y + \dfrac{z}{e} = 3$", "Eq(-x + 4*y + z/E, 3)", ["planekvation"], "s. 6, svar 1 a)"),
             S("b", r"t ex $\mathbf{v} = \mathbf{i} + e\,\mathbf{k}$ eller $\mathbf{v} = 4\mathbf{i} + \mathbf{j}$",
               r"Varje vektor $\mathbf{v} \ne \mathbf{0}$ med $\mathbf{v} \cdot \mathbf{N} = 0$, där $\mathbf{N} = (-1, 4, e^{-1})$; till exempel $(1, 0, e)$ eller $(4, 1, 0)$.",
               "[1, 0, E]", ["vektor"], "s. 6, svar 1 b)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåytan; tangentvektorer är vinkelräta mot den.")]},
}

P["M0055M_2024-10-23_u2"] = {
    "titel": "Gradient, snabbast växande och taylorpolynom av ordning ett",
    "kort": "Gradient + riktning för snabbast växande + linjärt taylorpolynom",
    "svar": [S("a", r"$\nabla f(x, y) = \frac{1}{2\sqrt{2x + 3y}}\begin{pmatrix} 2 \\ 3 \end{pmatrix}$",
               r"$\nabla f(x, y) = \dfrac{1}{2\sqrt{2x + 3y}}(2, 3)$; i $P$ är $\nabla f(-1, 2) = \tfrac14(2, 3)$.", "[1/sqrt(2*x + 3*y), 3/(2*sqrt(2*x + 3*y))]", ["vektorfalt"], "s. 6, svar 2 a)"),
             S("b", r"$f$ växer snabbast i riktningen $\nabla f(P)$ d v s i riktningen $\mathbf{v} = 2\mathbf{i} + 3\mathbf{j}$.",
               r"I riktningen $\nabla f(P)$, alltså längs $(2, 3)$.", "[2, 3]", ["vektor"], "s. 6, svar 2 b)"),
             S("c", r"$p(x, y) = 2 + \frac{1}{2}(x + 1) + \frac{3}{4}(y - 2) = 1 + \frac{1}{2}x + \frac{3}{4}y$",
               r"$p(x, y) = 1 + \tfrac12 x + \tfrac34 y$", "1 + x/2 + 3*y/4", ["polynom"], "s. 6, svar 2 c)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", ["a", "b"], "Gradienten och riktningen för snabbast växande."),
                                   KAP("13.9", "ocksa", ["c"], "Taylorpolynomet av ordning ett kring P.")]},
}

P["M0055M_2024-10-23_u3"] = {
    "titel": "Kritiska punkter ur nivåkurvor och största/minsta värde på en skiva",
    "kort": "Visa kritiska punkter + största/minsta värde på cirkelskiva",
    "svar": [S("a", r"Insättning visar att $\nabla f(3, 4) = \nabla f(-3, -4) = \mathbf{0}$.",
               r"Visat: med $f_x$ och $f_y$ enligt kvotregeln blir $\nabla f(3, 4) = \nabla f(-3, -4) = \mathbf{0}$.", None, ["visa"], "s. 6, svar 3 a)"),
             S("b", r"Alltså $f_{\max} = \frac{1}{2}$ och $f_{\min} = -\frac{1}{2}$.", r"Största värdet är $f(3, 4) = \tfrac12$ och minsta värdet är $f(-3, -4) = -\tfrac12$.",
               "[1/2, -1/2]", ["rationellt", "punkter"], "s. 6, svar 3 b), sista meningen")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", ["b"], "Största och minsta värde på en sluten skiva: kritiska punkter och randen (parametriserad cirkel)."),
                                   KAP("14.1", "ocksa", ["a"], "Kritiska punkter: gradienten är noll.")]},
    "figurer": [
        F("u1", R("nivakurvor", {"axlar": ["x", "y"], "axlar_syns": False, "skalstreck": "Inga axlar eller skalstreck i plotten; färgskalan till höger har skalstrecken −0,4, −0,3, …, 0,4."},
            [O("ovrigt", "Fylld konturplot med svarta nivåkurvor; färgen går från mörkblått (lägst) nere till vänster till mörkrött (högst) uppe till höger.", stil="färgskala blå–cyan–grön–gul–röd"),
             O("punkt", "Maximipunkten, svart prick mitt i slutna nivåkurvor i det mörkröda området, uppe till höger.", koord=[3, 4], exakt="exakt-ur-texten", stil="svart prick"),
             O("punkt", "Minimipunkten, svart prick mitt i slutna nivåkurvor i det mörkblå området, nere till vänster.", koord=[-3, -4], exakt="exakt-ur-texten", stil="svart prick"),
             O("kurva", "Övriga nivåkurvor är bågar som går diagonalt (uppifrån vänster nedåt höger) mellan de två områdena.", stil="svarta, tunna"),
             O("ovrigt", "Färgskala till höger om plotten.", stil="stapel från mörkblått (nederst) till mörkrött (överst)")],
            [("0.4", "färgskalan"), ("0.3", "färgskalan"), ("0.2", "färgskalan"), ("0.1", "färgskalan"), ("0", "färgskalan"), ("-0.1", "färgskalan"), ("-0.2", "färgskalan"), ("-0.3", "färgskalan"), ("-0.4", "färgskalan")],
            ["konturplot med två markerade extrempunkter", "färgskala med skalstreck −0,4 till 0,4"],
            ["punkternas koordinater (ur uppgiften; mätning i bilden stämmer med ett utsnitt ungefär −10 ≤ x, y ≤ 10)", "att färgskalans ändar ligger nära ±0,5 = f(±3, ±4)"],
            ["Plottens exakta utsnitt går inte att läsa, eftersom axlarna saknas."], KOLL.format(2)),
          besk=r"Nivåkurvor till $f$ i en fylld konturplot (färgskala från blått, ungefär $-0{,}5$, till rött, ungefär $0{,}5$; skalstreck $-0{,}4$ till $0{,}4$). Två punkter är markerade: en uppe till höger i mitten av slutna nivåkurvor i det röda området (maximum) och en nere till vänster i mitten av slutna nivåkurvor i det blå området (minimum). Övriga nivåkurvor är bågar som går diagonalt mellan dem. Plotten saknar axlar."),
    ],
}

P["M0055M_2024-10-23_u4"] = {
    "titel": r"Dubbelintegralerna av $x - y$ och $|x - y|$ över enhetsskivan",
    "kort": "Dubbelintegral med absolutbelopp (symmetri + polära koordinater)",
    "svar": [S("a", r"$\iint_D (x - y)\, dA = \iint_D x\, dA - \iint_D y\, dA = 0 - 0 = 0$", r"$0$", "0", ["heltal"], "s. 6, svar 4 a)"),
             S("b", r"$2\int_{-3\pi/4}^{\pi/4}\int_0^1 (r\cos\theta - r\sin\theta)\, r\, dr\, d\theta = \frac{4\sqrt{2}}{3}$", r"$\dfrac{4\sqrt{2}}{3}$", "4*sqrt(2)/3", ["rotuttryck"], "s. 6, svar 4 b)")],
    "klassificering": {"kapitel": [KAP("15.4", "huvud", ["b"], "Halva skivan (x ≥ y) i polära koordinater, −3π/4 ≤ θ ≤ π/4."),
                                   KAP("15.2", "ocksa", ["a"], "Symmetri: integralerna av x och y över skivan är noll.")]},
}

P["M0055M_2024-10-23_u5"] = {
    "titel": "Fyll i integrationsgränser i tre ordningar",
    "kort": "Trippelintegral: gränser i tre integrationsordningar",
    "svar": [S("a", r"$I = \int_{-1}^{1}\int_{x^2}^{1}\int_0^{1-y} f(x, y, z)\, dz\, dy\, dx$", r"$-1 \le x \le 1$: $I = \displaystyle\int_{-1}^{1}\int_{x^2}^{1}\int_0^{1-y} f\,dz\,dy\,dx$", None, ["integrationsgranser"], "s. 7, svar 5 (a)"),
             S("b", r"$I = \int_0^1\int_{-\sqrt{y}}^{\sqrt{y}}\int_0^{1-y} f(x, y, z)\, dz\, dx\, dy$", r"$-\sqrt{y} \le x \le \sqrt{y}$: $I = \displaystyle\int_0^1\int_{-\sqrt{y}}^{\sqrt{y}}\int_0^{1-y} f\,dz\,dx\,dy$", None, ["integrationsgranser"], "s. 7, svar 5 (b)"),
             S("c", r"$I = \int_0^1\int_{-\sqrt{1-z}}^{\sqrt{1-z}}\int_{x^2}^{1-z} f(x, y, z)\, dy\, dx\, dz$", r"$-\sqrt{1 - z} \le x \le \sqrt{1 - z}$ och $x^2 \le y \le 1 - z$: $I = \displaystyle\int_0^1\int_{-\sqrt{1-z}}^{\sqrt{1-z}}\int_{x^2}^{1-z} f\,dy\,dx\,dz$", None, ["integrationsgranser"], "s. 7, svar 5 (c)")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Kroppen beskrivs med olikheter i olika ordningar för itererade trippelintegraler.")]},
}

P["M0055M_2024-10-23_u6"] = {
    "titel": "Kurvintegral längs en rymdkurva med logaritmer",
    "kort": "Kurvintegral längs parameterkurva (direkt beräkning)",
    "svar": [S(None, r"$24\ln 2 - 9$", r"$24\ln 2 - 9$", "24*log(2) - 9", ["uttryck-ln"], "s. 7, svar 6, sista raden")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegral av ett vektorfält längs en parametriserad rymdkurva, räknad direkt.")]},
}

P["M0055M_2024-10-23_u7"] = {
    "titel": "Gauss sats för linsen mellan två sfärer",
    "kort": "Formulera Gauss sats + flöde ut ur lins (skivning)",
    "svar": [S("a", r"Ytan $Y$ är styckvis slät och orienterbar, så flödet beräknas med Gauss sats enligt" + "\n\n"
                 + "$$\n" + r"\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \iiint_U (\nabla \cdot \mathbf{F})\, dV" + "\n$$" + "\n\n"
                 + r"förutsatt att enhetsnormalen $\hat{\mathbf{N}}$ pekar bort från $U$.",  # fas 6: hela svaret, inte bara inledningen
               r"Gauss sats: om $U$ är ett begränsat område vars rand $\partial U$ är en styckvis slät, sluten yta med utåtriktad enhetsnormal $\hat{\mathbf{N}}$, och $\mathbf{F}$ är kontinuerligt deriverbart på $U$, så är $\displaystyle\iint_{\partial U}\mathbf{F}\cdot\hat{\mathbf{N}}\,dS = \iiint_U \nabla\cdot\mathbf{F}\,dV$. Ja, satsen kan användas: randen består av två sfäriska delytor som möts längs cirkeln i planet $z = \tfrac12$, och $\mathbf{F}$ är ett polynomfält.",
               None, ["essa", "ja-nej"], "s. 7, svar 7 a)", status="ej-verifierbar"),
             S("b", r"$\frac{5\pi}{24}$", r"$\dfrac{5\pi}{24}$", "5*pi/24", ["pi-multipel"], "s. 8, svar 7 b), sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", [], "Gauss sats: flödet ut ur linsen är volymintegralen av div F = z."),
                                   KAP("15.5", "ocksa", ["b"], "Volymintegralen räknas med skivor i z-led, med olika radie under och över z = 1/2.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån; den gemensamma axeln lodrät."},
            [O("kropp", "Två grå sfärer med radie 1 ovanför varandra, som överlappar.", r"$x^2 + y^2 + z^2 = 1$ och $x^2 + y^2 + (z - 1)^2 = 1$", exakt="exakt-ur-texten", stil="ljusgrå"),
             O("kropp", "Det linsformade överlappet U.", exakt="exakt-ur-texten", stil="blå"),
             O("kurva", "Skärningscirkeln, sedd snett som en ellips mitt i linsen.", r"$z = \tfrac12,\ x^2 + y^2 = \tfrac34$", exakt="exakt-ur-texten", stil="röd, kraftig")],
            [], ["två överlappande grå klot, blå lins i mitten, röd ellips längs linsens mitt", "inga axlar eller etiketter"],
            ["vilken sfär som är vilken, och cirkelns läge (ur texten)"], ["Figuren ser ut att vara samma som i M0055M 2024-05-28 u5."], KOLL.format(5)),
          besk=r"Två överlappande grå sfärer med radie 1, den ena ovanför den andra (centrum i origo och i $(0, 0, 1)$). Det linsformade gemensamma området $U$ är blått och skärningscirkeln är ritad i rött som en ellips mitt i linsen. Figuren har inga axlar eller etiketter."),
    ],
}

# Fas 6 (2026-12-19), andra granskningen: fel i ett mellanled i originalet (slutsvaret påverkas inte).
P["M0055M_2024-10-23_u7"]["anmarkningar"] = [{"typ": "ovrigt", "avvikelse": None, "synlig": False, "text_md": r"Fas 6 (2026-12-19): i (b) står de två delintegralernas värden i omvänd ordning, $\frac{9\pi}{4 \cdot 16} + \frac{13\pi}{4 \cdot 3 \cdot 16}$. Integralen över $0 \le z \le \tfrac12$ är $\tfrac{13\pi}{192}$ och integralen över $\tfrac12 \le z \le 1$ är $\tfrac{9\pi}{64}$ (omräknat). Summan $\tfrac{5\pi}{24}$ är rätt."}]

skriv(P, "M0055M 2024-10-23, 2026-12-18")
