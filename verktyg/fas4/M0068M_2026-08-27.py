"""Fas 4: M0068M 2026-08-27 (u1–u6). Svaren är jämförda med verifieringsskripten (körda 2026-12-18)
och figurerna med scan_strom_2026-09-16-10-53-54.pdf (80 dpi översikt, 200–400 dpi detaljer)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "scan_strom_2026-09-16-10-53-54.pdf, sidan som bild (80 dpi, detaljer 200–400 dpi), 2026-12-18"
P = {}

P["M0068M_2026-08-27_u1"] = {
    "titel": "Volym mellan två paraboloider",
    "svar": [S(None, r"$4 \cdot 2\pi \cdot 4 = 32\pi \text{ v.e.}$", r"$V = 32\pi$ v.e.", "32*pi", ["pi-multipel"], "s. 1, sista raden")],
    "klassificering": {"kapitel": [
        KAP("15.4", "huvud", [], "Dubbelintegralen räknas helt i polära koordinater (0 ≤ r ≤ 2, 0 ≤ θ ≤ 2π); beslut F3 2026-12-19: huvudkapitlet är metoden, inte kurs.json."),
        KAP("15.2", "ocksa", [], "Volymen ställs upp som dubbelintegral av skillnaden mellan ytorna över projektionen x² + y² ≤ 4.")]},
}

P["M0068M_2026-08-27_u2"] = {
    "titel": "Största och minsta värde på halv cirkelskiva",
    "svar": [S(None, r"Det största värdet är $f(\pm 3, 0) = 81$, det minsta är $f(0, -2) = -48$.",
               r"Största värdet är $f(\pm 3, 0) = 81$ och minsta värdet är $f(0, -2) = -48$.",
               "[81, -48]", ["heltal", "punkter"], "s. 3, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i två delar.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, intervall={"x": [-3.5, 3.8], "y": [-3.4, 1.2]}, skalstreck="−3 och 3 vid x-axeln (ovanför axeln), −3 på y-axeln."),
            [O("omrade", "Nedre halvan av cirkelskivan med radie 3, skrafferad.", r"$x^2 + y^2 \le 9,\ y \le 0$", exakt="exakt-ur-texten", stil="svart skraffering"),
             O("kurva", "Nedre halvcirkeln från (−3, 0) via (0, −3) till (3, 0).", r"$x^2 + y^2 = 9,\ y \le 0$", exakt="exakt-ur-texten", stil="svart, heldragen"),
             O("stracka", "Diametern längs x-axeln från (−3, 0) till (3, 0).", r"$y = 0,\ -3 \le x \le 3$", exakt="exakt-ur-texten", stil="svart, kraftig")],
            [("-3", "ovanför x-axeln vid vänstra ändpunkten"), ("3", "ovanför x-axeln vid högra ändpunkten"), ("-3", "på y-axeln vid halvcirkelns lägsta punkt"),
             ("Radie 3", "till höger om bågen"), ("K", "nere till höger, med pil in i området"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["halv cirkelskiva under x-axeln, skrafferad", "axlarna gröna, kurvorna svarta"],
            ["att området är x² + y² ≤ 9, y ≤ 0 (ur uppgiftstexten)"], [], KOLL)),
        F("l2", R("skiss", dict(AX2, intervall={"x": [-3.5, 3.8], "y": [-3.4, 1.2]}, skalstreck="−3 och 3 vid x-axeln, −3 på y-axeln."),
            [O("stracka", "γ₁: diametern på x-axeln från (−3, 0) till (3, 0).", r"$y = 0,\ -3 \le x \le 3$", exakt="exakt-ur-texten", stil="svart, kraftig", orient="ingen riktning utritad"),
             O("kurva", "γ₂: nedre halvcirkeln med radie 3.", r"$x^2 + y^2 = 9,\ y \le 0$", exakt="exakt-ur-texten", stil="svart, heldragen", orient="ingen riktning utritad"),
             O("omrade", "Området, svagt skrafferat.", stil="grön skraffering")],
            [("γ₁", "ovanför x-axeln, med pil mot diametern"), ("γ₂", "nedanför, med pil mot bågen"), ("-3", "vid x-axeln, vänster"), ("3", "vid x-axeln, höger"), ("-3", "på y-axeln, nederst"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["randen uppdelad i diametern γ₁ och halvcirkeln γ₂", "inga riktningspilar på randen"], [], [], KOLL)),
    ],
}

P["M0068M_2026-08-27_u3"] = {
    "titel": "Dubbelintegral under hyperbel och trippelintegral över kon",
    "svar": [S("a", r"$-6\cos 8 + \sin 8 - \sin 2$", r"$-6\cos 8 + \sin 8 - \sin 2$", "-6*cos(8) + sin(8) - sin(2)", ["uttryck-trig"], "s. 4, sista raden under a)"),
             S("b", r"$6\pi \cdot 16 = 96\pi$", r"$96\pi$", "96*pi", ["pi-multipel"], "s. 5, sista raden")],
    "klassificering": {"kapitel": [
        KAP("15.2", "huvud", ["a"], "Itererad dubbelintegral där x integreras först (1 ≤ x ≤ 4/y), så att den inre integralen blir elementär."),
        KAP("15.5", "ocksa", ["b"], "Trippelintegral över kroppen mellan konen och planet z = 4; den udda termen försvinner av symmetri."),
        KAP("15.6", "ocksa", ["b"], "Efter z-integrationen räknas resten i cylindriska koordinater (0 ≤ r ≤ 2).")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, intervall={"x": [0, 4.8], "y": [0, 4.5]}, skalstreck="Skalstreck på x-axeln, 1 och 4 utskrivna; 1 och 4 på y-axeln."),
            [O("kurva", "Hyperbelbågen xy = 4 från (1, 4) till (4, 1).", r"$xy = 4$", exakt="exakt-i-figuren", stil="grön, heldragen"),
             O("stracka", "Vänsterkanten x = 1 från (1, 1) till (1, 4).", r"$x = 1$", exakt="exakt-ur-texten", stil="svart"),
             O("stracka", "Nederkanten y = 1 från (1, 1) till (4, 1).", r"$y = 1$", exakt="exakt-ur-texten", stil="svart"),
             O("omrade", "Området Ω mellan kanterna och hyperbeln, skrafferat.", r"$x \ge 1,\ y \ge 1,\ xy \le 4$", exakt="exakt-ur-texten", stil="svart skraffering"),
             O("punkt", "Hörnen (1, 4) och (4, 1) markerade med prickar.", koord=[[1, 4], [4, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("xy = 4", "uppe till höger om hyperbeln, med pil mot kurvan"), ("Ω", "till höger, med vågig pil in i området"), ("1", "x-axeln"), ("4", "x-axeln"), ("1", "y-axeln"), ("4", "y-axeln"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["skrafferat område mellan x = 1, y = 1 och en fallande hyperbelbåge"],
            ["hörnens koordinater (ur gränserna i texten)"], [], KOLL)),
        F("l2", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "4 på z-axeln (skiss 1); inga siffror i skiss 2.",
                           "vy": "Skiss 1: snett ovanifrån, z uppåt, y åt höger nedåt, x åt vänster. Skiss 2: xy-planet ovanifrån."},
            [O("yta", "Skiss 1: konen z = 2√(x² + y²) med spetsen i origo och öppningen upptill, med vågräta cirklar och linjer från spetsen.", r"$z = 2\sqrt{x^2 + y^2}$", exakt="exakt-ur-texten", stil="svart"),
             O("omrade", "Skiss 1: locket i planet z = 4, skrafferat.", r"$z = 4,\ x^2 + y^2 \le 4$", exakt="exakt-ur-texten", stil="grön kant, svart skraffering"),
             O("linje", "Skiss 1: streckade lodlinjer från lockets kant ned till xy-planet.", stil="svart, streckad"),
             O("omrade", "Skiss 1: skuggan E i xy-planet, skrafferad.", r"$x^2 + y^2 \le 4$", exakt="exakt-ur-texten", stil="svart skraffering"),
             O("omrade", "Skiss 2 (till höger under texten): cirkelskivan E i xy-planet, skrafferad.", r"$x^2 + y^2 \le 2^2$", exakt="exakt-ur-texten", stil="svart skraffering")],
            [("z", "z-axeln"), ("4", "på z-axeln vid locket"), ("D", "till höger om konen"), ("E", "under skuggan, med streck"), ("x", "x-axeln, till vänster"), ("y", "y-axeln, nere till höger"),
             ("E", "skiss 2, med vågig pil in i skivan"), ("Radie 2", "skiss 2, under skivan"), ("x", "skiss 2, x-axeln"), ("y", "skiss 2, y-axeln")],
            ["spetsig kon med skrafferat lock vid z = 4", "skuggan E under konen", "en separat liten skiss av skivan E med texten \"Radie 2\""],
            ["konens ekvation och radien 2 (ur texten)"],
            ["Den lilla skissen av skivan E (texten \"Radie 2\") har ingen egen figurrad i konverteringen; den räknas här till samma figur."], KOLL)),
    ],
}

P["M0068M_2026-08-27_u4"] = {
    "titel": "Kedjeregeln i polära koordinater: temperatur på ett golv",
    "svar": [S("a", r"$\frac{\partial T}{\partial x} \cdot \frac{x}{\sqrt{x^2 + y^2}} + \frac{\partial T}{\partial y} \cdot \frac{y}{\sqrt{x^2 + y^2}}$" + "\n\n" + r"$-\frac{\partial T}{\partial x} \cdot y + \frac{\partial T}{\partial y} \cdot x$",
               r"$\dfrac{\partial T}{\partial r} = \dfrac{x}{\sqrt{x^2 + y^2}}\dfrac{\partial T}{\partial x} + \dfrac{y}{\sqrt{x^2 + y^2}}\dfrac{\partial T}{\partial y}$ och $\dfrac{\partial T}{\partial \theta} = -y\dfrac{\partial T}{\partial x} + x\dfrac{\partial T}{\partial y}$.",
               None, ["partiella-derivator"], "s. 6, sista raderna i (1) och (2)"),
             S("b", r"$\frac{\partial T}{\partial x} = -\frac{5}{4}\ ^\circ\mathrm{C/m}$" + "\n\n" + r"$\frac{\partial T}{\partial \theta} = -\left( -\frac{5}{4} \right) \cdot 3 + 5 \cdot 4 = \frac{15}{4} + 20 = \frac{95}{4}\ ^\circ\mathrm{C}$",
               r"$\dfrac{\partial T}{\partial x} = -\dfrac{5}{4}$ °C/m och $\dfrac{\partial T}{\partial \theta} = \dfrac{95}{4}$ °C (per radian).",
               "[-5/4, 95/4]", ["rationellt", "enhet"], "s. 6, inramat under b)"),
             S("c", r"$\frac{5}{4\sqrt{5}}(-1 + 8) = \frac{7\sqrt{5}}{4}\ ^\circ\mathrm{C/m}$", r"$D_{\hat{\mathbf{v}}}T(P) = \dfrac{7\sqrt{5}}{4}$ °C/m", "7*sqrt(5)/4", ["rotuttryck", "enhet"], "s. 7, sista raden")],
    "klassificering": {"kapitel": [
        KAP("13.5", "huvud", ["a", "b"], "Kedjeregeln för T(x, y) med x = r cos θ, y = r sin θ ger ∂T/∂r och ∂T/∂θ."),
        KAP("13.3", "ocksa", ["b"], "Värdena på de partiella derivatorna ∂T/∂x och ∂T/∂θ i P, med enheter."),
        KAP("13.7", "ocksa", ["c"], "Riktningsderivata som gradienten gånger den normerade riktningsvektorn.")]},
    "figurer": [
        F("l1", R("skiss", None,
            [O("ovrigt", "Beroendeträd: T överst, grenar till x och y, och var och en av dem grenar till r och θ.", stil="grön"),
             O("ovrigt", "Liten skiss nere till vänster: xy-axlar och en sträcka från origo till en punkt (prick), märkt r, med vinkeln θ mot x-axeln.", stil="grön och svart")],
            [("T", "överst i trädet"), ("x", "trädet, vänster gren"), ("y", "trädet, höger gren"), ("r", "trädets löv (två gånger)"), ("θ", "trädets löv (två gånger)"),
             ("r", "skissen, vid sträckan"), ("θ", "skissen, vid vinkeln"), ("x", "skissen, x-axeln"), ("y", "skissen, y-axeln")],
            ["beroendeträd T → (x, y) → (r, θ)", "skiss av en punkt med polära koordinater"], [], [], KOLL)),
    ],
}

P["M0068M_2026-08-27_u5"] = {
    "titel": "Icke-konservativt fält: kurvintegral längs halvcirkel med Greens sats",
    "svar": [S("a", r"$\cos y + 2x - \cos y - 2x - 2y = -2y$" + "\n\n" + r"Därför är $\bar{F}$ *inte* konservativt.",
               r"Nej. $\dfrac{\partial Q}{\partial x} - \dfrac{\partial P}{\partial y} = -2y \ne 0$, så $\mathbf{F}$ är inte konservativt och har ingen potential.",
               "False", ["ja-nej"], "s. 8, under a)"),
             S("b", r"$\int_\gamma P\, dx + Q\, dy = \frac{32}{3}$", r"$\dfrac{32}{3}$", "32/3", ["rationellt"], "s. 9, inramat")],
    "klassificering": {"kapitel": [
        KAP("17.3", "huvud", ["b"], "Bågen sluts med sträckan på x-axeln och Greens sats används på halvskivan; beslut F3 2026-12-19: huvudkapitlet är metoden, inte kurs.json."),
        KAP("16.4", "ocksa", ["b"], "Kurvintegral av ett vektorfält längs en orienterad halvcirkelbåge; sträckan på x-axeln räknas direkt."),
        KAP("16.2", "ocksa", ["a"], "Villkoret ∂Q/∂x = ∂P/∂y för konservativt fält."),
        KAP("15.4", "ocksa", ["b"], "Dubbelintegralen av −2y över halvskivan räknas i polära koordinater (π ≤ θ ≤ 2π).")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, intervall={"x": [-2.9, 3.8], "y": [-2.4, 1.3]}, skalstreck="−2 och 2 utskrivna ovanför x-axeln."),
            [O("omrade", "Nedre halvskivan D, skrafferad.", r"$x^2 + y^2 \le 4,\ y \le 0$", exakt="exakt-ur-texten", stil="svart skraffering"),
             O("kurva", "γ: nedre halvcirkeln från (−2, 0) via (0, −2) till (2, 0).", r"$x^2 + y^2 = 4,\ y \le 0$", exakt="exakt-ur-texten", stil="svart, heldragen",
               orient="moturs: den högra pilen pekar snett uppåt höger mot (2, 0); den vänstra pilspetsen är otydlig"),
             O("stracka", "σ: sträckan på x-axeln från (2, 0) till (−2, 0).", r"$y = 0,\ -2 \le x \le 2$", exakt="exakt-ur-texten", stil="grön", orient="åt vänster: två pilar på x-axeln pekar åt vänster")],
            [("-2", "ovanför x-axeln, vänster"), ("2", "ovanför x-axeln, höger"), ("σ", "ovanför x-axeln, mellan y-axeln och 2"), ("D", "i halvskivan"), ("γ", "nedanför bågen, till höger"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["skrafferad halvskiva under x-axeln", "pilar åt vänster på x-axeln", "pil uppåt höger på bågens högra del"],
            ["att bågen har radie 2 och att γ är moturs (ur uppgiftstexten)"],
            ["Pilspetsen på bågens vänstra del är otydligt ritad; dess riktning går inte att avgöra säkert ur bilden (400 dpi). Den högra pilen och texten anger moturs. Tredje jämförelsen (fas 6, 400 dpi, 2026-12-19): fortfarande inte entydig."], KOLL + "; tredje jämförelsen (fas 6, 110 och 400 dpi) 2026-12-19: axlarnas utsträckning mätt till x ≈ −2,9…3,8 och y ≈ −2,4…1,3 (skala 194 px per enhet)"),
          kritisk=True),
    ],
}

P["M0068M_2026-08-27_u6"] = {
    "titel": "Helikoid: känn igen ytan, ytelement och flöde",
    "svar": [S("a", r"Ytan är en helikoid.",
               r"En helikoid (spiralyta), alltså ingen av de uppräknade ytorna: punkten på avstånd $r < 2$ från $z$-axeln ligger på höjden $z = \theta$, så en radiell sträcka lyfts likformigt medan den vrids ett halvt varv runt $z$-axeln ($0 < z < \pi$).",
               None, ["ord"], "s. 10, under a)"),
             S("b", r"$\hat{N}\, dS = \begin{bmatrix} \sin\theta \\ -\cos\theta \\ r \end{bmatrix} dr\, d\theta$",
               r"$\hat{\mathbf{N}}\,dS = (\sin\theta,\ -\cos\theta,\ r)\,dr\,d\theta$ (plustecken, eftersom tredje komponenten $r > 0$).",
               "[sin(theta), -cos(theta), r]", ["vektor", "uttryck-trig"], "s. 10, efter \"så\""),
             S("c", r"$2\pi - \pi + 0 = \pi$", r"$\pi$", "pi", ["pi-multipel"], "s. 11, sista raden i uträkningen")],
    "klassificering": {"kapitel": [
        KAP("16.6", "huvud", ["b", "c"], "Orienterat ytelement N̂ dS och flöde genom en parametriserad yta."),
        KAP("16.5", "ocksa", ["a", "b"], "Ytan känns igen ur parametriseringen, och ytelementet fås ur kryssprodukten av de partiella derivatorna.")]},
    "figurer": [
        F("l1", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "2 på x-axeln, π på z-axeln.",
                           "vy": "Snett ovanifrån: z uppåt, y åt höger, x snett nedåt vänster (mot betraktaren)."},
            [O("yta", "Helikoiden: en spiralyta som börjar längs x-axeln vid z = 0 och vrider sig runt z-axeln uppåt till höjden π.", r"$x = r\cos\theta,\ y = r\sin\theta,\ z = \theta,\ 0 < r < 2,\ 0 < \theta < \pi$", exakt="exakt-ur-texten", stil="grön och svart, tätt streckad"),
             O("kurva", "Ytterkanten (spiral med radie 2) från x-axeln runt mot y-axeln och uppåt.", stil="grön"),
             O("ovrigt", "Vågräta streck vid z-axeln (ytans radiella linjer), bland annat vid π.", stil="svart")],
            [("z", "z-axelns pilspets"), ("y", "y-axelns pilspets"), ("x", "x-axelns pilspets"), ("2", "på x-axeln"), ("π", "på z-axeln")],
            ["streckad spiralyta runt z-axeln mellan z = 0 och z = π", "ytterkanten grön"],
            ["parametriseringen och gränserna (ur uppgiftstexten)", "att ytan vrider sig moturs sett ovanifrån (θ växer från 0 till π)"],
            ["Skissen är grov; ytans vridning går inte att följa i detalj, och var ytan slutar vid θ = π (x = −2) syns inte tydligt.",
             "Ett kort vågrätt streck högst upp till höger om z-axeln har ingen etikett; vad det föreställer framgår inte."], KOLL)),
        F("l2", R("skiss", None,
            [O("ovrigt", "Tredje komponenten r i kryssprodukten inringad med en grön streckad ring, med en pil till texten \">0\".", stil="grön, streckad")],
            [(">0", "nedanför till höger om den inringade komponenten")], ["grön streckad markering i uträkningen av kryssprodukten"], [], [], KOLL)),
    ],
}

skriv(P, "M0068M 2026-08-27, 2026-12-18")
