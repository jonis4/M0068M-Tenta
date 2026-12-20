"""Fas 4: M0068M problemseminarium 2 (u1–u12). Svaren står i lösningstexten (PS2_svar.pdf s. 1–6).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (80 dpi, detaljer i 150–220 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "PS2.pdf s. {}, sidan som bild ({} dpi), 2026-12-18"
P = {}

P["M0068M_seminarie_PS2_u1"] = {
    "titel": r"Taylorpolynom av ordning ett för $\arctan(y/x)$",
    "kort": "Taylorpolynom av ordning ett",
    "svar": [S(None, r"$\frac{\pi}{3} + \frac{y - \sqrt{3}x}{4}$", r"$p(x, y) = \dfrac{\pi}{3} - \dfrac{\sqrt3}{4}(x - 1) + \dfrac14(y - \sqrt3) = \dfrac{\pi}{3} + \dfrac{y - \sqrt3\,x}{4}$",
               "pi/3 - sqrt(3)*(x - 1)/4 + (y - sqrt(3))/4", ["polynom"], "s. 1, uppgift 1, sista ledet")],
    "klassificering": {"kapitel": [KAP("13.9", "huvud", [], "Taylorpolynom av ordning ett kring en punkt.")]},
}

P["M0068M_seminarie_PS2_u2"] = {
    "titel": "Taylorpolynom av ordning två för en funktion med logaritm",
    "kort": "Taylorpolynom av ordning två",
    "svar": [S(None, r"$-\frac{5}{4} + \frac{(x + 1/2)^2}{2} - (x + 1/2)(y - 3/2) - \frac{(y - 3/2)^2}{2}$",
               r"$p(x, y) = -\tfrac54 + \tfrac12\left(h^2 - 2hk - k^2\right)$ med $h = x + \tfrac12$, $k = y - \tfrac32$",
               "-Rational(5, 4) + ((x + Rational(1, 2))**2 - 2*(x + Rational(1, 2))*(y - Rational(3, 2)) - (y - Rational(3, 2))**2)/2", ["polynom"], "s. 1, uppgift 2, sista ledet")],
    "klassificering": {"kapitel": [KAP("13.9", "huvud", [], "Taylorpolynom av ordning två kring en punkt.")]},
}

P["M0068M_seminarie_PS2_u3"] = {
    "titel": r"Kritiska punkter till $4xy - 2y^2 - x^4$",
    "kort": "Kritiska punkter + klassificering (hessian)",
    "svar": [S(None, r"Kritiska punkter: $(0, 0)$, $(1, 1)$ och $(-1, -1)$." + "\n\n" + r"$(0, 0) \text{ sadelpunkt!}$" + "\n\n" + r"$(\pm 1, \pm 1) \text{ lok. max.!}$",
               r"$(0, 0)$ är en sadelpunkt; $(1, 1)$ och $(-1, -1)$ är lokala maximipunkter.", None, ["punkter-med-typ"], "s. 2, uppgift 3")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med hessianen (kvadratisk form).")]},
}

P["M0068M_seminarie_PS2_u4"] = {
    "titel": "Kritisk punkt och dess typ för en funktion med logaritm",
    "kort": "Kritisk punkt + klassificering",
    "svar": [S(None, r"$(-1/2, 3/2)$ sadelpunkt.", r"$\left(-\tfrac12, \tfrac32\right)$ är den enda kritiska punkten, och den är en sadelpunkt.", None, ["punkter-med-typ"], "s. 2, uppgift 4, Svar")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med hessianen (kvadratisk form).")]},
}

P["M0068M_seminarie_PS2_u5"] = {
    "titel": "Kritiska punkter klassificerade med hjälp av nivåkurvor",
    "kort": "Kritiska punkter + klassificering ur nivåkurvor",
    "svar": [S(None, r"$\left(0,\ \frac{1}{2\sqrt{2}}\right)$ sadelpunkt," + "\n\n" + r"$\left(0,\ -\frac{1}{2\sqrt{2}}\right)$ lok. min.," + "\n\n" + r"$\left(\pm\frac{\sqrt{7}}{2\sqrt{2}},\ \frac{1}{8}\right)$ båda lok. max.",
               r"$\left(0, \tfrac{1}{2\sqrt2}\right)$ är en sadelpunkt, $\left(0, -\tfrac{1}{2\sqrt2}\right)$ en lokal minimipunkt och $\left(\pm\tfrac{\sqrt7}{2\sqrt2}, \tfrac18\right)$ två lokala maximipunkter.",
               None, ["punkter-med-typ"], "s. 2, uppgift 5, listan")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter; klassificeringen läses av ur nivåkurvorna.")]},
    "figurer": [
        F("u1", R("nivakurvor", dict(AX2, intervall={"x": [-2.5, 2.5], "y": [-1, 1]}, skalstreck="x: −2,5 till 2,5 i steg om 0,5; y: −1 till 1 i steg om 0,2; färgskalan: −0,2 till 0,3 i steg om 0,1."),
            [O("ovrigt", "Fylld konturplot med svarta nivåkurvor; bakgrunden (nära värdet 0) är ljust turkos.", stil="färgskala blå–turkos–gul–röd"),
             O("punkt", "Sadelpunkten, där nivåkurvorna korsar varandra i ett X mellan de två röda kullarna.", koord=[0, 0.3536], exakt="ungefarlig", stil="svart prick"),
             O("punkt", "Maximipunkterna, mitt i var sitt slutet mörkrött ovalt område.", koord=[[-0.9354, 0.125], [0.9354, 0.125]], exakt="ungefarlig", stil="svarta prickar"),
             O("punkt", "Minimipunkten, mitt i ett slutet mörkblått droppformat område.", koord=[0, -0.3536], exakt="ungefarlig", stil="svart prick"),
             O("omrade", "Ett ljusblått kilformat band som går från minimiområdet nedåt till underkanten y = −1 och vidgas nedåt.", stil="ljusblått"),
             O("ovrigt", "Färgskala till höger om plotten.", stil="stapel från mörkblått (nederst, ca −0,22) till mörkrött (överst, ca 0,37)")],
            [("0.3", "färgskalan"), ("0.2", "färgskalan"), ("0.1", "färgskalan"), ("0", "färgskalan"), ("-0.1", "färgskalan"), ("-0.2", "färgskalan")],
            ["konturplot med fyra markerade kritiska punkter", "axlar med skalstreck", "färgskala"],
            ["punkternas exakta koordinater (ur lösningen); mätningen i bilden stämmer: ca (0, 0,35), (±0,93, 0,13), (0, −0,35)"],
            ["Axlarna har skalstreck men inga axelnamn."], KOLL.format(2, "80 och 220")),
          besk=r"Nivåkurvor till $f$ i en fylld konturplot över $-2{,}5 \le x \le 2{,}5$, $-1 \le y \le 1$, med färgskala från blått (ungefär $-0{,}2$) till rött (ungefär $0{,}37$); långt från origo är värdet nära $0$ (ljust turkos). Fyra punkter är markerade: två i mitten av var sitt slutet mörkrött ovalt område, ungefär i $(\pm 0{,}93,\ 0{,}13)$ (maxima); en i mitten av ett slutet mörkblått droppformat område, ungefär i $(0, -0{,}35)$ (minimum); och en ungefär i $(0, 0{,}35)$ mellan de röda områdena, där nivåkurvorna korsar varandra i ett X (sadelpunkt). Under minimiområdet går ett ljusblått band ned till underkanten."),
    ],
}

P["M0068M_seminarie_PS2_u6"] = {
    "titel": "Högsta och lägsta temperatur på en cirkel",
    "kort": "Extremvärden på cirkel (parametrisering)",
    "svar": [S(None, r"$T_{\max} = 30\ [^\circ\mathrm{C}]$, $T_{\min} = 10\ [^\circ\mathrm{C}]$",
               r"Högsta temperaturen är $30\,{}^\circ\mathrm{C}$ (i $\pm(\sqrt2, \sqrt2)$) och lägsta $10\,{}^\circ\mathrm{C}$ (i $\pm(\sqrt2, -\sqrt2)$).", "[30, 10]", ["heltal", "enhet"], "s. 2, uppgift 6, sista meningen")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor (cirkeln)."),
                                   KAP("14.2", "ocksa", [], "Lösningen parametriserar cirkeln och söker extremvärden i en variabel, i stället för Lagranges metod.")]},
}

P["M0068M_seminarie_PS2_u7"] = {
    "titel": r"Största och minsta värde av $x^2 + 4y$ på en ellips",
    "kort": "Extremvärden på ellips (parametrisering)",
    "svar": [S(None, r"Största värdet är $f_{\max} = f(\pm 1, 3/2) = 7$. Minsta värdet är $f_{\min} = f(0, -\sqrt{3}) = -4\sqrt{3}$.",
               r"Största värdet $7$ antas i $(\pm 1, \tfrac32)$ och minsta värdet $-4\sqrt3$ i $(0, -\sqrt3)$.", "[7, -4*sqrt(3)]", ["rotuttryck", "punkter"], "s. 3, uppgift 7, sista meningarna")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor (ellipsen)."),
                                   KAP("14.2", "ocksa", [], "Lösningen parametriserar ellipsen och söker extremvärden i en variabel.")]},
}

P["M0068M_seminarie_PS2_u8"] = {
    "titel": r"Största och minsta värde av $y(1 - 3xy)$ på en triangel",
    "kort": "Max/min på triangel (randen i tre delar)",
    "svar": [S(None, r"Största värdet är $f_{\max} = f(1/3, 1/3) = 2/9$. Minsta värdet är $f_{\min} = f(1, 1) = -2$.",
               r"Största värdet är $f\left(\tfrac13, \tfrac13\right) = \tfrac29$ och minsta värdet är $f(1, 1) = -2$.", "[2/9, -2]", ["rationellt", "punkter"], "s. 3, uppgift 8, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inga kritiska punkter, randen i tre delar.")]},
}

P["M0068M_seminarie_PS2_u9"] = {
    "titel": "Största och minsta värde på området mellan en parabel och en linje",
    "kort": "Max/min på kompakt område (inre punkt + randen i två delar)",
    "svar": [S(None, r"Största värdet är $f_{\max} = f(-1/\sqrt{3}, 1) = (9 + 4\sqrt{3})/18$. Minsta värdet är $f_{\min} = f(1/3, 1/3) = -1/54$.",
               r"Största värdet är $f\left(-\tfrac{1}{\sqrt3}, 1\right) = \dfrac{9 + 4\sqrt3}{18}$ och minsta värdet är $f\left(\tfrac13, \tfrac13\right) = -\tfrac{1}{54}$.",
               "[(9 + 4*sqrt(3))/18, -1/54]", ["rotuttryck", "punkter"], "s. 4, uppgift 9, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i två delar.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck; skärningspunkterna markerade med prickar."),
            [O("kurva", "Parabeln y = x², som fortsätter ovanför linjen.", r"$y = x^2$", exakt="exakt-i-figuren", stil="svart"),
             O("linje", "Den vågräta linjen y = 1.", r"$y = 1$", exakt="exakt-i-figuren", stil="svart"),
             O("omrade", "Området U mellan parabeln och linjen.", r"$x^2 \le y \le 1$", exakt="exakt-ur-texten", stil="ljusblå fyllning"),
             O("punkt", "Skärningspunkterna (±1, 1).", koord=[[-1, 1], [1, 1]], exakt="exakt-ur-texten", stil="svarta prickar")],
            [("y = x²", "uppe till höger vid parabeln"), ("y = 1", "till höger om linjen"), ("U", "i området, till höger om y-axeln"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["blått område mellan parabeln och linjen y = 1", "två markerade skärningspunkter"],
            ["skärningspunkternas koordinater (ur texten)"], [], KOLL.format(3, "80 och 150")),
          besk=r"Ett koordinatsystem med parabeln $y = x^2$ och den vågräta linjen $y = 1$, båda utskrivna. Området $U$ mellan dem är blått; det har sin lägsta punkt i origo och är symmetriskt kring $y$-axeln. Skärningspunkterna $(\pm 1, 1)$ är markerade med prickar (utan koordinater)."),
    ],
}

P["M0068M_seminarie_PS2_u10"] = {
    "titel": r"Största och minsta värde av $x + 3y$ på en sned ellips (Lagrange)",
    "kort": "Lagrange: extremvärden på ellips",
    "svar": [S(None, r"Alltså $x = \pm 1/\sqrt{7} \implies y = \mp 3/\sqrt{7}$." + "\n\n" + r"$-\frac{8}{\sqrt{7}} \quad (\text{min.})$" + "\n\n" + r"$\frac{8}{\sqrt{7}} \quad (\text{max.})$",
               r"Största värdet $\dfrac{8}{\sqrt7}$ antas i $\left(-\tfrac{1}{\sqrt7}, \tfrac{3}{\sqrt7}\right)$ och minsta värdet $-\dfrac{8}{\sqrt7}$ i $\left(\tfrac{1}{\sqrt7}, -\tfrac{3}{\sqrt7}\right)$.",
               "[8/sqrt(7), -8/sqrt(7)]", ["rotuttryck", "punkter"], "s. 5, uppgift 10, sista formeln", status="avviker", av=["AV-17"])],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor med Lagranges metod.")]},
}

P["M0068M_seminarie_PS2_u11"] = {
    "titel": r"Största värdet av $x$ på Descartes blad (Lagrange)",
    "kort": "Lagrange: största x på en kurvslinga",
    "svar": [S(None, r"Alltså måste $y = 2^{1/3} \implies x = 2^{2/3}$, vilket även är målfunktionen.",
               r"Största värdet är $x = 2^{2/3}$, i punkten $\left(2^{2/3}, 2^{1/3}\right)$.", "2**Rational(2, 3)", ["rotuttryck"], "s. 5, uppgift 11, näst sista meningen")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärde under bivillkor med Lagranges metod; figuren avgör att punkten är ett maximum.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck."),
            [O("kurva", "Slingan av kurvan i första kvadranten, från origo och tillbaka: den övre bågen startar längs y-axeln, den undre längs x-axeln.", r"$x^3 - 3xy + y^3 = 0$", exakt="exakt-i-figuren", stil="svart"),
             O("linje", "Lodrät linje som tangerar slingan i dess högraste punkt.", r"$x = 2^{2/3}$", exakt="exakt-ur-texten", stil="streckad")],
            [("x³ − 3xy + y³ = 0", "ovanför slingan, med pil mot kurvan"), ("x", "x-axeln"), ("y", "y-axeln")],
            ["droppformad slinga från origo", "streckad lodrät tangent vid slingans högraste punkt"],
            ["den streckade linjens läge x = 2^{2/3} (ur lösningen)"], ["Tangeringspunkten är inte markerad med prick."], KOLL.format(3, "80 och 200")),
          besk=r"Ett koordinatsystem med den del av kurvan $x^3 - 3xy + y^3 = 0$ som ligger i första kvadranten: en droppformad slinga som startar och slutar i origo, där den övre bågen börjar längs $y$-axeln och den undre längs $x$-axeln. En streckad lodrät linje tangerar slingans högraste punkt, alltså där $x$ är som störst. Kurvans ekvation står utskriven med en pil mot kurvan."),
    ],
}

P["M0068M_seminarie_PS2_u12"] = {
    "titel": "Absolut max och min på en ellipsoid (Lagrange i tre variabler)",
    "kort": "Lagrange i tre variabler",
    "svar": [S(None, r"$27 \quad (\text{max.})$" + "\n\n" + r"$\frac{5}{2} \quad (\text{min.})$",
               r"Största värdet är $f(0, 0, -2) = 27$ och minsta värdet är $f\left(0, \pm\tfrac{\sqrt7}{2}, \tfrac32\right) = \tfrac52$.", "[27, 5/2]", ["rationellt", "punkter"], "s. 6, uppgift 12, sista formeln")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor med Lagranges metod, tre variabler.")]},
}

skriv(P, "problemseminarium 2, 2026-12-18")
