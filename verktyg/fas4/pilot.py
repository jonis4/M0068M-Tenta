"""Fas 4, pilot: skriver databas/manuellt/<id>.json för M0068M 2026-05-29 och M0055M 2026-03-12.
Allt manuellt arbete för piloten står här; svaren är jämförda med verifieringsskripten (körda 2026-12-18)
och figurerna med pdf-sidorna (110 dpi, detaljer 200–300 dpi)."""
import json, sys
from pathlib import Path

DB = Path(sys.argv[1]) / "databas" / "manuellt"
KOLL_MAJ = "M0068M_maj_26.pdf, sidan som bild (110 dpi, detaljer 200–300 dpi), 2026-12-18"
KOLL_M55 = "tenta260312_losn.pdf, sidan som bild (110 dpi, detaljer 300 dpi), 2026-12-18"


def S(del_, off, korr, maskin, form, plats, status="stammer", av=None):
    return {"del": del_, "officiellt_md": off, "korrekt_md": korr, "maskinlasbart": maskin, "status": status,
            "avvikelser": av or [], "svarsform": form, "plats_i_losning": plats}


def KAP(id_, roll, delar, mot):
    return {"id": id_, "roll": roll, "delar": delar, "motivering": mot}


def O(slag, besk, ekv=None, koord=None, exakt="ungefarlig", stil="", orient=None):
    d = {"slag": slag, "beskrivning": besk, "exakthet": exakt, "stil": stil, "orientering": orient}
    if ekv is not None:
        d["ekvation_md"] = ekv
    if koord is not None:
        d["koordinater"] = koord
    return d


def R(typ, ks, objekt, etiketter, syns, harlett, osakert, koll):
    return {"typ": typ, "koordinatsystem": ks, "objekt": objekt,
            "etiketter": [{"text": t, "placering": p} for t, p in etiketter],
            "syns_i_figuren": syns, "harlett": harlett, "osakert": osakert, "kontrollerad_mot": koll}


def F(id_, rek, besk=None, kritisk=False, del_=None):
    d = {"id": id_, "rekonstruktion": rek, "kritisk": kritisk, "status": "beskriven", "del": del_}
    if besk:
        d["beskrivning_md"] = besk
    return d


AX2 = {"axlar": ["x", "y"], "axlar_syns": True}
P = {}

