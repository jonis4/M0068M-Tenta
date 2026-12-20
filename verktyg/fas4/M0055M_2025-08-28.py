"""Fas 4: M0055M 2025-08-28 (u1–u7). Lösningsförslaget är handskrivet (tenta250828_losn.pdf s. 4–11).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (80–110 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta250828_losn.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0055M_2025-08-28_u1"] = {
    "titel": "Tangentplan till en hyperboloid och punkter med givet tangentplan",
    "kort": "Tangentplan + punkter där tangentplanet är parallellt med ett plan",
    "svar": [S("a", r"$x + 4y - z = 4$", r"$x + 4y - z = 4$", "Eq(x + 4*y - z, 4)", ["planekvation"], "s. 4, (a), inramat"),
             S("b", r"De sökta punkterna är $\left( 2, \frac{1}{2}, -1 \right)$ och $\left( -2, -\frac{1}{2}, 1 \right)$.", r"$\left(2, \tfrac12, -1\right)$ och $\left(-2, -\tfrac12, 1\right)$",
               "[(2, 1/2, -1), (-2, -1/2, 1)]", ["punkter"], "s. 5, Svar")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåytan; tangentplanen är parallella när normalerna är parallella.")]},
}

P["M0055M_2025-08-28_u2"] = {
    "titel": "Största och minsta värde på en rektangel",
    "kort": "Max/min på rektangel (kritisk punkt + randen)",
    "svar": [S(None, r"Största värdet är $f(0, 2) = 4$. Minsta värdet är $f(0, 0) = 0$.", r"Största värdet är $f(0, 2) = 4$ och minsta värdet är $f(0, 0) = 0$.",
               "[4, 0]", ["heltal", "punkter"], "s. 6, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i fyra delar.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, skalstreck="Linjerna x = 3 och y = 2 utskrivna."),
            [O("omrade", "Rektangeln R, skrafferad.", r"$0 \le x \le 3,\ 0 \le y \le 2$", exakt="exakt-i-figuren", stil="skraffering"),
             O("linje", "Överkanten y = 2 och högerkanten x = 3.", exakt="exakt-i-figuren", stil="svart")],
            [("y = 2", "till höger om överkanten"), ("R", "till höger om rektangeln"), ("x = 3", "under högerkanten"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["skrafferad rektangel i första kvadranten"], [], [], KOLL.format(5, 80))),
        F("l2", R("skiss", None,
            [O("stracka", "Rektangelns fyra sidor, med en pil på varje sida.", stil="svart", orient="moturs: nederkanten åt höger, högerkanten uppåt, överkanten åt vänster, vänsterkanten nedåt")],
            [("C₁: y = 0", "under nederkanten"), ("C₂ = x = 3", "till höger"), ("C₃: y = 2", "ovanför överkanten"), ("C₄:", "till vänster, med pil mot vänsterkanten"), ("x = 0", "under C₄")],
            ["rektangelns rand i fyra namngivna delar"], [],
            ["Pilen på vänsterkanten syns inte tydligt i 80 dpi; etiketten C₄ har en pil som pekar mot kanten."], KOLL.format(5, 80))),
    ],
}

P["M0055M_2025-08-28_u3"] = {
    "titel": r"Kedjeregeln för $g(x, y) = f(e^x\cos y, e^x\sin y)$",
    "kort": "Kedjeregeln: g_x och g_xx uttryckta i f:s derivator",
    "svar": [S("a", r"$\underline{u f_u + v f_v}$", r"$g_x = u f_u + v f_v$ med $u = e^x\cos y$, $v = e^x\sin y$", None, ["partiella-derivator"], "s. 7, (a), understruket"),
             S("b", r"$\underline{u f_u + v f_v + u^2 f_{uu} + 2uv f_{uv} + v^2 f_{vv}}$", r"$g_{xx} = u f_u + v f_v + u^2 f_{uu} + 2uv\, f_{uv} + v^2 f_{vv}$ med $u = e^x\cos y$, $v = e^x\sin y$", None, ["partiella-derivator"], "s. 7, (b), sista raden")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln för en sammansatt funktion av två variabler."),
                                   KAP("13.4", "ocksa", ["b"], "Andraderivata; de blandade derivatorna är lika.")]},
}

P["M0055M_2025-08-28_u4"] = {
    "titel": "Dubbelintegral där integrationsordningen måste bytas",
    "kort": "Dubbelintegral: byt integrationsordning",
    "svar": [S("a", r"$\frac{1}{3}\left( 1 - \frac{1}{4} \right) = \underline{\frac{1}{4}}$", r"$\dfrac14$", "1/4", ["rationellt"], "s. 8, (a)"),
             S("b", r"$\frac{2}{3} \cdot \frac{14 - 9}{18} = \underline{\frac{5}{27}}$", r"$\dfrac{5}{27}$", "5/27", ["rationellt"], "s. 8, (b), sista raden")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererade integraler; i (b) byts integrationsordningen över triangeln.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, skalstreck="Linjerna y = x, y = 1 och x = 1 utskrivna."),
            [O("omrade", "Triangeln T under linjen y = x, ovanför x-axeln och till vänster om x = 1, skrafferad.", r"$0 \le y \le x \le 1$", exakt="exakt-i-figuren", stil="skraffering"),
             O("linje", "Linjen y = x.", r"$y = x$", exakt="exakt-i-figuren", stil="svart"),
             O("linje", "Linjerna x = 1 (lodrät) och y = 1 (vågrät).", exakt="exakt-i-figuren", stil="svart, tunna")],
            [("y = x", "uppe till höger"), ("y = 1", "till höger om den vågräta linjen"), ("T", "i triangeln"), ("x = 1", "under den lodräta linjen"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["skrafferad triangel under diagonalen y = x"], [],
            ["Bredvid texten \"Hmm… vad är primitiv funktion?\" finns en liten tecknad ansiktsfigur; den hör inte till matematiken och är inte med i rekonstruktionen."], KOLL.format(8, 80))),
    ],
}

P["M0055M_2025-08-28_u5"] = {
    "titel": r"Trippelintegraler av $\max\{x, y, z\}$",
    "kort": "Trippelintegral av max-funktion (uppdelning + symmetri)",
    "svar": [S("a", r"$\frac{1}{4} - 0 = \underline{\frac{1}{4}}$", r"$\dfrac14$", "1/4", ["rationellt"], "s. 9, (a)"),
             S("b", r"$3I_3 \overset{(a)}{=} 3 \cdot \frac{1}{4} = \underline{\frac{3}{4}}$", r"$\dfrac34$", "3/4", ["rationellt"], "s. 9, (b), sista raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Itererade trippelintegraler; kuben delas i tre symmetriska delar där max är x, y respektive z.")]},
}

P["M0055M_2025-08-28_u6"] = {
    "titel": "Kurvintegral runt enhetscirkeln med Greens sats",
    "kort": "Greens sats + symmetri + polära koordinater",
    "svar": [S(None, r"$4\pi \cdot \left( \frac{1}{4} - 0 \right) = \underline{\pi}$", r"$\pi$", "pi", ["pi-multipel"], "s. 10, sista raden")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats gör kurvintegralen till ∬(x² − 6xy + 3y²) dA över enhetsskivan."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen räknas med symmetri och polära koordinater.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, skalstreck="Inga skalstreck."),
            [O("kurva", "Enhetscirkeln C.", r"$x^2 + y^2 = 1$", exakt="exakt-i-figuren", stil="svart"),
             O("omrade", "Skivan D, skrafferad.", r"$x^2 + y^2 \le 1$", exakt="exakt-i-figuren", stil="skraffering")],
            [("C: x² + y² = 1", "uppe till höger, med streck till cirkeln"), ("D: x² + y² ≤ 1", "nere till höger, med streck till skivan"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["skrafferad cirkelskiva med axlar"], [],
            ["Ingen pil för orienteringen syns i 80 dpi; den konverterade texten säger \"moturs\", vilket följer av uppgiften."], KOLL.format(10, 80))),
    ],
}

P["M0055M_2025-08-28_u7"] = {
    "titel": "Divergens och flöde ut ur en tetraeder (Gauss sats)",
    "kort": "Divergens + flöde ut ur tetraeder med Gauss sats",
    "svar": [S("a", r"$2e^z + 3e^z + 0 = 5e^z$", r"$\nabla \cdot \mathbf{F} = 5e^z$", "5*exp(z)", ["uttryck-e"], "s. 11, (a)"),
             S("b", r"$\underline{\underline{\frac{5(e - 2)}{2}}}$", r"$\dfrac{5(e - 2)}{2}$", "5*(E - 2)/2", ["uttryck-e"], "s. 11, (b), sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", ["b"], "Gauss sats: flödet ut ur tetraedern är volymintegralen av 5e^z."),
                                   KAP("17.1", "ocksa", ["a"], "Divergensen räknas uttryckligen."),
                                   KAP("15.5", "ocksa", ["b"], "Volymintegralen räknas med skivor i z-led (triangulära tvärsnitt med arean z²/2).")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan och ovanifrån; inga axlar."},
            [O("kropp", "Enhetskuben som trådmodell (bara kanterna).", stil="svarta linjer"),
             O("kropp", "Tetraedern U inne i kuben, med ett hörn i kubens nedre hörn (origo) och tre i kubens översida.", koord=[[0, 0, 0], [0, 0, 1], [1, 0, 1], [0, 1, 1]], exakt="exakt-ur-texten", stil="blå, halvgenomskinlig"),
             O("punkt", "Tetraederns fyra hörn.", stil="svarta prickar")],
            [], ["trådmodell av en kub", "blå tetraeder med fyra markerade hörn", "inga axlar eller etiketter"],
            ["hörnens koordinater (ur olikheterna i texten)"], ["Figuren har inga axlar, så vilket hörn som är origo framgår bara av texten."], KOLL.format(3, "100 och 110")),
          besk=r"En enhetskub ritad som trådmodell (bara kanterna) med den blå tetraedern $U$ inuti: $U$ har hörnen $(0, 0, 0)$, $(0, 0, 1)$, $(1, 0, 1)$ och $(0, 1, 1)$, alltså ett hörn i kubens nedre hörn och tre i kubens översida. De fyra hörnen är markerade med prickar. Figuren har inga axlar eller etiketter; hörnens koordinater följer av olikheterna i texten."),
        F("l1", R("skiss", dict(AX2, skalstreck="Inga skalstreck."),
            [O("omrade", "Tvärsnittet T(z): triangeln i första kvadranten under linjen x + y = z, skrafferad.", r"$x, y \ge 0,\ x + y \le z$", exakt="exakt-i-figuren", stil="skraffering"),
             O("linje", "Linjen x + y = z.", exakt="exakt-i-figuren", stil="svart"),
             O("linje", "Linjen x + y = 1, längre ut.", exakt="exakt-i-figuren", stil="streckad")],
            [("T(z)", "till vänster, med pil mot triangeln"), ("x + y = 1", "uppe till höger"), ("x + y = z", "till höger"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["liten skrafferad triangel innanför en större streckad"], [], [], KOLL.format(11, 80))),
    ],
}

skriv(P, "M0055M 2025-08-28, 2026-12-18")
