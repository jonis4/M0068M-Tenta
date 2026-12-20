"""Fas 4: M0068M problemseminarium 1 (u1–u12). Svaren står i lösningstexten (PS1_svar.pdf s. 1–3).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18). Figurerna saknas i konverteringen; de läggs till sist i filen (beslut F1)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

P = {}

P["M0068M_seminarie_PS1_u1"] = {
    "titel": "Tangentvektor till en parametriserad kurva i planet",
    "kort": "Tangentvektor r′(t) i en given punkt",
    "svar": [S(None, r"$\mathbf{r}'(t) = (3t^2 - 4)\,\mathbf{i} + 2t\,\mathbf{j} \implies \mathbf{v} = \mathbf{r}'(-1) = -\mathbf{i} - 2\mathbf{j}$",
               r"Punkten svarar mot $t = -1$, så $\mathbf{v} = \mathbf{r}'(-1) = (-1, -2)$ (eller varje nollskild multipel).", "[-1, -2]", ["vektor"], "s. 1, uppgift 1")],
    "klassificering": {"kapitel": [KAP("12.1", "huvud", [], "Kurvan som vektorvärd funktion; tangentvektorn är r′(t) i rätt parametervärde.")]},
}

P["M0068M_seminarie_PS1_u2"] = {
    "titel": "Parametrisering av en ellips",
    "kort": "Parametrisera ellips",
    "svar": [S(None, r"$x = \dfrac{1 + \sqrt{3}\cos t}{2}$" + "\n\n" + r"$y = \dfrac{1}{\sqrt{2}} \sin t$",
               r"Till exempel $x = \dfrac{1 + \sqrt3\cos t}{2}$, $y = \dfrac{\sin t}{\sqrt2}$, $0 \le t < 2\pi$ (andra parametriseringar av samma ellips duger).",
               "[(1 + sqrt(3)*cos(t))/2, sin(t)/sqrt(2)]", ["parametrisering"], "s. 1, uppgift 2")],
    "klassificering": {"kapitel": [KAP("8.2", "huvud", [], "Parametrisering av en plan kurva (ellipsen skriven på standardform); beslut F4 2026-12-19: 8.2, inte 12.3, eftersom kurvan ligger i planet.")]},
}

P["M0068M_seminarie_PS1_u3"] = {
    "titel": "Normalvektor och tangentvektor till en nivåkurva",
    "kort": "Normal + tangentvektor till nivåkurva",
    "svar": [S(None, r"Normalvektor $\mathbf{n} = -5\,\mathbf{i} + \mathbf{j}$. En tangentvektor ska uppfylla $\mathbf{n} \cdot \mathbf{v} = 0$, t ex $\mathbf{v} = \mathbf{i} + 5\,\mathbf{j}$ eller $\mathbf{v} = -\mathbf{i} - 5\,\mathbf{j}$.",
               r"$\mathbf{n} = \nabla f(-1, 1) = (-5, 1)$ och $\mathbf{v} = (1, 5)$ (eller nollskilda multipler).", "[[-5, 1], [1, 5]]", ["vektor"], "s. 1, uppgift 3, sista meningen")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten är normal till nivåkurvan; tangentvektorn är vinkelrät mot den.")]},
}

P["M0068M_seminarie_PS1_u4"] = {
    "titel": "Tangentplan till en implicit given yta",
    "kort": "Tangentplan via gradient",
    "svar": [S(None, r"$-4x + 3y + 6z = 5$", r"$-4x + 3y + 6z = 5$", "Eq(-4*x + 3*y + 6*z, 5)", ["planekvation"], "s. 1, uppgift 4, sista ledet")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten ger normalen till nivåytan och därmed tangentplanet.")]},
}

P["M0068M_seminarie_PS1_u5"] = {
    "titel": "Tangentvektor till skärningskurvan mellan en sfär och en sadelyta",
    "kort": "Tangentvektor till skärningskurva (kryssprodukt)",
    "svar": [S(None, r"Således $\mathbf{v} = \mathbf{i} + \mathbf{j} + 4\,\mathbf{k}$.", r"$\mathbf{v} = (1, 1, 4)$ (eller varje nollskild multipel)", "[1, 1, 4]", ["vektor"], "s. 1, uppgift 5, sista meningen")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienterna är normaler till de två ytorna; deras kryssprodukt är tangent till skärningskurvan."),
                                   KAP("12.3", "ocksa", [], "Tangentvektor till en skärningskurva mellan två ytor.")]},
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"Lösningen skriver $g(x, y) = z - x^2 + y^2$, men funktionen beror på tre variabler, $g(x, y, z)$. Uträkningen använder rätt gradient $(-2x, 2y, 1)$; svaret påverkas inte."}],
}

P["M0068M_seminarie_PS1_u6"] = {
    "titel": "För vilket C är ett plan tangentplan till en sadelyta?",
    "kort": "Bestäm konstanten så att planet tangerar ytan",
    "svar": [S(None, r"Insättning i planets ekvation ger $C = 5$.", r"$C = 5$ (planet tangerar ytan i $(3, 2, 5)$)", "5", ["heltal"], "s. 2, uppgift 6, sista meningen")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Ytans normal (gradienten) ska vara parallell med planets normal.")]},
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": r"Lösningen skriver $f(x, y) = z - x^2 + y^2$ men sedan $\nabla f(x, y, z)$; funktionen beror på tre variabler. Svaret påverkas inte."}],
}

P["M0068M_seminarie_PS1_u7"] = {
    "titel": "Riktningar för snabbast ökning, minskning och konstant temperatur",
    "kort": "Gradientens riktning, minus gradienten, ortogonal riktning",
    "svar": [S("a", r"$\mathbf{v} = 4\,\mathbf{i} - \mathbf{j}$", r"$\mathbf{v} = (4, -1)$", "[4, -1]", ["vektor"], "s. 2, uppgift 7 (a)"),
             S("b", r"$\mathbf{v} = -4\,\mathbf{i} + \mathbf{j}$", r"$\mathbf{v} = (-4, 1)$", "[-4, 1]", ["vektor"], "s. 2, uppgift 7 (b)"),
             S("c", r"t ex $\mathbf{v} = \mathbf{i} + 4\,\mathbf{j}$ eller $\mathbf{v} = -\mathbf{i} - 4\,\mathbf{j}$.", r"$\mathbf{v} = (1, 4)$ eller $\mathbf{v} = (-1, -4)$", "[1, 4]", ["vektor"], "s. 2, uppgift 7 (c)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradienten ger riktningen för snabbast ökning; vinkelrätt mot den är riktningsderivatan noll.")]},
}

P["M0068M_seminarie_PS1_u8"] = {
    "titel": "Riktningsderivata för en rationell funktion",
    "kort": "Riktningsderivata (normera riktningen)",
    "svar": [S(None, r"$D_{\hat{\mathbf{v}}} f(1, 1) = \nabla f(1, 1) \cdot \hat{\mathbf{v}} = \frac{1}{\sqrt{2}}$", r"$\dfrac{1}{\sqrt2} = \dfrac{\sqrt2}{2}$", "1/sqrt(2)", ["rotuttryck"], "s. 2, uppgift 8, sista ledet")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Riktningsderivata som skalärprodukt mellan gradienten och den normerade riktningen.")]},
}

P["M0068M_seminarie_PS1_u9"] = {
    "titel": "Gradienten ur två riktningsderivator",
    "kort": "Bestäm gradienten ur två riktningsderivator",
    "svar": [S(None, r"Alltså $\nabla f(a, b) = 7\,\mathbf{i} - \mathbf{j}$.", r"$\nabla f(a, b) = (7, -1)$", "[7, -1]", ["vektor"], "s. 2, uppgift 9, sista meningen")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Riktningsderivatan är gradienten skalärt med enhetsvektorn; två riktningar ger ett linjärt ekvationssystem.")]},
}

P["M0068M_seminarie_PS1_u10"] = {
    "titel": "Kedjeregeln i polära koordinater",
    "kort": "Kedjeregeln: z_θ och z_r",
    "svar": [S(None, r"$f_x(-r\sin\theta) + f_y\, r\cos\theta = -y f_x + x f_y$" + "\n\n" + r"$f_x\cos\theta + f_y\sin\theta = \frac{x f_x + y f_y}{\sqrt{x^2 + y^2}}$",
               r"$\dfrac{\partial z}{\partial \theta} = -r\sin\theta\, f_x + r\cos\theta\, f_y = -y f_x + x f_y$ och $\dfrac{\partial z}{\partial r} = \cos\theta\, f_x + \sin\theta\, f_y = \dfrac{x f_x + y f_y}{\sqrt{x^2 + y^2}}$",
               None, ["partiella-derivator"], "s. 2, uppgift 10")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln vid byte till polära koordinater.")]},
}

P["M0068M_seminarie_PS1_u11"] = {
    "titel": "Kedjeregeln för en sammansättning i flera led",
    "kort": "Kedjeregeln: g′(x) för nästlad sammansättning",
    "svar": [S(None, r"$f_1 + y' f_2 + (u_1 + y' u_2) f_3$", r"$g'(x) = f_1 + y' f_2 + (u_1 + y' u_2) f_3$, där $u_1 = \partial u/\partial x$ och $u_2 = \partial u/\partial y$", None, ["partiella-derivator"], "s. 3, uppgift 11, sista raden")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln med beroenden i flera led.")]},
}

P["M0068M_seminarie_PS1_u12"] = {
    "titel": r"Blandad andraderivata av $g(x, y) = f(2x + 3y, xy)$",
    "kort": "Kedjeregeln: blandad andraderivata g_xy",
    "svar": [S(None, r"$f_1 + 6f_{11} + (2x + 3y)f_{12} + xy f_{22}$", r"$g_{xy} = f_2 + 6f_{11} + (2x + 3y)f_{12} + xy f_{22}$", None, ["partiella-derivator"], "s. 3, uppgift 12, sista raden",
               status="avviker", av=["AV-15"])],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", [], "Kedjeregeln för en sammansatt funktion av två variabler."),
                                   KAP("13.4", "ocksa", [], "Blandad andraderivata; de blandade derivatorna f₁₂ och f₂₁ slås ihop.")]},
}

# Fas 6 (2026-12-19), steg 5 och figurer_pdf.py: konverteringen av PS1 saknar figurerna (docstringen ovan stämmer inte).
# Beslut F1 (2026-12-19): figurerna läggs in i figurer[] med ankare = null (ingen figurrad i texten) och beskrivs
# direkt mot pdf-sidan. Anmärkningen talar om att de saknas i konverteringen.
KOLL1 = "PS1.pdf s. {}, sidan som bild (110 dpi) och figuren i 250 dpi, 2026-12-19"


def FT(id_, sida, besk, rek):
    """Figur som finns i pdf:en men saknas i konverteringen (ankare null)."""
    return dict(F(id_, rek, besk), plats="uppgift", ankare=None, kalla={"dokument": "PS1", "sidor": sida})


def ANM(sida, fid):
    return {"typ": "ovrigt", "avvikelse": None, "synlig": False,
            "text_md": f"Fas 6 (2026-12-19): pdf:en (PS1 s. {sida}) har en figur som konverteringen saknar. Den är beskriven i figurer[] ({fid}, utan figurrad i texten). Figuren behövs inte för att lösa uppgiften."}


P["M0068M_seminarie_PS1_u1"]["anmarkningar"] = [ANM(1, "u1")]
P["M0068M_seminarie_PS1_u1"]["figurer"] = [FT("u1", "1",
    r"Kurvan $C$ (blå) utan koordinataxlar, ritad för ungefär $-2{,}5 \le t \le 2{,}5$. Den kommer in uppifrån vänster, korsar sig själv i $(0, 4)$ och bildar under korsningen en ögla som går genom $P = (3, 1)$ på högra sidan och genom origo längst ned, och går sedan ut uppåt höger. Svarta pilar från prickar på kurvan är tangentvektorer $\mathbf{r}'(t)$ (förkortade); de visar riktningen för växande $t$, så att öglan genomlöps medurs. Från korsningen går två pilar, en snett nedåt höger ($t = -2$) och en snett uppåt höger ($t = 2$).",
    R("2d", {"axlar": [], "axlar_syns": False, "intervall": {"x": [-5.8, 5.8], "y": [0, 6.3]}, "skalstreck": "Inga axlar, skalstreck eller siffror."},
      [O("kurva", "Kurvan C, ritad för ungefär −2,5 ≤ t ≤ 2,5, med en prick i varje ände.", r"$x = t^3 - 4t,\ y = t^2$", exakt="exakt-ur-texten", stil="Heldragen, blå.",
         orient="Pilarna visar växande t: in uppifrån vänster, ned genom korsningen, öglan medurs (nedåt till höger, åt vänster längst ned, uppåt till vänster), upp genom korsningen och ut uppåt höger."),
       O("punkt", "Korsningspunkten, där kurvan skär sig själv ovanför öglan.", koord=[0, 4], exakt="ungefarlig", stil="Svart prick."),
       O("vektor", "Tangentvektorer r′(t) i t = −2,5, −2, −1,5, −1, −0,5, 0, 0,5, 1, 1,5 och 2, var och en från en prick på kurvan. Längden är ungefär 0,22·|r′(t)| (uppmätt).", exakt="ungefarlig", stil="Svarta pilar med öppna pilspetsar; prick vid foten.", orient="Längs växande t."),
       O("punkt", "Punkten P på öglans högra sida.", koord=[3, 1], exakt="exakt-i-figuren", stil="Svart prick med etikett."),
       O("stracka", "Kort svart streck vid den övre högra ändpunkten, snett uppåt höger.", exakt="ungefarlig", stil="Svart, ingen synlig pilspets.")],
      [(r"$P = (3, 1)$", "till höger om punkten på öglans högra sida")],
      ["Kurvan korsar sig själv en gång, ovanför öglan.", "Från korsningspunkten går två pilar: en snett nedåt höger och en snett uppåt höger.",
       "Pilarna på öglan pekar nedåt på högra sidan, åt vänster längst ned och uppåt på vänstra sidan.",
       "Pilen vid ändpunkten uppe till vänster pekar snett nedåt höger, längs kurvan.", "P = (3, 1) är markerad med prick och etikett.", "Inga koordinataxlar."],
      ["Korsningen är (0, 4), där t = −2 och t = 2.", "P = (3, 1) svarar mot t = −1, och r′(−1) = (−1, −2), alltså nedåt och lite åt vänster, som pilen vid P.",
       "Prickarnas lägen stämmer med t = −2,5, −2, …, 2 i steg om 0,5 (uppmätt mot P och korsningen; t.ex. pilen vid t = 0 är 49 px lång, 0,22·4 enheter ger 50 px).",
       "Öglan genomlöps för −2 ≤ t ≤ 2 och går genom origo vid t = 0.", "Ändpunkterna ligger vid ungefär t = ±2,5, alltså (±5,8; 6,3)."],
      ["Det korta strecket vid den övre högra ändpunkten har ingen synlig pilspets; troligen är det tangentvektorn i t = 2,5, avklippt vid figurens kant."],
      KOLL1.format(1)))]

P["M0068M_seminarie_PS1_u2"]["anmarkningar"] = [ANM(1, "u1")]
P["M0068M_seminarie_PS1_u2"]["figurer"] = [FT("u1", "1",
    r"Ellipsen $(2x - 1)^2 + 6y^2 = 3$ (blå) i ett $xy$-koordinatsystem med pilspetsar på axlarna och utan skalstreck. Medelpunkten är $\left(\tfrac12, 0\right)$ på $x$-axeln, halvaxlarna är $\tfrac{\sqrt3}{2}$ i $x$-led och $\tfrac{1}{\sqrt2}$ i $y$-led, så ellipsen är bredare än hög. $y$-axeln skär den nära dess vänstra kant, i $y = \pm\tfrac{1}{\sqrt3}$.",
    R("2d", AX("x", "y", intervall={"x": [-0.8, 1.6], "y": [-1.0, 1.3]}, skalstreck="Inga skalstreck eller siffror."),
      [O("kurva", "Ellipsen.", r"$(2x - 1)^2 + 6y^2 = 3$", exakt="exakt-ur-texten", stil="Heldragen, blå.")],
      [("$x$", "under x-axelns pilspets, till höger"), ("$y$", "till vänster om y-axelns pilspets, upptill")],
      ["Ellipsen är bredare än hög.", "Medelpunkten ligger på x-axeln, till höger om y-axeln.", "y-axeln skär ellipsen nära dess vänstra kant.", "Axlarna har pilspetsar; inga skalstreck."],
      ["Medelpunkt (1/2, 0), halvaxlar √3/2 ≈ 0,87 och 1/√2 ≈ 0,71 (ur ekvationen; stämmer med bilden, 186 px per enhet).",
       "Skärning med x-axeln i x = (1 ± √3)/2 ≈ −0,37 och 1,37, med y-axeln i y = ±1/√3 ≈ ±0,58."],
      [], KOLL1.format(1)))]

P["M0068M_seminarie_PS1_u5"]["anmarkningar"] = P["M0068M_seminarie_PS1_u5"]["anmarkningar"] + [ANM(2, "u1")]
P["M0068M_seminarie_PS1_u5"]["figurer"] = [FT("u1", "2",
    r"3D-bild utan axlar: sfären $x^2 + y^2 + z^2 = 2$ (blå) och sadelytan $z = x^2 - y^2$ (grå, halvgenomskinlig), som sticker ut utanför sfären åt vänster och höger. Skärningskurvan $C$ är ritad i rött: en sluten kurva som går högt upp till vänster och till höger och lågt ned mellan dem, delvis skymd. Punkten $P$ är inte markerad.",
    R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan och något ovanifrån; sadelytans två höga flikar syns till vänster och höger. Axlarnas riktningar går inte att avgöra."},
      [O("yta", "Sfären.", r"$x^2 + y^2 + z^2 = 2$", exakt="exakt-ur-texten", stil="Blå, ogenomskinlig."),
       O("yta", "Sadelytan.", r"$z = x^2 - y^2$", exakt="exakt-ur-texten", stil="Grå, halvgenomskinlig; sfären syns genom den."),
       O("kurva", "Skärningskurvan C.", r"$x^2 + y^2 + z^2 = 2,\ z = x^2 - y^2$", exakt="exakt-ur-texten", stil="Heldragen, röd; inga pilar.")],
      [],
      ["Den röda kurvan är sluten och går högt upp till vänster och till höger och lågt ned mellan dem; en del skyms av ytorna.",
       "Sadelytan sticker ut utanför sfären åt vänster och höger.", "Inga axlar, etiketter eller markerade punkter."],
      ["Sfärens radie är √2.", "Kurvans högsta punkter har y = 0 och z = 1, de lägsta x = 0 och z = −1.",
       "P = (1, −1, 0) ligger på kurvan (1 + 1 + 0 = 2 och 0 = 1 − 1) men är inte markerad."],
      ["Axlarnas riktningar i bilden går inte att avgöra, eftersom axlar saknas."],
      KOLL1.format(2)))]

skriv(P, "M0068M problemseminarium 1, 2026-12-18")