# ======================================================================= M0068M 2026-05-29
P["M0068M_2026-05-29_u1"] = {
    "titel": "Största och minsta värde på halv ellipsskiva",
    "svar": [S(None, r"Det största värdet är $f(0, \pm 1) = 8$, det minsta är $f\left( \tfrac{1}{4}, 0 \right) = -\tfrac{1}{8}$.",
               r"Största värdet är $f(0, \pm 1) = 8$ och minsta värdet är $f\left(\tfrac14, 0\right) = -\tfrac18$.",
               "[8, -1/8]", ["heltal", "rationellt", "punkter"], "s. 4, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritiska punkter och randgenomsökning.")]},
    "figurer": [
        F("l1", R("skiss", dict(AX2, intervall={"x": [0, 2.3], "y": [-1.2, 1.4]}, skalstreck="Röda markeringar: 1 och −1 på y-axeln, 2 på x-axeln."),
                  [O("omrade", "Högra halvan av ellipsskivan, rödskrafferad.", r"$x^2 + 4y^2 \le 4,\ x \ge 0$", exakt="exakt-ur-texten", stil="röd skraffering"),
                   O("kurva", "Ellipsbågen från (0, 1) via (2, 0) till (0, −1).", r"$x^2 + 4y^2 = 4,\ x \ge 0$", exakt="exakt-ur-texten", stil="grön, heldragen"),
                   O("stracka", "Vänsterkanten längs y-axeln från (0, −1) till (0, 1).", r"$x = 0,\ -1 \le y \le 1$", exakt="exakt-ur-texten", stil="röd")],
                  [("K", "uppe till höger, med en böjd pil in i området"), ("1", "på y-axeln, röd"), ("-1", "på y-axeln, röd"), ("2", "på x-axeln, röd"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
                  ["halv ellipsskiva till höger om y-axeln", "skrafferad", "etiketterna 1, −1, 2 och K"],
                  ["ellipsens ekvation och halvaxlarna 2 och 1 (från uppgiftstexten)"], [], KOLL_MAJ)),
        F("l2", R("skiss", dict(AX2, intervall={"x": [0, 2.3], "y": [-1.2, 1.3]}, skalstreck="1 och −1 på y-axeln, 2 på x-axeln."),
                  [O("kurva", "γ₁: ellipsbågen från (0, 1) via (2, 0) till (0, −1).", r"$x^2 + 4y^2 = 4,\ x \ge 0$", exakt="exakt-ur-texten", stil="grön, heldragen", orient="ingen riktning utritad"),
                   O("stracka", "γ₂: sträckan på y-axeln från (0, −1) till (0, 1).", r"$x = 0,\ -1 \le y \le 1$", exakt="exakt-ur-texten", stil="röd", orient="ingen riktning utritad")],
                  [("γ₁", "uppe till höger, med pil mot ellipsbågen"), ("γ₂", "till vänster, med pil mot y-axeln"), ("1", "y-axeln"), ("-1", "y-axeln"), ("2", "x-axeln"), ("∂K = γ₁ ∪ γ₂", "text till höger om figuren")],
                  ["randen uppdelad i en ellipsbåge (grön) och en sträcka på y-axeln (röd)", "inga riktningspilar på randen"],
                  [], [], KOLL_MAJ)),
        F("l3", R("skiss", dict(AX2, intervall={"x": [0, 2.3], "y": [-1.2, 1.4]}, skalstreck="1 och −1 på y-axeln; 1 och 2 på x-axeln."),
                  [O("omrade", "Halva ellipsskivan, grönskrafferad.", r"$x^2 + 4y^2 \le 4,\ x \ge 0$", exakt="exakt-ur-texten", stil="grön skraffering"),
                   O("punkt", "Fem kandidatpunkter markerade med röda ringar.", koord=[[0, 1], [0, -1], [0, 0], [0.25, 0], [2, 0]], exakt="exakt-ur-texten", stil="röda ringar/prickar")],
                  [("K", "uppe till höger, med böjd pil in i området"), ("1", "y-axeln och x-axeln"), ("-1", "y-axeln"), ("2", "x-axeln")],
                  ["fem röda markeringar: två på y-axeln vid ±1, en i origo, en strax till höger om origo och en vid x = 2"],
                  ["punkternas exakta koordinater (ur tabellen bredvid figuren)"], [], KOLL_MAJ)),
    ],
}

P["M0068M_2026-05-29_u2"] = {
    "titel": "Minsta riktningsderivata och kritiska punkter",
    "svar": [S("a", r"$-\frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix}$" + "\n\n" + r"$-\lVert \nabla f(1, -1) \rVert = -5$",
               r"$\mathbf{u} = -\tfrac{1}{5}(3, 4)$; det minsta värdet är $-5$.",
               "[[-3/5, -4/5], -5]", ["enhetsvektor", "heltal"], "s. 5, under a)"),
             S("b", r"därför är $(0, 0)$ en lokal minimipunkt" + "\n\n" + r"varför $\left( \tfrac{1}{12}, -\tfrac{1}{6} \right)$ är en sadelpunkt",
               r"$(0, 0)$ är en lokal minimipunkt och $\left(\tfrac{1}{12}, -\tfrac{1}{6}\right)$ är en sadelpunkt.",
               None, ["punkter-med-typ"], "s. 6, sista meningen för respektive punkt")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", ["b"], "Kritiska punkter klassificeras med andraderivatornas kvadratiska form."),
                                   KAP("13.7", "ocksa", ["a"], "Riktningsderivata via gradienten; minsta värdet i riktningen −∇f.")]},
}

