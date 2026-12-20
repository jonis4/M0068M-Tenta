"""Fas 4: M0055M 2026-01-13 (u1–u7). Det finns ingen officiell lösning: alla svar är omräknade
(status endast-omraknat) och kontrollerade mot verifieringsskripten (körda 2026-12-18) och för hand.
Figurerna är jämförda med pdf-sidorna (M0055M_260113, 100 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "M0055M_260113 s. {}, övre delen av sidan som bild (100 dpi), 2026-12-18"
P = {}


def OM(del_, korr, maskin, form):
    """Omräknat svar: officiellt svar saknas."""
    return S(del_, None, korr, maskin, form, None, status="endast-omraknat")


P["M0055M_2026-01-13_u1"] = {
    "titel": "Riktningar för största ökning och konstant djup i en sjö",
    "kort": "Gradientens riktning + riktning längs nivåkurvan",
    "svar": [OM("a", r"I gradientens riktning: $\nabla f(1, -2) = (-24, 12)$, alltså $\mathbf{v} = (-2, 1)$ (eller varje positiv multipel).", "[-2, 1]", ["vektor"]),
             OM("b", r"Vinkelrätt mot gradienten: $\mathbf{v} = (1, 2)$ eller $\mathbf{v} = (-1, -2)$.", "[1, 2]", ["vektor"])],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten ger riktningen för största ökning; riktningsderivatan är noll vinkelrätt mot den.")]},
}

P["M0055M_2026-01-13_u2"] = {
    "titel": "Kritiska punkter till ett fjärdegradspolynom",
    "kort": "Kritiska punkter + klassificering",
    "svar": [OM(None, r"$(0, 0)$ är en sadelpunkt; $(1, 1)$ och $(-1, -1)$ är lokala maximipunkter.", None, ["punkter-med-typ"])],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med hessianen.")]},
}

P["M0055M_2026-01-13_u3"] = {
    "titel": "Största och minsta värde av en linjär funktion på en sfär",
    "kort": "Lagrange: extremvärden på sfär",
    "svar": [OM(None, r"Största värdet är $f(2, 1, -2) = 9$ och minsta värdet är $f(-2, -1, 2) = -9$.", "[9, -9]", ["heltal", "punkter"])],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor med Lagranges metod.")]},
}

P["M0055M_2026-01-13_u4"] = {
    "titel": "Area och integral av y över en triangel",
    "kort": "Dubbelintegral över triangel (area + ∬y dA)",
    "svar": [OM("a", r"$2$", "2", ["heltal"]),
             OM("b", r"$2$", "2", ["heltal"])],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererade dubbelintegraler över triangeln (i y-led delad vid x = 0, eller i x-led).")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck eller koordinater."),
            [O("omrade", "Triangeln T, fylld.", r"$|x| \le y \le \frac{x + 4}{3}$", exakt="exakt-ur-texten", stil="blå fyllning, svarta kanter"),
             O("punkt", "Hörnen.", koord=[[0, 0], [-1, 1], [2, 2]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("T", "i triangeln, till höger om y-axeln"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["blå triangel med spetsen i origo", "sidorna längs y = −x och y = x, den övre sidan svagt stigande"],
            ["hörnens koordinater (ur olikheten)"], [], KOLL.format(2)),
          besk=r"Ett koordinatsystem med den blå triangeln $T$. Ett hörn ligger i origo, ett uppe till vänster i andra kvadranten och ett längre upp till höger i första kvadranten. Sidorna från origo följer $y = -x$ och $y = x$, och den övre sidan är en svagt stigande linje. Hörnens koordinater är inte utskrivna; ur olikheten följer att de är $(0, 0)$, $(-1, 1)$ och $(2, 2)$."),
    ],
}

P["M0055M_2026-01-13_u5"] = {
    "titel": "Volym genom två integrationsordningar",
    "kort": "Trippelintegral: volym + nya gränser i annan ordning",
    "svar": [OM("a", r"$|U| = \dfrac{4}{15}$", "4/15", ["rationellt"]),
             OM("b", r"$y^2 \le x \le z$, och volymen blir på nytt $\dfrac{4}{15}$.", None, ["integrationsgranser", "rationellt"])],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Trippelintegral för volymen, itererad i två olika ordningar.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett ovanifrån; x-axeln åt höger, y-axeln åt vänster."},
            [O("kropp", "Enhetskuben som trådmodell.", stil="svarta linjer"),
             O("kropp", "Området U som en stapel tunna lodräta skivor vinkelräta mot x-axeln; varje skiva är en rektangel 0 ≤ y ≤ √x, x ≤ z ≤ 1.", r"$0 \le y \le \sqrt{x},\ x \le z \le 1$", exakt="exakt-ur-texten", stil="blå skivor med svarta kanter"),
             O("kurva", "Den paraboliska randen y = √x i kubens översida och nederkanten längs planet z = x.", exakt="exakt-ur-texten", stil="svart")],
            [("x", "vid x-axelns pil, till höger"), ("y", "vid y-axelns pil, till vänster")],
            ["trådmodell av kub", "blå skivor i x-led", "axlarna x och y märkta"],
            ["ytornas ekvationer (ur texten)"],
            ["En kort uppåtriktad pil inne i figuren är troligen z-axeln, men den har ingen synlig etikett."], KOLL.format(3)),
          besk=r"3D-figur inuti enhetskuben ($0 \le x, y, z \le 1$, ritad som trådmodell) med axlarna $x$ (åt höger) och $y$ (åt vänster) märkta. Området $U$ visas som en stapel tunna blå skivor vinkelräta mot $x$-axeln; varje skiva är rektangeln $0 \le y \le \sqrt{x}$, $x \le z \le 1$. Kroppens botten följer det lutande planet $z = x$, sidan följer den paraboliska ytan $y = \sqrt{x}$, och kroppen smalnar av mot hörnet där $x = z = 1$."),
    ],
}

P["M0055M_2026-01-13_u6"] = {
    "titel": "Kurvintegral längs en sträcka och runt en romb",
    "kort": "Kurvintegral: sträcka + sluten romb (Green)",
    "svar": [OM("a", r"$1$", "1", ["heltal"]),
             OM("b", r"$4$ (enligt Greens sats $2 \cdot$ rombens area $= 2 \cdot 2$)", "4", ["heltal"])],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegral av ett vektorfält längs räta sträckor.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen markerade med prickar och bokstäver."),
            [O("stracka", "Rombens fyra sidor AB, BD, DE och EA.", koord=[[1, 0], [0, 1], [-1, 0], [0, -1]], exakt="exakt-ur-texten", stil="svarta, ingen fyllning"),
             O("punkt", "Hörnen A, B, D och E på axlarna.", koord=[[1, 0], [0, 1], [-1, 0], [0, -1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("A", "under högra hörnet"), ("B", "till höger om översta hörnet"), ("D", "under vänstra hörnet"), ("E", "till höger om nedersta hörnet"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["ofylld romb (kvadrat vriden 45°) med hörnen på axlarna", "inga riktningspilar"],
            ["hörnens koordinater (ur texten)"], [], KOLL.format(4)),
          besk=r"Ett koordinatsystem med en ofylld kvadrat vriden $45^\circ$ (romb) vars hörn ligger på axlarna: $A = (1, 0)$, $B = (0, 1)$, $D = (-1, 0)$ och $E = (0, -1)$, förbundna med räta linjer. Genomloppsriktningen är inte utritad."),
    ],
}

P["M0055M_2026-01-13_u7"] = {
    "titel": "Divergens och flöde genom en konyta",
    "kort": "Divergens + flöde genom kon (slut ytan, Gauss)",
    "svar": [OM("a", r"$\nabla \cdot \mathbf{F} = z$", "z", ["polynom"]),
             OM("b", r"$4\pi\left(1 - e^{-2}\right)$", "4*pi*(1 - exp(-2))", ["uttryck-e"])],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Flödet genom den orienterade konytan."),
                                   KAP("17.1", "ocksa", ["a"], "Divergensen räknas uttryckligen.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["z"], "axlar_syns": True, "vy": "Från sidan, något ovanifrån."},
            [O("yta", "Konytan Y med spetsen nedåt i origo och öppningen, en cirkel, upptill.", r"$z = \sqrt{x^2 + y^2},\ 0 \le z \le 2$", exakt="exakt-ur-texten", stil="blå, skuggad; insidan ljusare"),
             O("vektor", "z-axeln från spetsen upp genom öppningen.", stil="svart pil", orient="uppåt")],
            [("z", "vid z-axeln, inne i konen")],
            ["uppochnedvänd blå kon med öppen ovansida", "bara z-axeln utritad"],
            ["ytans ekvation (ur texten)"], [], KOLL.format(5)),
          besk=r"3D-rendering av konytan $Y$ i blått: en uppochnedvänd kon med spetsen nedåt i origo och den cirkulära öppningen högst upp ($z = 2$). $z$-axeln är utritad som en pil från spetsen uppåt genom öppningen; andra axlar saknas."),
    ],
}

skriv(P, "M0055M 2026-01-13, 2026-12-18")
