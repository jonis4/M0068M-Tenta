"""Fas 4: M0055M 2025-03-13 (u1–u7). Källan har bara svar (tenta250313_svar.pdf s. 6–7).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (100 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta250313_svar.pdf s. {}, övre halvan av sidan som bild (100 dpi), 2026-12-18"
P = {}

P["M0055M_2025-03-13_u1"] = {
    "titel": "Gradient och riktningsderivata i tre variabler",
    "kort": "Gradient + riktningsderivata",
    "svar": [S("a", r"$\nabla f(1, 1, 1) = \begin{pmatrix} 7 \\ -6 \\ 4 \end{pmatrix}$", r"$\nabla f(1, 1, 1) = (7, -6, 4)$", "[7, -6, 4]", ["vektor"], "s. 6, svar 1 (a)"),
             S("b", r"$\frac{\partial f}{\partial \hat{\mathbf{v}}}(P) = \nabla f(P) \cdot \frac{\mathbf{v}}{\lVert \mathbf{v} \rVert} = \begin{pmatrix} 7 \\ -6 \\ 4 \end{pmatrix} \cdot \frac{1}{3}\begin{pmatrix} 2 \\ -2 \\ 1 \end{pmatrix} = 10$", r"$10$ (riktningen normeras: $\lVert\mathbf{v}\rVert = 3$)", "10", ["heltal"], "s. 6, svar 1 (b)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradient och riktningsderivata med normerad riktningsvektor.")]},
}

P["M0055M_2025-03-13_u2"] = {
    "titel": "Taylorpolynom av ordning två för en funktion med logaritm",
    "kort": "Taylorpolynom av ordning två",
    "svar": [S(None, r"$-\frac{5}{4} + \frac{1}{2}\left( h^2 - 2hk - k^2 \right),$" + "\n\n" + r"där $h = x + 1/2$ och $k = y - 3/2$.",
               r"$p(x, y) = -\tfrac54 + \tfrac12\left(h^2 - 2hk - k^2\right)$ med $h = x + \tfrac12$, $k = y - \tfrac32$",
               "-Rational(5, 4) + ((x + Rational(1, 2))**2 - 2*(x + Rational(1, 2))*(y - Rational(3, 2)) - (y - Rational(3, 2))**2)/2", ["polynom"], "s. 6, svar 2")],
    "klassificering": {"kapitel": [KAP("13.9", "huvud", [], "Taylorpolynom av ordning två kring en punkt.")]},
}

P["M0055M_2025-03-13_u3"] = {
    "titel": r"Största och minsta värde av $x^2$ på en sned ellips",
    "kort": "Lagrange: extremvärden på en ellips",
    "svar": [S(None, r"$f_{\max} = f(2\sqrt{2}, -3/\sqrt{2}) = f(-2\sqrt{2}, 3/\sqrt{2}) = 8$" + "\n\n" + r"$f_{\min} = f(0, \pm 5/\sqrt{2}) = 0$",
               r"Största värdet $8$ antas i $\left(2\sqrt2, -\tfrac{3}{\sqrt2}\right)$ och $\left(-2\sqrt2, \tfrac{3}{\sqrt2}\right)$; minsta värdet $0$ antas i $\left(0, \pm\tfrac{5}{\sqrt2}\right)$.",
               "[8, 0]", ["heltal", "punkter"], "s. 6, svar 3")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor med Lagranges metod.")]},
}

P["M0055M_2025-03-13_u4"] = {
    "titel": "Integrationsgränser i två ordningar mellan hyperbel och linje",
    "kort": "Dubbelintegral: gränser i båda ordningarna",
    "svar": [S("a", r"$I = \int_{-1/2}^{3}\int_{\frac{4}{x+1}}^{7-2x} f(x, y)\, dy\, dx$", r"$I = \displaystyle\int_{-1/2}^{3}\int_{4/(x+1)}^{7-2x} f(x, y)\,dy\,dx$", None, ["integrationsgranser"], "s. 6, svar 4 (a)"),
             S("b", r"$I = \int_1^8\int_{\frac{4}{y} - 1}^{\frac{7-y}{2}} f(x, y)\, dx\, dy$", r"$I = \displaystyle\int_1^8\int_{4/y - 1}^{(7-y)/2} f(x, y)\,dx\,dy$", None, ["integrationsgranser"], "s. 6, svar 4 (b)")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Området beskrivs i båda integrationsordningarna; skärningspunkterna är (−1/2, 8) och (3, 1).")]},
    "figurer": [
        F("u1", R("2d", {"axlar": [], "axlar_syns": False, "skalstreck": "Inga axlar, skalstreck eller koordinater."},
            [O("kurva", "Hyperbelgrenen, nedre gränsen: konvex, brant uppe till vänster och flack nere till höger.", r"$y = \frac{4}{x+1}$", exakt="exakt-ur-texten", stil="svart, heldragen inom området, streckad utanför"),
             O("linje", "Den fallande linjen, övre gränsen.", r"$y = 7 - 2x$", exakt="exakt-ur-texten", stil="svart, heldragen inom området, streckad utanför"),
             O("omrade", "Området U mellan kurvorna.", r"$\frac{4}{x+1} \le y \le 7 - 2x$", exakt="exakt-ur-texten", stil="ljusblå fyllning"),
             O("punkt", "Skärningspunkterna uppe till vänster och nere till höger.", koord=[[-0.5, 8], [3, 1]], exakt="exakt-ur-texten", stil="små svarta prickar")],
            [("U", "mitt i området")],
            ["blått område mellan en konvex kurva (nedtill) och en rät linje (upptill)", "kurvorna fortsätter streckade förbi skärningspunkterna", "inga axlar"],
            ["vilken kurva som är vilken, och skärningspunkterna (ur texten och verifieringsskriptet)"],
            ["Figuren saknar axlar, så skalan kan inte läsas av."], KOLL.format(2)),
          besk=r"Ett blått område $U$ mellan hyperbelgrenen $y = \frac{4}{x+1}$ (nedtill, konvex: brant uppe till vänster, flack nere till höger) och den fallande linjen $y = 7 - 2x$ (upptill). Kurvorna skär varandra uppe till vänster, i $(-\tfrac12, 8)$, och nere till höger, i $(3, 1)$, och fortsätter streckade utanför området. Figuren har inga axlar; den enda etiketten är $U$."),
    ],
}

P["M0055M_2025-03-13_u5"] = {
    "titel": "Area av tvärsnitt och volym genom skivning",
    "kort": "Tvärsnittsarea (styckvis) + volym genom skivning",
    "svar": [S("a", r"$|D(z)| = \begin{cases} (z - 1)^2 & (1 \le z < 2) \\ (z - 1)^2 - \frac{(z - 2)^2}{2} & (2 \le z \le 3). \end{cases}$",
               r"$|D(z)| = (z - 1)^2$ för $1 \le z \le 2$ och $|D(z)| = (z - 1)^2 - \tfrac12 (z - 2)^2$ för $2 \le z \le 3$ (en kvadrat, respektive en kvadrat minus en triangel)",
               "Piecewise(((z - 1)**2, z < 2), ((z - 1)**2 - (z - 2)**2/2, True))", ["styckvis"], "s. 6, svar 5 (a)"),
             S("b", r"$\frac{15}{6}$", r"$\dfrac{5}{2}$", "5/2", ["rationellt"], "s. 6, svar 5 (b), sista ledet")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Volymen genom skivning i z-led: integralen av tvärsnittsarean.")]},
    "figurer": [
        F("u1", R("2d", {"axlar": ["x", "y"], "axlar_syns": False, "skalstreck": "Inga axlar; linjerna x = 1, x = 3, y = 1, y = 3 är utskrivna."},
            [O("linje", "Lodräta linjerna x = 1 och x = 3.", r"$x = 1,\ x = 3$", exakt="exakt-i-figuren", stil="svarta, heldragna"),
             O("linje", "Vågräta linjerna y = 1 och y = 3.", r"$y = 1,\ y = 3$", exakt="exakt-i-figuren", stil="svarta, heldragna"),
             O("linje", "Lodrät streckad linje mellan x = 1 och x = 3.", r"$x = z$", exakt="exakt-ur-texten", stil="streckad"),
             O("linje", "Vågrät streckad linje mellan y = 1 och y = 3.", r"$y = z$", exakt="exakt-ur-texten", stil="streckad"),
             O("linje", "Diagonal streckad linje som skär av tvärsnittets nedre vänstra hörn; den bildar en streckad triangel med de andra två streckade linjerna.", r"$x + y = z$", exakt="exakt-ur-texten", stil="streckad"),
             O("omrade", "Tvärsnittet D(z): kvadraten 1 ≤ x, y ≤ z utan det avskurna hörnet.", r"$1 \le x \le z,\ 1 \le y \le z,\ x + y \ge z$", exakt="exakt-ur-texten", stil="ljusblå fyllning, kraftig kant")],
            [("y = 3", "till höger om linjen"), ("y = 1", "till höger om linjen"), ("x = 1", "under linjen"), ("x = 3", "under linjen"), ("D(z)", "mitt i tvärsnittet")],
            ["fyra heldragna linjer som bildar ett rutnät", "tre omärkta streckade linjer (lodrät, vågrät, diagonal)", "blått tvärsnitt med avskuret nedre vänstra hörn"],
            ["de streckade linjernas ekvationer (ur texten)"], ["Figuren visar ett z mellan 2 och 3 (hörnet är avskuret)."], KOLL.format(3)),
          besk=r"Tvärsnittet $D(z)$ i $xy$-planet. Heldragna linjer: $x = 1$, $x = 3$, $y = 1$ och $y = 3$. Tre omärkta streckade linjer: en lodrät ($x = z$), en vågrät ($y = z$) och en diagonal ($x + y = z$), som tillsammans bildar en streckad triangel. Det blå tvärsnittet är kvadraten $1 \le x \le z$, $1 \le y \le z$ där det nedre vänstra hörnet är avskuret av den diagonala linjen; figuren visar alltså ett $z$ mellan $2$ och $3$."),
    ],
}

P["M0055M_2025-03-13_u6"] = {
    "titel": "Kurvintegral runt en triangel med Greens sats",
    "kort": "Greens sats runt triangel",
    "svar": [S(None, r"$\int_C F_1\, dx + F_2\, dy = \iint_T \frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y}\, dA = \iint_T (x + 3)\, dA = \frac{9}{2}$", r"$\dfrac{9}{2}$", "9/2", ["rationellt"], "s. 6, svar 6")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats gör kurvintegralen till ∬(x + 3) dA över triangeln.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen markerade med prickar och bokstäver."),
            [O("stracka", "Triangelns tre sidor AB, BP och PA.", koord=[[-1, 0], [0, -1], [1, 1]], exakt="exakt-ur-texten", stil="svarta sträckor, ingen fyllning"),
             O("punkt", "Hörnen.", koord=[[-1, 0], [0, -1], [1, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("A", "ovanför vänstra hörnet, på x-axeln"), ("B", "till höger om nedersta hörnet, på y-axeln"), ("P", "till höger om övre hörnet"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["ofylld triangel genom A på negativa x-axeln och B på negativa y-axeln", "inga pilar för orienteringen"],
            ["hörnens koordinater (ur texten)"], [], KOLL.format(4)),
          besk=r"Ett koordinatsystem med triangeln som har hörnen $A = (-1, 0)$ på negativa $x$-axeln, $B = (0, -1)$ på negativa $y$-axeln och $P = (1, 1)$ i första kvadranten. Triangeln är ofylld och orienteringen är inte utritad."),
    ],
}

P["M0055M_2025-03-13_u7"] = {
    "titel": "Divergens, ytelement och flöde genom ett paraboloidstycke",
    "kort": "Divergens + N̂ dS för graf + flöde (slut ytan, Gauss)",
    "svar": [S("a", r"$0 + 0 + 2 = 2$", r"$\nabla \cdot \mathbf{F} = 2$", "2", ["heltal"], "s. 7, svar 7 (a)"),
             S("b", r"$\begin{pmatrix} x \\ y \\ 1 \end{pmatrix} dx\, dy$", r"$\hat{\mathbf{N}}\,dS = (x, y, 1)\,dx\,dy$", "[x, y, 1]", ["vektor"], "s. 7, svar 7 (b), sista ledet"),
             S("c", r"$\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \frac{3\pi}{4}$", r"$\dfrac{3\pi}{4}$", "3*pi/4", ["pi-multipel"], "s. 7, svar 7 (c)")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", ["b", "c"], "Orienterat ytelement för en graf och flödet genom ytan."),
                                   KAP("17.4", "ocksa", ["c"], "Flödet räknas genom att sluta ytan och använda Gauss sats."),
                                   KAP("17.1", "ocksa", ["a"], "Divergensen räknas uttryckligen.")]},
}

skriv(P, "M0055M 2025-03-13, 2026-12-18")