P["M0068M_2026-05-29_u3"] = {
    "titel": "Kurva på paraboloid: normal- och tangentvektorer",
    "uppgift": {"avslutning_fran": "Ingen av vektorerna"},
    "svar": [S("a", r"vilket innebär att den också ligger på $Y$.",
               r"Visat: $x^2 + 4y^2 = 4t^2(\cos^2 \pi t + \sin^2 \pi t) = 4t^2 = z$ för varje $t$.",
               None, ["visa"], "s. 7, under a)"),
             S("b", r"$\bar{n} = \nabla f(2, 0, 4) = \begin{bmatrix} -4 \\ 0 \\ 1 \end{bmatrix}$" + "\n\n" + r"$\bar{v} = \bar{r}'(-1) = \begin{bmatrix} -2 \\ \pi \\ -8 \end{bmatrix}$",
               r"$\mathbf{n} = (-4, 0, 1)$ och $\mathbf{v} = (-2, \pi, -8)$, eller nollskilda multipler av dem. Punkten motsvarar $t = -1$ (inte $t = 1$).",
               "[[-4, 0, 1], [-2, pi, -8]]", ["vektor"], "s. 8, under b)"),
             S("c", r"$\bar{w} = \bar{n} \times \bar{v} = \begin{bmatrix} -4 \\ 0 \\ 1 \end{bmatrix} \times \begin{bmatrix} -2 \\ \pi \\ -8 \end{bmatrix} = \begin{bmatrix} -\pi \\ -34 \\ -4\pi \end{bmatrix}$",
               r"$\mathbf{w} = \mathbf{n} \times \mathbf{v} = (-\pi, -34, -4\pi)$, eller en nollskild multipel av den.",
               "[-pi, -34, -4*pi]", ["vektor"], "s. 9, under c)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", ["b", "c"], "Gradienten är normal till nivåytan z − x² − 4y² = 0; w fås ortogonal mot både n och v."),
                                   KAP("12.1", "ocksa", ["a", "b"], "Kurvan som vektorvärd funktion: punkterna på kurvan och tangentvektorn r′(t).")]},
    "figurer": [F("l1", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Två skalstreck på x-axeln, det andra märkt 2.", "vy": "Snett ovanifrån: z uppåt, y åt höger, x snett nedåt vänster (mot betraktaren)."},
        [O("yta", "Uppåtöppen skål (elliptisk paraboloid) Y med spetsen i origo, avskuren upptill med en ellips.", r"$z = x^2 + 4y^2$", exakt="exakt-ur-texten", stil="grön, heldragen; några vågräta nivålinjer och en skrafferad fläck till höger"),
         O("punkt", "P på skålens vänstra sida, markerad med en ring.", koord=[2, 0, 4], exakt="exakt-ur-texten", stil="ring"),
         O("vektor", "n̄ från P snett nedåt vänster.", koord=[-4, 0, 1], exakt="exakt-ur-texten", stil="mörk, pilspets"),
         O("vektor", "v̄ från P nedåt (något åt höger).", koord=[-2, 3.14159, -8], exakt="exakt-ur-texten", stil="mörk, pilspets"),
         O("vektor", "w̄ från P åt vänster.", koord=[-3.14159, -34, -12.566], exakt="exakt-ur-texten", stil="röd, pilspets"),
         O("ovrigt", "Röda rätvinkelmarkeringar vid P mellan vektorerna.", stil="röd"),
         O("linje", "Två långa linjer som går ut åt höger från skålens högra kant.", stil="grön")],
        [("z", "z-axelns pilspets"), ("y", "y-axelns pilspets"), ("x", "x-axelns pilspets"), ("Y", "till höger om skålen, med pil"), ("γ", "ovanför P"), ("P", "till höger om punkten, med pil"), ("n̄", "vid n-vektorns spets"), ("v̄", "vid v-vektorns spets"), ("w̄", "vid w-vektorns spets, rött"), ("2", "vid x-axeln"), ("c)", "uppe till vänster")],
        ["skål med tre vektorer från P, w röd", "rätvinkelmarkeringar"],
        ["vektorernas koordinater (ur lösningen)", "att skålen är z = x² + 4y²"],
        ["Kurvan γ syns inte tydligt; etiketten γ står vid P men kurvans förlopp går inte att följa.",
         "Vad de två långa linjerna till höger och den skrafferade fläcken föreställer framgår inte (kanske tangentplanet)."], KOLL_MAJ))],
}

P["M0068M_2026-05-29_u5"] = {
    "titel": "Greens sats över cirkelsektor",
    "svar": [S(None, r"$\frac{\frac{17\pi}{4} + \frac{3}{2}}{8} = \frac{17\pi + 6}{32}$",
               r"$\dfrac{17\pi + 6}{32}$", "(17*pi + 6)/32", ["rationellt", "pi-multipel"], "s. 12, sista raden")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats gör kurvintegralen längs randen till en dubbelintegral över sektorn."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen över sektorn räknas i polära koordinater (0 ≤ r ≤ 1, 0 ≤ θ ≤ π/4).")]},
    "figurer": [F("l1", R("skiss", dict(AX2, intervall={"x": [0, 1.3], "y": [0, 1.2]}, skalstreck="Inga siffror."),
        [O("omrade", "Cirkelsektorn D mellan x-axeln och linjen y = x, innanför enhetscirkeln.", r"$x^2 + y^2 \le 1,\ 0 \le y \le x$", exakt="exakt-ur-texten", stil="grön skraffering"),
         O("kurva", "Randen γ = ∂D: sträckan på x-axeln, cirkelbågen och sträckan längs y = x.", exakt="exakt-ur-texten", stil="mörk, heldragen", orient="moturs: pil åt höger på x-axeln, uppåt på bågen och mot origo längs y = x"),
         O("kurva", "Svag förlängning av cirkelbågen från sektorns övre hörn bort till y-axeln.", r"$x^2 + y^2 = 1$", exakt="ungefarlig", stil="ljus, tunn")],
        [("D", "uppe till höger, med böjd pil in i sektorn"), ("γ = ∂D", "vid bågen, med pil"), ("γ = ∂D", "text till höger om figuren"), ("x", "x-axeln"), ("y", "y-axeln")],
        ["sektor mellan x-axeln och diagonalen", "riktningspilar moturs på alla tre randdelarna"],
        ["att bågen är enhetscirkeln och linjen y = x (ur uppgiften)"], [], KOLL_MAJ))],
}

