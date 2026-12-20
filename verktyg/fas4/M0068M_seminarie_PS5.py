"""Fas 4: problemseminarium 5 (u1–u8). Svaren står i lösningssammanfattningen (PS5_sammanfattning).
De är jämförda med verifieringsskripten (körda 2026-12-18), och figurerna med pdf-sidorna PS5 s. 2–3 (90 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "PS5.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0068M_seminarie_PS5_u1"] = {
    "titel": "Divergensen av tre vektorfält",
    "kort": "Beräkna divergens (tre fält)",
    "svar": [S("a", r"$\nabla \cdot \mathbf{F} = 2z - 3x + y$", r"$2z - 3x + y$", "2*z - 3*x + y", ["polynom"], "ark 3, Svar under (a)"),
             S("b", r"$\nabla \cdot \mathbf{F} = e^x$", r"$e^x$", "exp(x)", ["uttryck-e"], "ark 3, Svar under (b)"),
             S("c", r"$\nabla \cdot \mathbf{F} = 0$", r"$0$", "0", ["heltal"], "ark 3, Svar under (c)")],
    "klassificering": {"kapitel": [KAP("17.1", "huvud", [], "Divergensen räknas uttryckligen.")]},
}

P["M0068M_seminarie_PS5_u2"] = {
    "titel": "Rotationen av två vektorfält; är något konservativt?",
    "kort": "Beräkna rotation + avgör om fältet är konservativt",
    "svar": [S("a", r"$\nabla \times \mathbf{F} = \begin{pmatrix} 7 \\ -5 \\ 1 \end{pmatrix}$, $\mathbf{F}$ är inte konservativt.",
               r"$\nabla \times \mathbf{F} = (7, -5, 1)$; fältet är inte konservativt.", "[7, -5, 1]", ["vektor", "ja-nej"], "ark 4, Svar under (a)"),
             S("b", r"$\nabla \times \mathbf{F} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}$, $\mathbf{F}$ är konservativt, $\phi(x, y, z) = xe^{y + 2z}$.",
               r"$\nabla \times \mathbf{F} = \mathbf{0}$; fältet är konservativt med potentialen $\phi(x, y, z) = xe^{y + 2z}$ (plus en konstant).", "[0, 0, 0]", ["vektor", "ja-nej", "uttryck-e"], "ark 4, Svar under (b)")],
    "klassificering": {"kapitel": [KAP("17.1", "huvud", [], "Rotationen räknas uttryckligen."),
                                   KAP("16.2", "ocksa", [], "Om fälten är konservativa; i (b) anges en potential.")]},
}

P["M0068M_seminarie_PS5_u3"] = {
    "titel": "Divergensfritt fält och en vektorpotential",
    "kort": "Visa div F = 0 + bestäm G med rot G = F",
    "svar": [S(None, r"$\nabla \cdot \mathbf{F} = 0$, $\quad \mathbf{G}(x, y, z) = \begin{pmatrix} xz \\ xy \\ 3xz \end{pmatrix}$ är ett möjligt val.",
               r"$\nabla \cdot \mathbf{F} = 0$. Ett möjligt val är $\mathbf{G} = (xz,\ xy,\ 3xz)$; svaret är inte entydigt (man kan till exempel lägga till en gradient $\nabla\psi$ med $\psi_x = 0$).",
               "[x*z, x*y, 3*x*z]", ["vektorfalt"], "ark 5, Svar")],
    "klassificering": {"kapitel": [KAP("17.2", "huvud", [], "Vektorpotential: ett divergensfritt fält skrivs som en rotation."),
                                   KAP("17.1", "ocksa", [], "Divergensen och rotationen räknas.")]},
}

P["M0068M_seminarie_PS5_u4"] = {
    "titel": "Normalvektor, ytelement och orienterat ytelement för en paraboloid",
    "kort": "N, dS och N̂ dS för parametriserad paraboloid",
    "svar": [S("a", r"$\mathbf{N}(s, t) = \begin{pmatrix} -2s^2\cos(t) \\ -2s^2\sin(t) \\ s \end{pmatrix}$", r"$\mathbf{N}(s, t) = \mathbf{r}_s \times \mathbf{r}_t = (-2s^2\cos t,\ -2s^2\sin t,\ s)$ (eller en nollskild multipel)",
               "[-2*s**2*cos(t), -2*s**2*sin(t), s]", ["vektor"], "ark 5, Svar under (a)"),
             S("b", r"$dS = s\sqrt{1 + 4s^2}\, ds\, dt$", r"$dS = s\sqrt{1 + 4s^2}\, ds\, dt$", "s*sqrt(1 + 4*s**2)", ["uttryck"], "ark 5, Svar under (b)"),
             S("c", r"$\hat{\mathbf{N}}\, dS = \begin{pmatrix} 2s^2\cos(t) \\ 2s^2\sin(t) \\ -s \end{pmatrix} ds\, dt$", r"$\hat{\mathbf{N}}\, dS = (2s^2\cos t,\ 2s^2\sin t,\ -s)\, ds\, dt$",
               "[2*s**2*cos(t), 2*s**2*sin(t), -s]", ["vektor"], "ark 6, Svar under (c)")],
    "klassificering": {"kapitel": [KAP("16.5", "huvud", [], "Parametriserad yta: normalvektor och ytelement."),
                                   KAP("16.6", "ocksa", ["c"], "Orienterat ytelement med vald orientering.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan, något ovanifrån; z uppåt."},
            [O("yta", "Den uppåtöppna paraboloiden som trådmodell: ett rutnät av parameterkurvor (cirklar s = konst. och strålar t = konst.).", r"$z = x^2 + y^2$", exakt="exakt-ur-texten", stil="svarta tunna linjer, ingen fyllning"),
             O("omrade", "En liten ruta i rutnätet, till höger nära botten, är fylld: ett ytelement dS.", stil="blå")],
            [], ["trådmodell av en paraboloid", "en blå ruta på ytan", "inga axlar eller etiketter"],
            ["ytans ekvation (ur texten)"], [], KOLL.format(2, 90)),
          besk=r"Trådmodell av den uppåtöppna paraboloiden $z = x^2 + y^2$: ett rutnät av parameterkurvor ($s$ = konst. är cirklar, $t$ = konst. är bågar från botten och uppåt). En liten ruta i rutnätet är blå och illustrerar ett ytelement $dS$. Figuren har inga axlar eller etiketter."),
    ],
}

P["M0068M_seminarie_PS5_u5"] = {
    "titel": r"Arean av sadelytan $z = xy$ över enhetsskivan",
    "kort": "Area av yta (dS uttryckt i x och y, polära koordinater)",
    "svar": [S(None, r"$|Y| = \dfrac{2\pi}{3}\left( 2\sqrt{2} - 1 \right)$", r"$\dfrac{2\pi}{3}\left(2\sqrt2 - 1\right)$", "2*pi*(2*sqrt(2) - 1)/3", ["pi-multipel", "rotuttryck"], "ark 6, Svar")],
    "klassificering": {"kapitel": [KAP("16.5", "huvud", [], "Ytarea som ytintegral av dS för en graf."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen över enhetsskivan räknas i polära koordinater.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett ovanifrån."},
            [O("yta", "Sadelytan över enhetsskivan: två motstående delar av randen böjer uppåt och två nedåt.", r"$z = xy,\ x^2 + y^2 \le 1$", exakt="exakt-ur-texten", stil="blå, skuggad, ljusare i mitten nere till vänster")],
            [], ["blå sadelyta med böjd rand", "inga axlar eller etiketter"],
            ["ytans ekvation och utsnittet (ur texten)"], [], KOLL.format(2, 90)),
          besk=r"3D-bild av sadelytan $z = xy$ över enhetsskivan $x^2 + y^2 \le 1$, i blått: två motstående delar av randen böjer uppåt och två nedåt. Figuren har inga axlar eller etiketter."),
    ],
}

P["M0068M_seminarie_PS5_u6"] = {
    "titel": "Flödet genom en halvsfär (direkt i sfäriska koordinater)",
    "kort": "Flöde genom halvsfär, direkt beräkning",
    "svar": [S(None, r"$\displaystyle\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \frac{2\pi}{3}$", r"$\dfrac{2\pi}{3}$", "2*pi/3", ["pi-multipel"], "ark 7, Svar")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Flödesintegral genom halvsfären med N̂ = (x, y, z) och dS = sin φ dφ dθ.")]},
}

P["M0068M_seminarie_PS5_u7"] = {
    "titel": "Flödet ut ur en sfär med Gauss sats",
    "kort": "Gauss sats: flöde ut ur sfär (symmetri + sfäriska koordinater)",
    "svar": [S(None, r"$\displaystyle\iint_{\partial K} \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \frac{128\pi}{15}$", r"$\dfrac{128\pi}{15}$", "128*pi/15", ["pi-multipel"], "ark 7, Svar")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", [], "Gauss sats: flödet ut ur sfären är volymintegralen av div F = x²."),
                                   KAP("15.6", "ocksa", [], "Volymintegralen räknas med symmetri och sfäriska koordinater.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan."},
            [O("yta", "Sfären, ritad med ett rutnät av meridianer och breddcirklar.", r"$x^2 + y^2 + z^2 = 4$", exakt="exakt-ur-texten", stil="gulgrön, svarta rutnätslinjer"),
             O("vektor", "Många små normalpilar som pekar utåt från ytan överallt.", stil="röda pilar", orient="utåt från sfären")],
            [], ["gulgrön sfär med rutnät", "röda normalpilar utåt", "inga axlar eller etiketter"],
            ["sfärens ekvation (ur texten)"], [], KOLL.format(3, 90)),
          besk=r"En sfär (gulgrön, med ett rutnät av meridianer och breddcirklar) med många små röda pilar som pekar utåt från ytan överallt: den utåtriktade enhetsnormalen. Figuren har inga axlar eller etiketter."),
    ],
}

P["M0068M_seminarie_PS5_u8"] = {
    "titel": "Kurvintegral längs randen till sadelytan med Stokes sats",
    "kort": "Stokes sats: kurvintegral via flöde av rotationen",
    "svar": [S(None, r"$\displaystyle\int_C \mathbf{F} \cdot d\mathbf{r} = -\frac{7\pi}{2}$", r"$-\dfrac{7\pi}{2}$", "-7*pi/2", ["pi-multipel"], "ark 8, Svar")],
    "klassificering": {"kapitel": [KAP("17.5", "huvud", [], "Stokes sats: kurvintegralen blir flödet av rot F genom sadelytan."),
                                   KAP("16.6", "ocksa", [], "Flödet av rot F räknas direkt med parametriseringen (x, y, xy)."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen över enhetsskivan räknas i polära koordinater.")]},
}

skriv(P, "problemseminarium 5, 2026-12-18")
