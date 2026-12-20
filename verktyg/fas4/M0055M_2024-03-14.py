"""Fas 4: M0055M 2024-03-14 (u1, u3–u7; u2 gjordes i fas 2). Källan har bara svar (tenta240314_svar.pdf s. 6).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (110 dpi, detalj 250 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta240314_svar.pdf s. {}, sidan som bild (110 dpi{}), 2026-12-18"
P = {}

P["M0055M_2024-03-14_u1"] = {
    "titel": "Punkter på ellipsoid där tangentplanet är parallellt med ett plan",
    "kort": "Tangentplan parallellt med givet plan (ellipsoid)",
    "svar": [S(None, r"Planen är parallella i punkterna $(1, 0, -2)$ och $(-1, 0, 2)$.", r"$(1, 0, -2)$ och $(-1, 0, 2)$",
               "[[1, 0, -2], [-1, 0, 2]]", ["punkter"], "s. 6, svar 1")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåytan och ska vara parallell med planets normal (1, 0, −8).")]},
}

P["M0055M_2024-03-14_u3"] = {
    "titel": "Största och minsta värde på triangel",
    "kort": "Största/minsta värde på område (triangel)",
    "svar": [S(None, r"Största värdet är $f(0, 0) = 0$, minsta värdet är $f(0, 5) = -15$.", r"Största värdet är $f(0, 0) = 0$ och minsta värdet är $f(0, 5) = -15$.",
               "[0, -15]", ["heltal", "punkter"], "s. 6, svar 3")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i tre delar.")]},
}

P["M0055M_2024-03-14_u4"] = {
    "titel": "Byte av integrationsordning under hyperbeln y = 1/x",
    "kort": "Skissa område + byt integrationsordning + beräkna",
    "svar": [S("a", None, r"Området $\tfrac12 \le x \le 1$, $1 \le y \le 1/x$: begränsat av linjerna $x = \tfrac12$ och $y = 1$ och hyperbeln $y = 1/x$, med hörn i $\left(\tfrac12, 1\right)$, $(1, 1)$ och $\left(\tfrac12, 2\right)$.",
               None, ["ord"], "saknas (svaret har ingen skiss)", status="ej-verifierbar"),
             S("b", r"$\int_1^2 \int_{1/2}^{1/y} ye^{xy}\, dx\, dy$", r"$I = \displaystyle\int_1^2 \int_{1/2}^{1/y} ye^{xy}\,dx\,dy$", None, ["integrationsgranser"], "s. 6, svar 4"),
             S("c", r"$2e^{1/2} - e$", r"$I = 2e^{1/2} - e = 2\sqrt{e} - e$", "2*exp(1/2) - E", ["uttryck-e"], "s. 6, svar 4")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererade dubbelintegraler: området skissas och integrationsordningen byts så att x integreras först.")]},
}

P["M0055M_2024-03-14_u5"] = {
    "titel": r"Integralerna av $x^2$, $y^2$ och $z^2$ över ett halvklot",
    "kort": "Trippelintegraler över halvklot (symmetri)",
    "svar": [S(None, r"$I_1 = I_2 = I_3 = \frac{2\pi a^5}{15}$", r"$I_1 = I_2 = I_3 = \dfrac{2\pi a^5}{15}$", "2*pi*a**5/15", ["pi-multipel", "parameter"], "s. 6, svar 5")],
    "klassificering": {"kapitel": [KAP("15.6", "huvud", [], "Trippelintegraler över halvklotet i sfäriska koordinater; symmetrin ger I₁ = I₂ = I₃ = ⅓∭ρ² dV.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Inga siffror; radien a är inte utsatt.", "vy": "Snett ovanifrån: z uppåt, x snett nedåt vänster, y snett nedåt höger."},
            [O("kropp", "Halvklotet H, ljusblått och massivt, med den plana botten (en ellips i perspektiv) i xy-planet.", r"$x^2 + y^2 + z^2 \le a^2,\ z \ge 0$", exakt="exakt-ur-texten", stil="ljusblå fyllning, svart kontur kring botten"),
             O("linje", "Axlarna ritade genom kroppen från origo; delarna inne i kroppen syns som mörkare linjer.", stil="svart/mörkblå")],
            [("x", "x-axelns pilspets, nere till vänster"), ("y", "y-axelns pilspets, nere till höger"), ("z", "z-axelns pilspets, ovanför kupolen")],
            ["blått halvklot med plan botten, axlarna genom origo i bottens mitt"], ["att radien är a (ur texten)"], [], KOLL.format(3, ""))),
    ],
}

P["M0055M_2024-03-14_u6"] = {
    "titel": "Kurvintegral runt en förskjuten ellips med Greens sats",
    "kort": "Greens sats över ellips (symmetri, tyngdpunkt)",
    "svar": [S(None, r"$\oint_C xy\, dx + (x + y)^2\, dy = \iint_D (x + 2y)\, dx\, dy = 2\pi$", r"$2\pi$", "2*pi", ["pi-multipel"], "s. 6, svar 6")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats gör kurvintegralen till ∬(x + 2y) dA över ellipsskivan.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-1.5, 3.5], "y": [-1.2, 2.4]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "Ellipsen C med centrum i (1, 0), halvaxlarna 2 (x-led) och 1 (y-led).", r"$(x - 1)^2 + 4y^2 = 4$", exakt="exakt-ur-texten", stil="ljusblå, heldragen", orient="ingen riktning utritad; texten säger moturs")],
            [("C", "inne i ellipsen till höger, ljusblå, med pil mot ellipsens övre del"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["liggande ellips som skär y-axeln till vänster om sitt centrum", "inga riktningspilar"],
            ["centrum och halvaxlar (ur ekvationen); mätning i bilden ger samma skala i x- och y-led och centrum en enhet till höger om y-axeln"], [], KOLL.format(4, "")),
          besk=r"Ellipsen $C$ i blått, utan riktningspilar, med centrum i $(1, 0)$, halvaxel 2 i $x$-led och 1 i $y$-led (från $x = -1$ till $x = 3$). Inga koordinater är utskrivna."),
    ],
}

P["M0055M_2024-03-14_u7"] = {
    "titel": "Orienterat ytelement och flöde genom en sadelyta",
    "kort": "Parametriserad yta: orienterat ytelement + flöde",
    "svar": [S("a", r"$\begin{pmatrix} -(s + t) \\ 2 \\ s - t \end{pmatrix} ds\, dt$",
               r"$\hat{\mathbf{N}}\,dS = \left(-(s + t),\ 2,\ s - t\right)\,ds\,dt$ (tecknet väljs så att $y$-komponenten $2$ är positiv).",
               "[-(s + t), 2, s - t]", ["vektor"], "s. 6, svar 7 (a)"),
             S("b", r"$\frac{8}{3}$", r"$\dfrac{8}{3}$", "8/3", ["rationellt"], "s. 6, svar 7 (b)")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Orienterat ytelement N̂ dS och flöde genom en parametriserad yta."),
                                   KAP("16.5", "ocksa", ["a"], "Ytelementet fås ur kryssprodukten av de partiella derivatorna av parametriseringen.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Inga siffror.", "vy": "z uppåt, y åt vänster, x snett bakåt uppåt vänster (delvis skymd av ytan)."},
            [O("yta", "Den sadelformade ytan Y (hyperbolisk paraboloid) med rutnät av koordinatkurvor, grå skuggning.", r"$\mathbf{r}(s, t) = (s + t,\ st,\ s - t),\ -1 \le s, t \le 1$", exakt="exakt-ur-texten", stil="grå, ljusare upptill, svart rutnät"),
             O("kurva", "En blå rät linje på ytan genom origo.", stil="blå"),
             O("kurva", "En röd rät linje på ytan genom origo.", stil="röd")],
            [("x", "x-axeln, grå och delvis skymd"), ("y", "y-axeln, till vänster"), ("z", "z-axelns spets")],
            ["grå sadelyta med rutnät", "en blå och en röd linje på ytan som korsar varandra i origo"],
            ["att linjerna är koordinatkurvor genom origo (r(s, 0) = (s, 0, s) och r(0, t) = (t, 0, −t) är räta linjer)"],
            ["Vilken av den blå och den röda linjen som är s = 0 och vilken som är t = 0 framgår inte."], KOLL.format(5, ", detalj 250 dpi"))),
    ],
}

skriv(P, "M0055M 2024-03-14, 2026-12-18")