P["M0068M_2026-05-29_u6"] = {
    "titel": "Flöde genom kon med Gauss sats",
    "svar": [S(None, r"$\iint_Y \bar{F} \cdot \hat{N}\, dS = \frac{\pi}{2} - 3\pi = -\frac{5\pi}{2}$",
               r"$-\dfrac{5\pi}{2}$", "-5*pi/2", ["pi-multipel"], "s. 15, sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", [], "Gauss sats efter att konen slutits med ett lock."),
                                   KAP("16.6", "ocksa", [], "Flödet genom locket z = 1 med uppåtriktad normal räknas direkt."),
                                   KAP("15.6", "ocksa", [], "Trippelintegralen av div F = 2z över kroppen räknas i cylindriska koordinater.")]},
    "figurer": [
        F("l1", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "1 på z-axeln.", "vy": "Snett ovanifrån: z uppåt, y åt höger, x snett nedåt vänster."},
            [O("yta", "Skiss 1: konen Y med spetsen i origo och öppningen vid z = 1.", r"$z = \sqrt{x^2 + y^2},\ z \le 1$", exakt="exakt-ur-texten", stil="grön, med inre linjer"),
             O("vektor", "Skiss 1: utåtriktad normal N̂ från konytan snett nedåt höger.", stil="mörk, pilspets"),
             O("omrade", "Skiss 1: skivan E i xy-planet under konen.", r"$x^2 + y^2 \le 1$", exakt="exakt-ur-texten", stil="röd skraffering"),
             O("linje", "Skiss 1: lodräta linjer från konens kant ned till skivan E.", stil="röd"),
             O("yta", "Skiss 2 (mindre, till höger): konen med locket L upptill och kroppen K inuti.", stil="grön kon, rött lock, röda linjer från spetsen"),
             O("ovrigt", "Skiss 2: axlarna x, y, z.", stil="grön")],
            [("z", "z-axeln (båda skisserna)"), ("y", "y-axeln"), ("x", "x-axeln"), ("1", "på z-axeln, skiss 1"), ("Y", "till höger om konen, med böjd pil"), ("N̂", "vid normalen, skiss 1"), ("E", "under skivan, röd"), ("L", "vid locket, skiss 2, röd"), ("K", "skiss 2, med pil in i konen")],
            ["konen med en utåtriktad normal", "skivan E rödskrafferad", "en andra, mindre skiss med lock L och kropp K"],
            ["konens ekvation (ur uppgiften)"], [], KOLL_MAJ)),
        F("l2", R("skiss", {"axlar": [], "axlar_syns": False, "vy": "Snett ovanifrån."},
            [O("yta", "Konen med locket, locket skrafferat.", stil="grön"),
             O("vektor", "N̂ på locket, rakt uppåt.", stil="röd, pilspets", orient="uppåt (utåt från kroppen)"),
             O("vektor", "N̂ på konytan, snett nedåt-utåt (höger).", stil="röd/mörk, pilspets", orient="utåt från kroppen")],
            [("N̂", "ovanför locket, röd"), ("N̂", "vid konytans normal, röd")],
            ["två utåtriktade normaler: uppåt på locket och snett nedåt på konen"], [], [], KOLL_MAJ)),
    ],
}

