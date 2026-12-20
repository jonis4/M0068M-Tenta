"""Fas 4: M0068M problemseminarium 3a (u1–u8). Svaren står i lösningstexten (PS3a_svar.pdf s. 1–4).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (80 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "PS3a.pdf s. {}, sidan som bild (80 dpi), 2026-12-18"
P = {}

P["M0068M_seminarie_PS3a_u1"] = {
    "titel": r"Dubbelintegralen av $x$ mellan en parabel och en linje",
    "kort": "Dubbelintegral mellan parabel och linje",
    "svar": [S(None, r"$\left[ \frac{x^3}{3} + x^2 - \frac{x^4}{4} \right]_{x=-1}^{2} = \frac{9}{4}$", r"$\dfrac94$", "9/4", ["rationellt"], "s. 1, uppgift 1, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral över ett y-enkelt område; skärningspunkterna x = −1 och x = 2.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck eller koordinater."),
            [O("kurva", "Parabeln y = x², nedre gränsen.", r"$y = x^2$", exakt="exakt-ur-texten", stil="svart"),
             O("linje", "Linjen y = x + 2, övre gränsen.", r"$y = x + 2$", exakt="exakt-ur-texten", stil="svart"),
             O("omrade", "Området U mellan kurvorna.", r"$-1 \le x \le 2,\ x^2 \le y \le x + 2$", exakt="exakt-ur-texten", stil="ljusblå fyllning"),
             O("punkt", "Skärningspunkterna, en lågt till vänster om y-axeln och en högt upp till höger.", koord=[[-1, 1], [2, 4]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("U", "i området, nära y-axeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["blått område mellan en parabel (nedtill) och en sned linje (upptill)", "två markerade skärningspunkter"],
            ["vilken kurva som är vilken och skärningspunkterna (ur texten och lösningen)"], ["Kurvorna saknar etiketter i figuren."], KOLL.format(1)),
          besk=r"Ett koordinatsystem med det blå området $U$ mellan parabeln $y = x^2$ (nedtill, med botten i origo) och linjen $y = x + 2$ (upptill). Skärningspunkterna $(-1, 1)$ (lågt, till vänster om $y$-axeln) och $(2, 4)$ (högt, till höger) är markerade med prickar men inte utskrivna; kurvorna saknar etiketter."),
    ],
}

P["M0068M_seminarie_PS3a_u2"] = {
    "titel": "Integrationsgränser i två ordningar mellan hyperbel och linje",
    "kort": "Dubbelintegral: gränser i båda ordningarna",
    "svar": [S(None, r"$\iint_U f(x, y)\, dA = \int_{-1/2}^{3} \left( \int_{\frac{4}{x+1}}^{7 - 2x} f(x, y)\, dy \right) dx = \int_{1}^{8} \left( \int_{\frac{4}{y} - 1}^{\frac{7 - y}{2}} f(x, y)\, dx \right) dy$",
               r"$\displaystyle\int_{-1/2}^{3}\int_{4/(x+1)}^{7-2x} f(x, y)\,dy\,dx = \int_1^8\int_{4/y - 1}^{(7-y)/2} f(x, y)\,dx\,dy$", None, ["integrationsgranser"], "s. 1, uppgift 2, sista formeln")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Området beskrivs i båda integrationsordningarna; skärningspunkterna är (−1/2, 8) och (3, 1).")]},
    "figurer": [
        F("u1", R("2d", {"axlar": [], "axlar_syns": False, "skalstreck": "Inga axlar, skalstreck eller koordinater."},
            [O("kurva", "Hyperbelgrenen, nedre gränsen: konvex, brant uppe till vänster och flack nere till höger.", r"$y = \frac{4}{x+1}$", exakt="exakt-ur-texten", stil="svart, heldragen inom området, streckad utanför"),
             O("linje", "Den fallande linjen, övre gränsen.", r"$y = 7 - 2x$", exakt="exakt-ur-texten", stil="svart, heldragen inom området, streckad utanför"),
             O("omrade", "Området U mellan kurvorna.", r"$\frac{4}{x+1} \le y \le 7 - 2x$", exakt="exakt-ur-texten", stil="ljusblå fyllning"),
             O("punkt", "Skärningspunkterna uppe till vänster och nere till höger.", koord=[[-0.5, 8], [3, 1]], exakt="exakt-ur-texten", stil="små svarta prickar")],
            [("U", "mitt i området")],
            ["blått område mellan en konvex kurva (nedtill) och en rät linje (upptill)", "kurvorna fortsätter streckade förbi skärningspunkterna", "inga axlar"],
            ["vilken kurva som är vilken, och skärningspunkterna (ur texten och lösningen)"],
            ["Figuren saknar axlar, så skalan kan inte läsas av. Den ser ut att vara samma figur som i M0055M 2025-03-13 u4."], KOLL.format(2)),
          besk=r"Ett blått område $U$ mellan hyperbelgrenen $y = \frac{4}{x+1}$ (nedtill, konvex: brant uppe till vänster, flack nere till höger) och den fallande linjen $y = 7 - 2x$ (upptill). Kurvorna skär varandra uppe till vänster, i $(-\tfrac12, 8)$, och nere till höger, i $(3, 1)$, och fortsätter streckade utanför området. Figuren har inga axlar; den enda etiketten är $U$."),
    ],
}

P["M0068M_seminarie_PS3a_u3"] = {
    "titel": "Dubbelintegral över en triangel given i en figur",
    "kort": "Dubbelintegral över triangel (x-enkel beskrivning)",
    "svar": [S(None, r"$5 + 3 \cdot \frac{2}{3} = 7$", r"$7$", "7", ["heltal"], "s. 2, uppgift 3, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral över triangeln, beskriven som x-enkel; konstanttermen ger 5 gånger arean.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; hörnen (−1, 0) och (1, 2) utskrivna."),
            [O("omrade", "Triangeln T, fylld.", koord=[[-1, 0], [0, 0], [1, 2]], exakt="exakt-i-figuren", stil="ljusblå fyllning, svarta kanter"),
             O("punkt", "Hörnen.", koord=[[-1, 0], [0, 0], [1, 2]], exakt="exakt-i-figuren", stil="svarta prickar")],
            [("(1, 2)", "ovanför övre hörnet"), ("(−1, 0)", "under vänstra hörnet"), ("T", "till vänster om triangeln, med pil in i den"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["blå triangel med en sida längs x-axeln från (−1, 0) till origo och spetsen i (1, 2)"],
            ["att sidorna ligger på y = 0, y = 2x och y = x + 1 (ur tipset och lösningen)"], ["Origo är inte utskrivet men hörnet ligger där."], KOLL.format(2)),
          besk=r"Ett koordinatsystem med den blå triangeln $T$ med hörnen $(-1, 0)$, origo och $(1, 2)$; hörnen $(-1, 0)$ och $(1, 2)$ är utskrivna. Sidorna ligger på $y = 0$ (från $(-1, 0)$ till origo), $y = 2x$ (från origo till $(1, 2)$) och $y = x + 1$ (från $(-1, 0)$ till $(1, 2)$). Etiketten $T$ står till vänster med en pil in i triangeln."),
    ],
}

P["M0068M_seminarie_PS3a_u4"] = {
    "titel": r"Dubbelintegral av $x\cos(y^2)$ med bytt integrationsordning",
    "kort": "Dubbelintegral: byt integrationsordning",
    "svar": [S(None, r"$\frac{\sin 81}{4}$", r"$\dfrac{\sin 81}{4}$", "sin(81)/4", ["uttryck-trig"], "s. 2, uppgift 4, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Integrationsordningen byts så att den inre integralen går att beräkna.")]},
}

P["M0068M_seminarie_PS3a_u5"] = {
    "titel": "Dubbelintegral över en kvartscirkel i polära koordinater",
    "kort": "Dubbelintegral i polära koordinater",
    "svar": [S(None, r"$\left[ -\frac{\cos 2\theta}{2} \right]_{\theta=0}^{\pi/2} \left[ \frac{r^4}{4} \right]_{r=0}^{3} = \frac{81}{4}$", r"$\dfrac{81}{4}$", "81/4", ["rationellt"], "s. 3, uppgift 5, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.4", "huvud", [], "Dubbelintegral i polära koordinater över en kvartscirkelskiva.")]},
}

P["M0068M_seminarie_PS3a_u6"] = {
    "titel": "Dubbelintegral över en halv cirkelring i polära koordinater",
    "kort": "Dubbelintegral i polära koordinater (halv cirkelring)",
    "svar": [S(None, r"$(\ln 2) \cdot 2 = \ln 4$", r"$\ln 4 = 2\ln 2$", "log(4)", ["uttryck-ln"], "s. 3, uppgift 6, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.4", "huvud", [], "Dubbelintegral i polära koordinater; integralen faktoriseras i r och θ.")]},
}

P["M0068M_seminarie_PS3a_u7"] = {
    "titel": "Dubbelintegral över en romb med symmetri",
    "kort": "Dubbelintegral med symmetrier (udda term, spegling i y = x)",
    "svar": [S(None, r"$48\left[ \frac{x^3}{3} - \frac{x^4}{4} \right]_{x=0}^{1} = 4$", r"$4$", "4", ["heltal"], "s. 4, uppgift 7, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Symmetrier: xy-termen ger noll, x² och y² ger samma integral, och romben delas i fyra trianglar.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Hörnens koordinater utskrivna."),
            [O("omrade", "Romben Q (en kvadrat vriden 45°), fylld.", r"$|x| + |y| \le 1$", koord=[[1, 0], [0, 1], [-1, 0], [0, -1]], exakt="exakt-i-figuren", stil="ljusblå fyllning, svarta kanter")],
            [("(0, 1)", "till höger om övre hörnet"), ("(1, 0)", "under högra hörnet"), ("(−1, 0)", "under vänstra hörnet"), ("(0, −1)", "till höger om nedre hörnet"), ("Q", "i första kvadranten"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["blå romb centrerad i origo med hörnen på axlarna"], [], [], KOLL.format(3)),
          besk=r"Ett koordinatsystem med den blå romben $Q:\ |x| + |y| \le 1$ (en kvadrat vriden $45^\circ$), centrerad i origo, med hörnen $(1, 0)$, $(0, 1)$, $(-1, 0)$ och $(0, -1)$ utskrivna på axlarna."),
    ],
}

P["M0068M_seminarie_PS3a_u8"] = {
    "titel": "Dubbelintegral över en sned triangel med linjärt variabelbyte",
    "kort": "Dubbelintegral med variabelbyte (jacobian)",
    "svar": [S(None, r"$28\left[ \frac{u^2}{2} - \frac{u^3}{3} \right]_{u=0}^{1} = \frac{14}{3}$",
               r"$\dfrac{49}{6}$ (integranden blir $2(2u - v) + (3u + 2v) = 7u$, så integralen är $49\iint_{T'} u\,du\,dv = \tfrac{49}{6}$)", "49/6", ["rationellt"],
               "s. 4, uppgift 8, sista ledet", status="avviker", av=["AV-19"])],
    "klassificering": {"kapitel": [KAP("15.4", "huvud", [], "Variabelbyte i dubbelintegral med jacobian (linjär avbildning till standardtriangeln).")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Hörnen (−1, 2) och (2, 3) utskrivna."),
            [O("omrade", "Triangeln T, fylld.", koord=[[0, 0], [2, 3], [-1, 2]], exakt="exakt-i-figuren", stil="ljusblå fyllning, svarta kanter"),
             O("punkt", "Hörnen.", koord=[[0, 0], [2, 3], [-1, 2]], exakt="exakt-i-figuren", stil="svarta prickar")],
            [("(2, 3)", "till höger om övre högra hörnet"), ("(−1, 2)", "till vänster om vänstra hörnet"), ("T", "i triangeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["blå triangel med spetsen i origo och de två andra hörnen ovanför"], [], ["Origo är inte utskrivet men hörnet ligger där."], KOLL.format(4)),
          besk=r"Ett koordinatsystem med den blå triangeln $T$ med hörnen origo, $(2, 3)$ och $(-1, 2)$; de två sistnämnda är utskrivna. Triangeln har spetsen nedåt i origo, och $y$-axeln går genom den."),
    ],
}

skriv(P, "problemseminarium 3a, 2026-12-18")
