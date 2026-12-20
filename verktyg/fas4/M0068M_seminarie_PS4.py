"""Fas 4: problemseminarium 4 (u1–u4, samt figuren i u5; u5:s svar gjordes i fas 2).
Svaren står i lösningssammanfattningen (PS4_sammanfattning). De är jämförda med verifieringsskripten (körda 2026-12-18),
och figuren med pdf-sidan PS4 s. 2 (90 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "PS4.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0068M_seminarie_PS4_u1"] = {
    "titel": "Konservativa fält i två och tre variabler: villkor och potential",
    "kort": "Konservativt eller inte? Bestäm potential (fem fält)",
    "svar": [S("a", r"$\mathbf{F}$ är konservativt och en potential är $\phi(x, y) = x^2 y - \dfrac{y^3}{3} + K$.",
               r"Ja. $\phi(x, y) = x^2 y - \tfrac{y^3}{3} + K$", "x**2*y - y**3/3", ["ja-nej", "polynom"], "ark 3, Svar under (a)"),
             S("b", r"$\mathbf{F}$ är inte konservativt.", r"Nej ($\partial F_1/\partial y = x \ne 2x = \partial F_2/\partial x$).", "False", ["ja-nej"], "ark 3, Svar under (b)"),
             S("c", r"$\mathbf{F}$ är konservativt och en potential är $\phi(x, y) = xe^{xy} + K$.",
               r"Ja. $\phi(x, y) = xe^{xy} + K$", "x*exp(x*y)", ["ja-nej", "uttryck-e"], "ark 4, Svar under (c)"),
             S("d", r"$\mathbf{F}$ är konservativt och en potential är $\phi(x, y, z) = y\ln(x^2 + e^z) + K$.",
               r"Ja. $\phi(x, y, z) = y\ln(x^2 + e^z) + K$", "y*log(x**2 + exp(z))", ["ja-nej", "uttryck-ln"], "ark 4, Svar under (d)"),
             S("e", r"$\mathbf{F}$ är inte konservativt.", r"Nej ($\partial F_1/\partial y = 0 \ne -3y = \partial F_2/\partial x$).", "False", ["ja-nej"], "ark 4, Svar under (e)")],
    "klassificering": {"kapitel": [KAP("16.2", "huvud", [], "Nödvändiga villkor för konservativa fält och bestämning av potential genom integration.")]},
}

P["M0068M_seminarie_PS4_u2"] = {
    "titel": "Välj konstanter så att fältet blir konservativt, och bestäm en potential",
    "kort": "Bestäm konstanter för konservativt fält + potential",
    "svar": [S(None, r"$A = 2$, $B = -3$, $\phi(x, y, z) = x^2 y - xz^3 + K$.",
               r"$A = 2$, $B = -3$ och $\phi(x, y, z) = x^2 y - xz^3 + K$", "[2, -3, x**2*y - x*z**3]", ["heltal", "polynom"], "ark 5, Svar")],
    "klassificering": {"kapitel": [KAP("16.2", "huvud", [], "Villkoren för konservativt fält bestämmer konstanterna; potentialen fås genom integration.")]},
}

P["M0068M_seminarie_PS4_u3"] = {
    "titel": "Kurvintegral längs en sträcka (direkt parametrisering)",
    "kort": "Kurvintegral längs rät linje, direkt",
    "svar": [S(None, r"$\displaystyle\int_C y^2\, dx + (xy + y)\, dy = 12$", r"$12$", "12", ["heltal"], "ark 6, Svar")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegral av ett icke-konservativt fält, räknad genom att parametrisera sträckan.")]},
}

P["M0068M_seminarie_PS4_u4"] = {
    "titel": "Kurvintegral av ett konservativt fält längs en krånglig kurva",
    "kort": "Kurvintegral med potential (start- och slutpunkt)",
    "svar": [S(None, r"$\displaystyle\int_C \mathbf{F} \cdot d\mathbf{r} = e^2 + 1$", r"$e^2 + 1$", "E**2 + 1", ["uttryck-e"], "ark 6, Svar")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegral av ett vektorfält längs en parametriserad kurva."),
                                   KAP("16.2", "ocksa", [], "Fältet är konservativt (potentialen från problem 1 c), så integralen är potentialens ändring mellan ändpunkterna (−1, 0) och (1, 2).")]},
}

# u5: bara figuren (svar, kapitel, titel och kort gjordes i fas 2). Samma figur som i M0055M 2025-05-28 u6.
P["M0068M_seminarie_PS4_u5"] = {
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck eller koordinater."),
            [O("kurva", "Kurvan C: från den vänstra ändpunkten sjunker bågen, planar ut och stiger svagt mot den högra.", exakt="exakt-ur-texten", stil="svart"),
             O("punkt", "Ändpunkterna: (1, 2) uppe till vänster (t = 1) och (3, 1) nere till höger (t = 0).", koord=[[1, 2], [3, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["kurvbåge i första kvadranten mellan två prickar", "inga riktningspilar"],
            ["ändpunkterna och genomloppsriktningen (ur parametriseringen)"],
            ["Figuren ser ut att vara samma som i M0055M 2025-05-28 u6."], KOLL.format(2, 90)),
          besk=r"Ett koordinatsystem med axlarna $x$ och $y$ och kurvan $C$ i första kvadranten mellan två markerade ändpunkter: $(1, 2)$ uppe till vänster och $(3, 1)$ nere till höger. Från den vänstra ändpunkten sjunker bågen, planar ut och stiger svagt mot den högra. Figuren har inga koordinater eller riktningspilar; enligt parametriseringen går kurvan från $(3, 1)$ ($t = 0$) till $(1, 2)$ ($t = 1$)."),
    ],
}

P["M0068M_seminarie_PS4_u6"] = {
    "titel": "Kurvintegral runt en triangel med Greens sats",
    "kort": "Greens sats: 2 · arean av triangeln",
    "svar": [S(None, r"$\displaystyle\oint_C (x - y)\, dx + (x + y)\, dy = 7$", r"$7$", "7", ["heltal"], "ark 7, Svar")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats ger ∬2 dA, alltså dubbla arean av triangeln.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen (1, 3) och (−2, 1) är utskrivna."),
            [O("stracka", "Triangelns tre sidor, kurvan C.", koord=[[0, 0], [1, 3], [-2, 1]], exakt="exakt-i-figuren", stil="ljusblå"),
             O("punkt", "Hörnen (0, 0), (1, 3) och (−2, 1).", koord=[[0, 0], [1, 3], [-2, 1]], exakt="exakt-i-figuren", stil="svarta prickar"),
             O("pil", "En pil från etiketten C till sidan mellan (0, 0) och (1, 3).", stil="ljusblå")],
            [("(1,3)", "till höger om övre hörnet"), ("(−2,1)", "till vänster om vänstra hörnet"), ("C", "till höger, med pil mot sidan från origo till (1, 3)"), ("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["ofylld triangel med ett hörn i origo", "etiketten C med pil"],
            [], ["Orienteringen är inte utritad; \"moturs\" står i texten. Origo saknar etikett."], KOLL.format(3, 110)),
          besk=r"Ett koordinatsystem med en ofylld triangel med hörnen $(0, 0)$, $(1, 3)$ och $(-2, 1)$; de två senare är utskrivna. Triangelns rand är kurvan $C$, och etiketten $C$ har en pil mot sidan mellan origo och $(1, 3)$. Orienteringen är inte utritad (texten säger moturs)."),
    ],
}

# Fas 6 (2026-12-19), steg 5: poängangivelse i pdf:en som inte finns i konverteringen.
P["M0068M_seminarie_PS4_u5"]["anmarkningar"] = [{"typ": "ovrigt", "avvikelse": None, "synlig": False, "text_md": r"Fas 6 (2026-12-19): pdf:en (PS4 s. 2) har ”(5 p)” efter (b), kvar från tentan M0055M 2025-05-28 u6. Konverteringen har inte med det, och seminarieuppgifterna har ingen poäng, så `poang` är `null`."}]

skriv(P, "problemseminarium 4, 2026-12-18")