# u4 har redan titel/svar/kapitel (fas 2); här läggs figurerna till.
P["M0068M_2026-05-29_u4"] = {
    "figurer": [
        F("l1", R("skiss", {"axlar": ["x", "y", "z"], "axlar_syns": True, "skalstreck": "Inga siffror.", "vy": "Snett ovanifrån: z uppåt, y åt höger, x snett nedåt vänster."},
            [O("kropp", "Klotet (övre delen) med kalotten D överst, ovanför planet z = 2.", r"$x^2 + y^2 + z^2 \le 13,\ z \ge 2$", exakt="exakt-ur-texten", stil="grön kontur; kalotten rödskrafferad"),
             O("kurva", "Snittcirkeln vid z = 2.", r"$x^2 + y^2 = 9,\ z = 2$", exakt="exakt-ur-texten", stil="röd"),
             O("omrade", "Cirkelskivan E i xy-planet (projektionen), skrafferad.", r"$x^2 + y^2 \le 9$", exakt="exakt-ur-texten", stil="röd skraffering")],
            [("D", "uppe till höger, med pil mot kalotten"), ("z=2", "till höger om snittcirkeln, röd, med pil"), ("E", "i skivan"), ("x", "x-axeln"), ("y", "y-axeln"), ("z", "z-axeln"), ("4", "till vänster, uppgiftsnumret")],
            ["kalotten överst rödskrafferad", "markering z = 2", "skivan E i xy-planet"],
            ["radien 3 för snittcirkeln (ur lösningen)"], [], KOLL_MAJ)),
        F("l2", R("skiss", dict(AX2, intervall={"x": [-3.5, 3.5], "y": [-3.5, 3.5]}, skalstreck="Inga siffror på axlarna."),
            [O("omrade", "Cirkelskivan E centrerad i origo.", r"$x^2 + y^2 \le 3^2$", exakt="exakt-ur-texten", stil="grön cirkel, röd skraffering")],
            [("E", "uppe till höger, med vågig pil"), ("Radie 3", "nere till höger, med streck mot cirkeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["skrafferad cirkelskiva", "texten \"Radie 3\""], [], [], KOLL_MAJ)),
    ],
}

# ======================================================================= M0055M 2026-03-12
P["M0055M_2026-03-12_u1"] = {
    "titel": "Tangentplan till nivåyta och en linje som skär det (Pollux nät)",
    "kort": "Tangentplan till yta + skär en linje tangentplanet? (berättelse)",
    "svar": [S("a", r"$\boxed{3x + 7y - 3z = 2}$", r"$3x + 7y - 3z = 2$", "Eq(3*x + 7*y - 3*z, 2)", ["planekvation"], "under (a), inramat"),
             S("b", r"simmar i riktningen $\boxed{\bar{v} = \hat{\imath} - 2\hat{\jmath}}$" + "\n\n" + r"kommer fishen att *korsa tangentplanet* och fastna i Pollux' nät!",
               r"$\mathbf{v} = \mathbf{i} - 2\mathbf{j} = (1, -2, 0)$. Ja, fisken fastnar: $\mathbf{N} \cdot \mathbf{v} = -11 \ne 0$, så linjen korsar tangentplanet i $P$.",
               "[1, -2, 0]", ["vektor", "ja-nej"], "under b), inramat och sista meningen")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten ∇F(P) är normal till nivåytan och ger tangentplanet; i (b) avgör N · v om linjen korsar planet.")]},
    # Fas 6 (2026-12-19), figurer_pdf.py: dekorbilden finns inte i konverteringen.
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"Fas 6 (2026-12-19): pdf:en (tenta260312_losn s. 1) har ett foto av sjön Grasmere ovanför uppgiftstexten. Konverteringen har inte med det. Det är en dekorbild som inte behövs för uppgiften."}],
}

