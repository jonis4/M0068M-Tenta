"""Fas 4: M0055M 2024-08-29 (u1–u7). Svaren är jämförda med verifieringsskripten (körda 2026-12-18)
och figurerna med tenta240829_losn.pdf (75–100 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta240829_losn.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0055M_2024-08-29_u1"] = {
    "titel": "Tangentplan till nivåyta och tangentvektor till en skärningskurva",
    "kort": "Tangentplan + tangentvektor till skärningskurva (kryssprodukt)",
    "svar": [S("a", r"$3x - 2y + 2z = 1$", r"$3x - 2y + 2z = 1$", "Eq(3*x - 2*y + 2*z, 1)", ["planekvation"], "s. 5, inramat under a)"),
             S("b", r"$\begin{pmatrix} 2 \\ 6 \\ 3 \end{pmatrix}$", r"$\mathbf{v} = (2, 6, 3)$, eller en nollskild multipel av den.", "[2, 6, 3]", ["vektor"], "s. 5, understruket under b)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåytan; tangentvektorn till skärningskurvan är vinkelrät mot båda ytornas normaler.")]},
}

P["M0055M_2024-08-29_u2"] = {
    "titel": r"Kritiska punkter till $2x^3 + y^2 - 6xy$",
    "kort": "Bestäm och klassificera kritiska punkter",
    "svar": [S(None, r"$(0, 0)$ sadelpunkt, $(3, 9)$ lok. min.", r"$(0, 0)$ är en sadelpunkt och $(3, 9)$ är en lokal minimipunkt.", None, ["punkter-med-typ"], "s. 6, Svar")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter klassificeras med den kvadratiska formen (kvadratkomplettering).")]},
}

P["M0055M_2024-08-29_u3"] = {
    "titel": "Största och minsta värde på en ellips (Lagrange)",
    "kort": "Lagrange: linjär funktion på ellips",
    "svar": [S(None, r"Största värdet är $f(2, 5) = 22$. Minsta värdet är $f(-2, -5) = -22$.", r"Största värdet är $f(2, 5) = 22$ och minsta värdet är $f(-2, -5) = -22$.",
               "[22, -22]", ["heltal", "punkter"], "s. 7, Svar")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under bivillkor med Lagranges metod.")]},
}

P["M0055M_2024-08-29_u4"] = {
    "titel": r"Dubbelintegral av $\min\{x, y\}$ över enhetskvadraten",
    "kort": "Dubbelintegral av min{x, y} (dela längs y = x)",
    "svar": [S(None, r"$\frac{1}{2} - \frac{1}{6} = \underline{\frac{1}{3}}$", r"$\dfrac{1}{3}$", "1/3", ["rationellt"], "s. 7, sista raden")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererad dubbelintegral där den inre integralen delas vid x = y.")]},
}

P["M0055M_2024-08-29_u5"] = {
    "titel": "Volym under ett lutande plan ovanför ett parabelområde",
    "kort": "Volym: hitta gränserna för x och y",
    "svar": [S(None, r"$2 \cdot \frac{15 - 10 + 3}{30} = \underline{\frac{8}{15}} \text{ v.e.}$", r"$\dfrac{8}{15}$ v.e.", "8/15", ["rationellt"], "s. 8, sista raden under 5")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Volymen som trippelintegral; gränserna y ≤ 1 och −1 ≤ x ≤ 1 följer ur olikheterna.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, skalstreck="(−1, 1) och (1, 1) utskrivna."),
            [O("kurva", "Parabeln y = x².", r"$y = x^2$", exakt="exakt-i-figuren", stil="blå"),
             O("linje", "Linjen y = 1.", r"$y = 1$", exakt="exakt-i-figuren", stil="blå"),
             O("omrade", "Området D mellan parabeln och linjen, skrafferat.", r"$-1 \le x \le 1,\ x^2 \le y \le 1$", exakt="exakt-ur-texten", stil="blå skraffering")],
            [("(-1,1)", "vid vänstra skärningspunkten"), ("(1,1)", "vid högra skärningspunkten"), ("y = x²", "ovanför, till höger"), ("y = 1", "till höger om linjen")],
            ["skrafferat område mellan parabeln och linjen y = 1"], [], ["Axlarna syns inte tydligt i 75 dpi."], KOLL.format(8, 75))),
    ],
}

P["M0055M_2024-08-29_u6"] = {
    "titel": "Kurvintegral längs parabelbåge: dela fältet i konservativ del och rest",
    "kort": "Kurvintegral: fält = konservativ del + rest (parabelbåge)",
    "svar": [S(None, r"$I = I_1 + I_2 = e^{-4} - \dfrac{7}{3}$", r"$e^{-4} - \dfrac{7}{3}$", "exp(-4) - 7/3", ["uttryck-e"], "s. 9, Svar")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Kurvintegral av ett vektorfält längs en parabelbåge; den icke-konservativa delen räknas direkt."),
                                   KAP("16.2", "ocksa", [], "Den konservativa delen ∇e^{y−x²} ger slutpunkt minus startpunkt.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-0.5, 2.5], "y": [-0.3, 1.5]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "Parabelbågen C från (0, 0) via toppen (1, 1) till (2, 0).", r"$y = 2x - x^2,\ 0 \le x \le 2$", exakt="exakt-ur-texten", stil="ljusblå, heldragen", orient="ingen riktning utritad; texten säger från (0, 0) till (2, 0)"),
             O("punkt", "Ändpunkterna markerade med svarta prickar.", koord=[[0, 0], [2, 0]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("C", "under bågen, ljusblå, med pil mot bågens vänstra del"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["parabelbåge med prickar i ändpunkterna på x-axeln", "inga riktningspilar"],
            ["ändpunkternas och toppens koordinater (ur ekvationen); mätning i bilden ger samma skala i båda leden"], [], KOLL.format(3, 100))),
        F("l1", R("skiss", dict(AX2, skalstreck="Ändpunkternas koordinater utskrivna."),
            [O("kurva", "Parabelbågen C.", stil="blå", orient="från (0, 0) till (2, 0): pilspetsar på bågen pekar åt höger"),
             O("punkt", "Ändpunkterna.", koord=[[0, 0], [2, 0]], exakt="exakt-i-figuren", stil="prickar")],
            [("(0,0)", "vid vänstra ändpunkten"), ("(2,0)", "vid högra ändpunkten"), ("C", "ovanför till höger, med streck"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["parabelbåge med riktningspilar från (0, 0) mot (2, 0)"], [], ["Hur många pilspetsar som är ritade går inte att avgöra säkert i 75 dpi (minst en, på toppen)."], KOLL.format(8, 75))),
    ],
}

P["M0055M_2024-08-29_u7"] = {
    "titel": "Divergens, flöde ut ur en tetraeder och flöde genom dess sneda sida",
    "kort": "Divergens + flöde ut ur tetraeder (Gauss) + flöde genom en sida",
    "svar": [S("a", r"$0 + 1 + 0 = \underline{1}$", r"$\nabla \cdot \mathbf{F} = 1$", "1", ["heltal"], "s. 9, under a)"),
             S("b", r"$\frac{\frac{1 \cdot 2}{2} \cdot 2}{3} = \underline{\frac{2}{3}}$", r"$\dfrac{2}{3}$", "2/3", ["rationellt"], "s. 9, sista raden under b)"),
             S("c", r"$4 - 3 + \frac{2}{3} = \underline{\frac{5}{3}}$", r"$\dfrac{5}{3}$", "5/3", ["rationellt"], "s. 10, sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", ["b"], "Gauss sats: flödet ut ur tetraedern är volymintegralen av div F = 1, alltså volymen."),
                                   KAP("17.1", "ocksa", ["a"], "Divergensen av ett vektorfält."),
                                   KAP("16.6", "ocksa", ["c"], "Flödet genom den sneda sidan räknas direkt med N̂ dS = (2, 1, 1) dx dy.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Inga siffror.", "vy": "z uppåt, y åt höger, x snett nedåt höger (mot betraktaren)."},
            [O("kropp", "Tetraedern T med ett hörn i origo och ett hörn på varje koordinataxel, blåfylld.", koord=[[0, 0, 0], [1, 0, 0], [0, 2, 0], [0, 0, 2]], exakt="exakt-ur-texten", stil="blå fyllning, svarta kanter"),
             O("punkt", "Hörnen markerade med små prickar.", stil="svarta prickar")],
            [("x", "x-axelns pilspets"), ("y", "y-axelns pilspets"), ("z", "z-axelns pilspets")],
            ["blå tetraeder i första oktanten med hörn på axlarna", "inga koordinater utskrivna"],
            ["hörnens koordinater (ur olikheterna)"], [], KOLL.format(4, 100))),
        F("l1", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Hörnens koordinater utskrivna."},
            [O("kropp", "Skiss 1: tetraedern med den sneda sidan Y skrafferad.", koord=[[1, 0, 0], [0, 2, 0], [0, 0, 2]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("vektor", "Skiss 1: normalen N̂ från den sneda sidan.", stil="blå pil", orient="bort från T"),
             O("omrade", "Skiss 2: projektionen Y′ i xy-planet, triangeln under linjen 2x + y = 2, skrafferad.", koord=[[0, 0], [1, 0], [0, 2]], exakt="exakt-i-figuren", stil="blå skraffering")],
            [("(0,0,2)", "skiss 1, överst"), ("(0,2,0)", "skiss 1, höger"), ("(1,0,0)", "skiss 1, nederst"), ("N̂", "skiss 1, vid normalen"), ("Y", "skiss 1, med pil mot sidan"), ("z", "skiss 1"), ("y", "skiss 1"), ("x", "skiss 1"),
             ("(0,2)", "skiss 2"), ("(1,0)", "skiss 2"), ("2x + y = 2", "skiss 2"), ("Y′", "skiss 2"), ("x", "skiss 2"), ("y", "skiss 2")],
            ["tetraeder med skrafferad sned sida och en normal", "projektionen Y′ som en triangel i xy-planet"], [],
            ["Normalens exakta riktning i skiss 1 går inte att avgöra i 75 dpi."], KOLL.format(10, 75))),
    ],
}

skriv(P, "M0055M 2024-08-29, 2026-12-18")
