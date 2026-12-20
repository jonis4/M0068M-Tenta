"""Fas 4: M0068M problemseminarium 3b (u1–u6). Svaren står i lösningstexten (PS3b_svar.pdf s. 1–7).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (80 dpi, skålen i 200 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "{} s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0068M_seminarie_PS3b_u1"] = {
    "titel": r"Volymen av området $0 \le x \le y \le z \le 1$",
    "kort": "Volym som trippelintegral (tetraeder)",
    "svar": [S(None, r"$\left[ \frac{x}{2} - \frac{x^2}{2} + \frac{x^3}{6} \right]_{x=0}^{1} = \frac{1}{6}$", r"$|U| = \dfrac16$ v.e.", "1/6", ["rationellt"], "s. 1, uppgift 1, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Itererad trippelintegral med gränser ur olikhetskedjan.")]},
    "figurer": [
        F("l1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan; z uppåt, y åt höger, x snett mot betraktaren."},
            [O("kropp", "Tetraedern U.", r"$0 \le x \le y \le z \le 1$", koord=[[0, 0, 0], [0, 0, 1], [0, 1, 1], [1, 1, 1]], exakt="exakt-ur-texten", stil="blå, med en inre kant synlig"),
             O("punkt", "Tre av hörnen markerade.", stil="svarta prickar")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axeln")],
            ["blå tetraeder med en kant längs z-axeln från origo till (0, 0, 1)", "inga koordinater utskrivna"],
            ["hörnens koordinater (ur olikheterna)"], [], KOLL.format("PS3b_svar.pdf", 1, 80)),
          besk=r"3D-figur med axlarna $x$, $y$ och $z$ och den blå tetraedern $U$ med hörnen $(0, 0, 0)$, $(0, 0, 1)$, $(0, 1, 1)$ och $(1, 1, 1)$. En kant ligger längs $z$-axeln från origo till $(0, 0, 1)$. Koordinaterna är inte utskrivna i figuren."),
    ],
}

P["M0068M_seminarie_PS3b_u2"] = {
    "titel": "Trippelintegral över en tetraeder med symmetri",
    "kort": "Trippelintegral med symmetri (udda term + spegling)",
    "svar": [S(None, r"$2\left[ \frac{x^2}{2} - \frac{2x^3}{3} + \frac{x^4}{4} \right]_{x=0}^{1} = \frac{1}{6}$", r"$\dfrac16$", "1/6", ["rationellt"], "s. 2, uppgift 2, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Itererad trippelintegral; symmetri ger att y-termen blir noll och att x- och z-termerna är lika.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan; z uppåt, y åt höger, x snett nedåt mot betraktaren."},
            [O("kropp", "Tetraedern T med basen i xy-planet och toppen på z-axeln.", koord=[[1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1]], exakt="exakt-ur-texten", stil="blå, kanter svarta"),
             O("punkt", "Hörnen.", stil="svarta prickar")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axeln")],
            ["blå tetraeder med hörn på x-, y- och z-axlarna", "inga koordinater eller hörnnamn utskrivna"],
            ["hörnens koordinater (ur texten)"], ["Hörnnamnen A, B, C och D från texten står inte i figuren."], KOLL.format("PS3b.pdf", 2, 80)),
          besk=r"3D-figur med axlarna $x$, $y$ och $z$ och den blå tetraedern $T$: basen ligger i $xy$-planet med hörnen $(1, 0, 0)$ på $x$-axeln och $(0, \pm 1, 0)$ på $y$-axeln, och toppen $(0, 0, 1)$ ligger på $z$-axeln. Tetraedern är symmetrisk kring planet $y = 0$. Hörnen är markerade med prickar men inte namngivna."),
    ],
}

P["M0068M_seminarie_PS3b_u3"] = {
    "titel": "Trippelintegral över en kon (symmetri + skivning)",
    "kort": "Trippelintegral över kon: symmetri + skivning i z-led",
    "svar": [S(None, r"$\pi\left[ \frac{z^2}{2} - \frac{2z^3}{3} + \frac{z^4}{4} \right]_{z=0}^{1} = \frac{\pi}{12}$", r"$\dfrac{\pi}{12}$", "pi/12", ["pi-multipel"], "s. 3, uppgift 3, sista ledet")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Trippelintegral: xy-termen ger noll av symmetri, z-termen räknas med skivor i z-led (cirkelskivor med radie 1 − z).")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan, något ovanifrån; z uppåt."},
            [O("kropp", "Rak cirkulär kon med basen i xy-planet och spetsen på z-axeln.", r"$0 \le z \le 1 - \sqrt{x^2 + y^2}$", exakt="exakt-ur-texten", stil="blå")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axelns pil")],
            ["blå kon på xy-planet", "axlarna syns genom basen"], ["att basen har radie 1 och spetsen är (0, 0, 1) (ur texten)"], [], KOLL.format("PS3b.pdf", 2, 80)),
          besk=r"3D-figur med axlarna $x$, $y$ och $z$ och den blå raka cirkulära konen $K$: basen är enhetscirkelskivan i $xy$-planet, centrerad i origo, och spetsen ligger i $(0, 0, 1)$ på $z$-axeln."),
        F("l1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan, något ovanifrån; z uppåt."},
            [O("kropp", "Samma kon som i uppgiftens figur.", r"$0 \le z \le 1 - \sqrt{x^2 + y^2}$", exakt="exakt-ur-texten", stil="blå")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axelns pil")],
            ["blå kon på xy-planet"], [], ["Figuren ser ut att vara samma som i uppgiften (PS3b.pdf s. 2)."], KOLL.format("PS3b_svar.pdf", 3, 80)),
          besk=r"Samma figur som i uppgiften: den blå konen med basen (enhetscirkelskivan) i $xy$-planet och spetsen i $(0, 0, 1)$, med axlarna $x$, $y$ och $z$."),
    ],
}

P["M0068M_seminarie_PS3b_u4"] = {
    "titel": "Trippelintegral över ett halvklot i cylindriska eller sfäriska koordinater",
    "kort": "Trippelintegral över halvklot (cylindriska/sfäriska koordinater)",
    "svar": [S(None, r"$\pi\left[ \frac{r^3}{3} - \frac{r^5}{5} \right]_{r=0}^{1} = \frac{2\pi}{15}$" + "\n\n" + r"$2\pi \cdot \frac{1}{3} \cdot \frac{1}{5} = \frac{2\pi}{15}$",
               r"$\dfrac{2\pi}{15}$", "2*pi/15", ["pi-multipel"], "s. 4–5, uppgift 4, båda lösningarnas sista led")],
    "klassificering": {"kapitel": [KAP("15.6", "huvud", [], "Trippelintegral i cylindriska och i sfäriska koordinater.")]},
}

P["M0068M_seminarie_PS3b_u5"] = {
    "titel": "Volymen mellan två paraboloider",
    "kort": "Skärningskurvans projektion (ellips) + volym med variabelbyte",
    "svar": [S("a", r"$\frac{x^2}{4} + \frac{y^2}{2} = 1,$" + "\n\n" + r"vilket är en ellips med halvaxlar $2$ och $\sqrt{2}$.",
               r"Projektionen är $\dfrac{x^2}{4} + \dfrac{y^2}{2} = 1$, en ellips med halvaxlarna $2$ och $\sqrt{2}$.", None, ["visa"], "s. 5, (a)"),
             S("b", r"$V = 8|D| - 2I = 8 \cdot 2\pi\sqrt{2} - 2 \cdot 4\pi\sqrt{2} = 8\pi\sqrt{2}$", r"$V = 8\sqrt{2}\,\pi$", "8*sqrt(2)*pi", ["pi-multipel", "rotuttryck"], "s. 6, (b), sista formeln")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", ["b"], "Volymen som trippelintegral mellan två ytor över ellipsskivan."),
                                   KAP("15.4", "ocksa", ["b"], "Variabelbyte x = 2u, y = √2 v (jacobian) och sedan polära koordinater."),
                                   KAP("12.3", "ocksa", ["a"], "Skärningskurvans projektion i xy-planet identifieras som en ellips.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån; z-axeln lodrät."},
            [O("kropp", "Kroppen mellan paraboloiderna: avlång, spetsig nedtill och rundad upptill.", r"$x^2 + 3y^2 \le z \le 8 - x^2 - y^2$", exakt="exakt-ur-texten", stil="blå, skuggad 3D-rendering"),
             O("kurva", "Skärningskurvan C, en sluten kurva som böljar runt kroppen (lutande, sadelliknande).", exakt="exakt-ur-texten", stil="röd, streckad")],
            [], ["blå avlång kropp", "röd streckad sluten kurva runt kroppen", "inga axlar eller etiketter"],
            ["ytornas ekvationer (ur texten)"], ["Figuren ser ut att vara samma som i M0055M 2025-01-14 u5."], KOLL.format("PS3b.pdf", 3, 80)),
          besk=r"3D-rendering (blå, utan axlar och etiketter) av kroppen mellan paraboloiderna $z = x^2 + 3y^2$ (nedtill, uppåtöppen) och $z = 8 - x^2 - y^2$ (upptill, nedåtöppen). Kroppen är avlång och lodrät, och skärningskurvan $C$ är ritad som en röd streckad sluten kurva som böljar runt kroppen."),
    ],
}

P["M0068M_seminarie_PS3b_u6"] = {
    "titel": "Masscentrum för en skål med elliptiska tvärsnitt",
    "kort": "Masscentrum (z-koordinat) med variabelbyte",
    "svar": [S(None, r"$z^* = \frac{1}{|S|}\iiint_S z\, dV = \frac{1}{13\pi} \cdot \frac{27\pi}{4} = \frac{27}{52}$",
               r"$z^* = \dfrac{27}{52}$ l.e. ($|S| = 13\pi$ v.e. och $\iiint_S z\,dV = \tfrac{27\pi}{4}$)", "27/52", ["rationellt"], "s. 7, uppgift 6, sista formeln")],
    "klassificering": {"kapitel": [KAP("15.7", "huvud", [], "Masscentrum: z* är medelvärdet av z över skålen."),
                                   KAP("15.6", "ocksa", [], "Variabelbyte x = 4u, y = 3v, z = 2w med jacobianen 24.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "vy": "Snett från sidan, något ovanifrån; z uppåt."},
            [O("kropp", "Skålen S: elliptisk botten i xy-planet och större elliptisk öppning upptill; sidoytan är svängd (smal nedtill, vidgar sig uppåt).", r"$\frac{x^2}{16} + \frac{y^2}{9} \le 1 + \frac{z^2}{4},\ 0 \le z \le 1$", exakt="exakt-ur-texten", stil="blå"),
             O("kurva", "Bottenellipsen i xy-planet, där axlarna syns igenom.", stil="svart, tunn")],
            [("x", "vid x-axelns pil"), ("y", "vid y-axelns pil"), ("z", "vid z-axelns pil")],
            ["blå skål med liten elliptisk botten och stor elliptisk öppning", "axlarna x, y, z"],
            ["skålens ekvation (ur texten)"],
            ["I figuren är öppningen ungefär 1,4 gånger så bred som botten. Med 0 ≤ z ≤ 1 blir kvoten √(1 + 1/4) ≈ 1,12; kvoten 1,4 ≈ √2 passar i stället z = 2. Figuren är alltså troligen inte skalenlig i höjdled."],
            KOLL.format("PS3b.pdf", 4, "80 och 200")),
          besk=r"3D-figur med axlarna $x$, $y$ och $z$ och den blå skålen $S$: botten är en ellips i $xy$-planet och öppningen upptill en större ellips. Sidoytan (en del av en enmantlad hyperboloid) är smal nedtill och vidgar sig uppåt i en svängd profil. Figuren är troligen inte skalenlig: öppningen ser ut att vara ungefär $1{,}4$ gånger så bred som botten, medan olikheterna ger kvoten $\sqrt{1{,}25} \approx 1{,}12$."),
    ],
}

skriv(P, "problemseminarium 3b, 2026-12-18")