P["M0055M_2026-03-12_u2"] = {
    "titel": r"Kedjeregeln för $w = f(xz, yz)$",
    "kort": "Kedjeregeln: partiella derivator + visa en identitet",
    "svar": [S("a", r"$f_1 \cdot z + f_2 \cdot 0 = zf_1$" + "\n\n" + r"$f_1 \cdot 0 + f_2 \cdot z = zf_2$" + "\n\n" + r"$f_1 \cdot x + f_2 \cdot y = xf_1 + yf_2$",
               r"$w_x = zf_1$, $w_y = zf_2$, $w_z = xf_1 + yf_2$, där $f_1, f_2$ beräknas i $(xz, yz)$.",
               None, ["partiella-derivator"], "s. 7, under (a)"),
             S("b", r"$\text{VL} = xw_x + yw_y = x \cdot zf_1 + y \cdot zf_2 = z(xf_1 + yf_2) = zw_z = \text{HL} \quad \text{v.s.v.}$",
               r"Visat: $xw_x + yw_y = xzf_1 + yzf_2 = z(xf_1 + yf_2) = zw_z$.", None, ["visa"], "s. 7, under (b)")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln för w = f(u, v) med u = xz, v = yz.")]},
}

P["M0055M_2026-03-12_u3"] = {
    "titel": "Största och minsta värde på triangel",
    "kort": "Största/minsta värde på område (triangel)",
    "svar": [S(None, r"$f_{\max} = 4$ antas i $(-2, 1)$ och $(0, 3)$. $f_{\min} = 0$ antas i $(2, 1)$ och $(-2, 5)$.",
               r"Största värdet $4$ antas i $(-2, 1)$ och $(0, 3)$; minsta värdet $0$ antas i $(2, 1)$ och $(-2, 5)$.",
               "[4, 0]", ["heltal", "punkter"], "s. 7, sista raderna (Svar)")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i tre delar.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-2.5, 2.5], "y": [-0.5, 5.5]}, skalstreck="Inga skalstreck eller siffror."),
            [O("omrade", "Triangeln T, fylld.", koord=[[-2, 1], [2, 1], [-2, 5]], exakt="exakt-ur-texten", stil="ljusblå fyllning, svart kontur"),
             O("punkt", "Triangelns tre hörn markerade med svarta prickar.", koord=[[-2, 1], [2, 1], [-2, 5]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("T", "i triangeln, till vänster om y-axeln"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["rätvinklig triangel med lodrät sida till vänster om y-axeln och vågrät sida ovanför x-axeln", "y-axeln går genom triangeln"],
            ["hörnens koordinater och hypotenusan x + y = 3 (ur uppgiftstexten, står inte i figuren)"], [],
            "tenta260312_losn.pdf s. 2, sidan som bild (110 dpi), 2026-12-18"),
            besk=r"Den skuggade triangeln $T$: en rätvinklig triangel med lodrät sida till vänster om $y$-axeln, vågrät sida ovanför $x$-axeln och hypotenusa som går ned åt höger och korsar $y$-axeln. Figuren har inga koordinater; enligt texten är hörnen $(-2, 1)$, $(2, 1)$ och $(-2, 5)$."),
        F("l1", R("skiss", dict(AX2, intervall={"x": [-2.5, 2.5], "y": [0, 5.5]}, skalstreck="Skalstreck på x-axeln."),
            [O("omrade", "Triangeln T, skrafferad.", koord=[[-2, 1], [2, 1], [-2, 5]], exakt="exakt-i-figuren", stil="blå skraffering"),
             O("punkt", "Den kritiska punkten inuti triangeln.", koord=[-1, 2], exakt="exakt-i-figuren", stil="prick")],
            [("(-2,5)", "övre vänstra hörnet"), ("(-2,1)", "nedre vänstra hörnet"), ("(2,1)", "nedre högra hörnet"), ("(-1,2)", "vid den inre punkten"), ("C₁", "under nederkanten"), ("C₂: y = 3−x", "vid hypotenusan"), ("C₃", "till vänster, med pil mot vänsterkanten"), ("T", "vid hypotenusan"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["triangel med hörnkoordinater utskrivna", "randen märkt C₁, C₂, C₃"], [], [], KOLL_M55)),
        F("l2", R("skiss", None,
            [O("kurva", "g₁: fallande sträcka med prickar i ändarna.", stil="blå"),
             O("kurva", "g₂: nedåtvänd båge med prickar i ändarna.", stil="blå"),
             O("kurva", "g₃: fallande sträcka med prickar i ändarna.", stil="blå")],
            [], ["tre små grafskisser i högermarginalen, en vid varje randdel"], ["att skisserna visar g₁, g₂ och g₃ (placeringen bredvid respektive rad)"], [], KOLL_M55)),
    ],
}

P["M0055M_2026-03-12_u4"] = {
    "titel": "Area och dubbelintegral med byte av integrationsordning",
    "kort": r"Area + dubbelintegral av $e^{y^3}$ (integrera x först)",
    "svar": [S("a", r"$\underline{\frac{4}{3}} \text{ a.e.}$",
               r"Arean är $\dfrac{4}{3}$ a.e. Området begränsas av $y = \sqrt{x}/2$, $y = 1$ och $y$-axeln ($0 \le x \le 4$).",
               "4/3", ["rationellt"], "s. 8, under (a)"),
             S("b", r"$\underline{\underline{\frac{4(e - 1)}{3}}}$", r"$\dfrac{4(e - 1)}{3}$", "4*(E - 1)/3", ["uttryck-e"], "s. 8, sista raden under (b)")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererade dubbelintegraler; området beskrivs i båda ordningarna och x integreras först i (b).")]},
    "figurer": [F("l1", R("skiss", dict(AX2, intervall={"x": [0, 4.5], "y": [0, 1.3]}, skalstreck="Skalstreck på x-axeln; 4 utskrivet. 1 på y-axeln."),
        [O("kurva", "Kurvan y = √x/2 från origo till (4, 1).", r"$y = \frac{\sqrt{x}}{2}$", exakt="exakt-i-figuren", stil="blå"),
         O("linje", "Linjen y = 1.", r"$y = 1$", exakt="exakt-i-figuren", stil="blå"),
         O("omrade", "Området D mellan kurvan, linjen och y-axeln.", exakt="exakt-ur-texten", stil="skrafferat"),
         O("punkt", "Skärningspunkten (4, 1).", koord=[4, 1], exakt="exakt-i-figuren", stil="prick")],
        [("D", "ovanför området"), ("y = √x/2", "vid kurvan, uppe till höger"), ("y = 1", "vid linjen"), ("(4,1)", "vid skärningspunkten"), ("1", "y-axeln"), ("4", "x-axeln"), ("x", "x-axeln")],
        ["skrafferat område mellan en växande kurva och en vågrät linje"], [], [], KOLL_M55))],
}

P["M0055M_2026-03-12_u5"] = {
    "titel": "Gränser och volym för en kropp i rummet",
    "kort": "Trippelintegral: gränser för y + volym",
    "svar": [S("a", r"$-1 \le y \le 1$", r"Största värdet är $y = 1$ och minsta värdet $y = -1$ (alltså $-1 \le y \le 1$).",
               "[1, -1]", ["heltal", "intervall"], "s. 8, Svar under (a)"),
             S("b", r"$\underline{\frac{32}{15}} \text{ v.e.}$", r"$\dfrac{32}{15}$ v.e.", "32/15", ["rationellt"], "s. 9, första raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Trippelintegral: gränserna i y bestäms ur olikheterna och volymen räknas som itererad integral.")]},
}

P["M0055M_2026-03-12_u6"] = {
    "titel": "Kurvintegraler längs en parameterkurva, direkt och med potential",
    "kort": "Kurvintegral: orientering, direkt beräkning, potential",
    "uppgift": {"avslutning_fran": "> **[Anm. vid konvertering]** Originalet har två"},
    "svar": [S("a", r"Kurvan genomlöps från $(2, 2)$, startpunkt, till $(4, 0)$ slutpunkt.",
               r"Startpunkt $(2, 2)$ ($t = -1$), slutpunkt $(4, 0)$ ($t = 1$). Kurvan går från $(2, 2)$ ned genom självskärningen i $\left(\tfrac94, \tfrac34\right)$, genom origo, upp runt öglan i andra kvadranten och sedan ut till $(4, 0)$.",
               "[[2, 2], [4, 0]]", ["punkter"], "s. 9, Svar under (a)"),
             S("b", r"$\underline{-\frac{56}{5}}$", r"$-\dfrac{56}{5}$", "-56/5", ["rationellt"], "s. 9, under (b)"),
             S("c", r"$\underline{4\ln 2 - 2\ln(1 + e^2)}$", r"$4\ln 2 - 2\ln(1 + e^2)$", "4*log(2) - 2*log(1 + exp(2))",
               ["uttryck-ln", "uttryck-e"], "s. 10, första raden")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", ["b", "c"], "Kurvintegraler av vektorfält längs en parametriserad kurva."),
                                   KAP("16.2", "ocksa", ["c"], "Fältet i (c) har potentialen x ln(1 + e^y), så integralen är slutvärde minus startvärde."),
                                   KAP("8.2", "ocksa", ["a"], "Start- och slutpunkt och genomloppsriktning för en plan parameterkurva.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-1, 4.5], "y": [-1.0, 4.0]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "Kurvan C, ritad i sin helhet.", r"$x = 4t^3 + 3t^2 - 3t,\ y = -4t^3 + t^2 + 3t,\ -1 \le t \le 1$", exakt="exakt-ur-texten", stil="röd, heldragen",
               orient="ingen riktning utritad"),
             O("punkt", "Ändpunkter markerade med röda prickar.", koord=[[2, 2], [4, 0]], exakt="exakt-ur-texten", stil="röda prickar"),
             O("punkt", "Självskärning (ingen markering i figuren).", koord=[2.25, 0.75], exakt="exakt-ur-texten", stil="–"),
             O("punkt", "Kurvan går genom origo (t = 0).", koord=[0, 0], exakt="exakt-ur-texten"),
             O("ovrigt", "Öglans vänstra ytterpunkt ungefär (−0,52; 0,91) (t ≈ 0,31); kurvans högsta punkt på öglan ungefär (0,10; 1,30) (t ≈ 0,59); lägsta punkt ungefär (1,51; −0,79) (t ≈ −0,42).", exakt="exakt-ur-texten")],
            [("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["röd kurva med två markerade ändpunkter, en ögla som går genom origo och en självskärning till höger om y-axeln", "inga riktningspilar"],
            ["ändpunkternas och självskärningens koordinater, punkterna på öglan (räknade ur parametriseringen)",
             "mätning i bilden bekräftar självskärningen vid ungefär (2,25; 0,74) med skalan från ändpunkten (4, 0)",
             "öglan är kurvdelen −√3/2 ≤ t ≤ √3/2 mellan de två passagerna genom självskärningen; origo (t = 0) ligger på öglan"],
            [], "tenta260312_losn.pdf s. 4, sidan som bild (110 dpi), 2026-12-18; tredje jämförelsen (fas 6, 150 dpi) 2026-12-19: axlarnas utsträckning mätt till x ≈ −1,0…4,5 och y ≈ −1,0…4,0 (skala 105 px per enhet)"),
          besk=r"Röd kurva $C$ i $xy$-planet **utan riktningspilar**, med två ändpunkter markerade: $(2, 2)$ och $(4, 0)$ på $x$-axeln. Kurvan bildar en ögla som går genom origo (och genom andra och fjärde kvadranten) och korsar sig själv i $\left(\tfrac94, \tfrac34\right)$ till höger om $y$-axeln. Figuren har inga koordinater; de följer av parametriseringen.",
          kritisk=True),
        F("l1", R("skiss", dict(AX2, skalstreck="Inga siffror utöver ändpunkternas koordinater."),
            [O("kurva", "Kurvan C med en ögla som går genom origo.", stil="röd", orient="från (2, 2) nedåt genom korsningen, genom origo, uppåt på öglans vänstra sida och sedan ut till (4, 0); tre pilar"),
             O("punkt", "Ändpunkterna.", koord=[[2, 2], [4, 0]], exakt="exakt-i-figuren", stil="röda prickar")],
            [("(2,2)", "vid övre ändpunkten, röd"), ("(4,0)", "vid ändpunkten på x-axeln, röd"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["riktningspilar: nedåt på delen från (2, 2), uppåt på öglans vänstra sida, mot (4, 0) på sista delen"], [], [], KOLL_M55),
          kritisk=True),
    ],
}

P["M0055M_2026-03-12_u7"] = {
    "titel": "Flöde genom en tältduk (parametriserad yta)",
    "kort": "Parametriserad yta: orienterat ytelement + flöde (berättelse)",
    "svar": [S("a", r"$\underline{\begin{pmatrix} 3se^{-s}\cos t \\ 3se^{-s}\sin t \\ s \end{pmatrix} ds\, dt}$",
               r"$\hat{\mathbf{N}}\,dS = \left(3se^{-s}\cos t,\ 3se^{-s}\sin t,\ s\right)\,ds\,dt$ (plustecken, eftersom $z$-komponenten $s \ge 0$).",
               "[3*s*exp(-s)*cos(t), 3*s*exp(-s)*sin(t), s]", ["vektor", "uttryck-e"], "s. 10, under (a), understruket"),
             S("b", r"$\underline{\underline{6\pi\left( 1 - \frac{2}{e} \right)}}$", r"$6\pi\left(1 - \dfrac{2}{e}\right)$", "6*pi*(1 - 2*exp(-1))",
               ["pi-multipel", "uttryck-e"], "s. 10, sista raden")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Orienterat ytelement N̂ dS och flöde genom en parametriserad yta."),
                                   KAP("16.5", "ocksa", ["a"], "Ytelementet fås ur kryssprodukten av de partiella derivatorna av parametriseringen.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Från sidan, något ovanifrån."},
            [O("yta", "Rotationssymmetrisk yta med spets högst upp (s = 0, z = 3) och inåtsvängda sidor ned till en cirkulär kant (s = 1, z = 3/e).", r"$x = s\cos t,\ y = s\sin t,\ z = 3e^{-s}$", exakt="exakt-ur-texten", stil="blå, skuggad 3D-rendering, ljusare mot den nedre delen"),
             O("kurva", "Nederkanten, en cirkel sedd i perspektiv.", stil="svart, streckad")],
            [], ["blå tältformad yta med spets upptill", "streckad nederkant"],
            ["spetsens och kantens höjd (ur parametriseringen)"], [], "tenta260312_losn.pdf s. 5, sidan som bild (110 dpi), 2026-12-18")),
        F("l1", R("skiss", None,
            [O("ovrigt", "Tecknet (±) inringat med röd streckad ring.", stil="röd, streckad"),
             O("ovrigt", "Tredje komponenten s inringad med röd streckad ring och en pil till texten \"≥ 0\".", stil="röd, streckad")],
            [("≥ 0", "under den inringade komponenten s")], ["röda streckade markeringar i uträkningen av N̂ dS"], [], [], KOLL_M55)),
    ],
}

for uid, patch in P.items():
    p = DB / f"{uid}.json"
    gammal = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {"_kommentar": "Manuellt ifyllda fält (fas 4). Läggs ovanpå den importerade posten av verktyg/importera.py."}
    gammal.update(patch)
    gammal["_kommentar"] = "Manuellt ifyllda fält (fas 4, pilot 2026-12-18). Läggs ovanpå den importerade posten av verktyg/importera.py."
    p.write_text(json.dumps(gammal, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("skrev", p.name)
