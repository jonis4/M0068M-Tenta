"""Fas 4: M0068M 2026-10-20 (u1–u6). Svaren är jämförda med verifieringsskripten (körda 2026-12-18).
Lösningsförslaget är maskinskrivet utan figurer; uppgiftsfiguren i u6 är kontrollerad mot M0068M_tenta-1.pdf s. 2."""
from gemensamt import S, KAP, O, R, F, AX2, skriv

P = {}

P["M0068M_2026-10-20_u1"] = {
    "titel": "Största och minsta värde på triangel",
    "svar": [S(None, r"$f_{\min} = f(0, 0) = f(2, 2) = 0$, $\quad f_{\max} = f(2, 0) = 4$.",
               r"Största värdet är $f(2, 0) = 4$ och minsta värdet är $f(0, 0) = f(2, 2) = 0$.",
               "[4, 0]", ["heltal", "punkter"], "s. 2, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i tre delar.")]},
}

P["M0068M_2026-10-20_u2"] = {
    "titel": "Största riktningsderivata och kritiska punkter",
    "svar": [S("a", r"$\mathbf{u} = \dfrac{1}{\sqrt{10}}\begin{pmatrix} 3 \\ 1 \end{pmatrix}$, $\quad \displaystyle\max_{\lVert \mathbf{u} \rVert = 1} D_{\mathbf{u}} f(0, 1) = e\sqrt{10}$.",
               r"$\mathbf{u} = \tfrac{1}{\sqrt{10}}(3, 1)$; det största värdet är $e\sqrt{10}$.",
               "[[3/sqrt(10), 1/sqrt(10)], E*sqrt(10)]", ["enhetsvektor", "uttryck-e", "rotuttryck"], "s. 3, Svar under (a)"),
             S("b", r"$(1, 1)$ är en lokal maxpunkt, $(-2, -2)$ är en sadelpunkt. Inga andra kritiska punkter finns.",
               r"$(1, 1)$ är en lokal maximipunkt (med $f(1, 1) = 2e^2$) och $(-2, -2)$ är en sadelpunkt. Andra kritiska punkter finns inte.",
               None, ["punkter-med-typ"], "s. 4, sista raden (Svar)")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", ["b"], "Kritiska punkter klassificeras med andraderivatornas kvadratiska form."),
                                   KAP("13.7", "ocksa", ["a"], "Största riktningsderivata i gradientens riktning, lika med gradientens längd.")]},
}

P["M0068M_2026-10-20_u3"] = {
    "titel": "Dubbelintegral mellan linje och parabel och trippelintegral under plan",
    "svar": [S("a", r"$\displaystyle\iint_\Omega (3 + xy^2)\, dA = \frac{52}{5}$", r"$\dfrac{52}{5}$", "52/5", ["rationellt"], "s. 5, Svar under (a)"),
             S("b", r"$\displaystyle\iiint_D \left( 4z + \sin(xy^2) \right) dV = \frac{4\pi}{3}$", r"$\dfrac{4\pi}{3}$", "4*pi/3", ["pi-multipel"], "s. 6, sista raden (Svar)")],
    "klassificering": {"kapitel": [
        KAP("15.2", "huvud", ["a"], "Itererad dubbelintegral över området mellan y = x² och y = 2x."),
        KAP("15.5", "ocksa", ["b"], "Trippelintegral över kroppen mellan paraboloiden och planet z = 1; den udda termen försvinner av symmetri."),
        KAP("15.6", "ocksa", ["b"], "Trippelintegralen räknas i cylindriska koordinater.")]},
}

P["M0068M_2026-10-20_u4"] = {
    "titel": "Flöde genom halvsfär med Gauss sats",
    "svar": [S(None, r"$\displaystyle\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}_Y\, dS = 12\pi$", r"$12\pi$", "12*pi", ["pi-multipel"], "s. 8, sista raden (Svar)")],
    "klassificering": {"kapitel": [
        KAP("17.4", "huvud", [], "Gauss sats efter att halvsfären slutits med bottenskivan."),
        KAP("16.6", "ocksa", [], "Flödet genom bottenskivan med nedåtriktad normal räknas direkt."),
        KAP("15.6", "ocksa", [], "Trippelintegralen av div F = 2z över halvkulan räknas i cylindriska koordinater.")]},
}

P["M0068M_2026-10-20_u5"] = {
    "titel": "Två fält: konservativa? Potential och kurvintegral längs linjestycke",
    "svar": [S("a", r"$\mathbf{F}$ är inte konservativt.",
               r"Nej. $\dfrac{\partial F_1}{\partial y} = x\cos y + 1$ och $\dfrac{\partial F_2}{\partial x} = 2x$ är inte lika (till exempel i origo), så $\mathbf{F}$ är inte konservativt.",
               "False", ["ja-nej"], "s. 9, Svar under (a)"),
             S("b", r"$\mathbf{G}$ är konservativt med potential $\varphi(x, y, z) = y^2 + \sin(xz) + C_0$, $C_0 \in \mathbb{R}$.",
               r"Ja, $\mathbf{G}$ är konservativt med potentialen $\varphi(x, y, z) = y^2 + \sin(xz)$ (plus en godtycklig konstant).",
               "y**2 + sin(x*z)", ["ja-nej", "uttryck-trig"], "s. 10, Svar under (b)"),
             S("c", r"$\displaystyle\int_\gamma \mathbf{G} \cdot d\mathbf{r} = 3 - \sin(3)$", r"$3 - \sin 3$", "3 - sin(3)", ["uttryck-trig"], "s. 10, sista raden (Svar)")],
    "klassificering": {"kapitel": [
        KAP("16.2", "huvud", ["a", "b"], "Villkor för konservativt fält och bestämning av potential."),
        KAP("16.4", "ocksa", ["c"], "Kurvintegral av ett vektorfält, beräknad med potentialen (slutpunkt minus startpunkt).")]},
}

P["M0068M_2026-10-20_u6"] = {
    "titel": "Den slutna kurva som maximerar en kurvintegral (Greens sats)",
    "svar": [S(None, r"$\gamma_0:\ x^2 + y^2 = 4$, moturs orienterad, $\quad I_{\max} = I(\gamma_0) = 8\pi$.",
               r"Cirkeln $x^2 + y^2 = 4$, genomlöpt moturs; det största värdet är $8\pi$.",
               "8*pi", ["pi-multipel"], "s. 12, sista raden (Svar)")],
    "klassificering": {"kapitel": [
        KAP("17.3", "huvud", [], "Greens sats gör kurvintegralen till ∬(4 − x² − y²) dA, som maximeras av området där integranden är positiv."),
        KAP("15.4", "ocksa", [], "Det största värdet räknas som dubbelintegral i polära koordinater över skivan med radie 2.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, intervall={"x": [-0.1, 4.6], "y": [-0.2, 2.6]}, skalstreck="Inga skalstreck eller siffror."),
            [O("kurva", "γ: en oregelbunden, enkel sluten kurva (ögla) helt i första kvadranten, med två grunda inbuktningar upptill och en nertill.", stil="blå, heldragen", orient="ingen riktning utritad; texten säger moturs")],
            [("γ, moturs orientering", "till höger om kurvan"), ("x", "x-axelns pilspets"), ("y", "y-axelns pilspets")],
            ["blå oregelbunden sluten kurva i första kvadranten", "inga pilar på kurvan", "axlarna sticker ut en bit förbi origo"],
            [], ["Kurvans form är godtycklig och har ingen ekvation; läget är bara ungefärligt."],
            "M0068M_tenta-1.pdf s. 2, sidan som bild (90 dpi), 2026-12-18"),
          besk=r'En godtycklig, oregelbunden sluten kurva (ögla) $\gamma$ i första kvadranten, ritad i blått utan riktningspilar och märkt "$\gamma$, moturs orientering". Figuren illustrerar bara en enkel sluten kurva; inga koordinater anges.'),
    ],
}

skriv(P, "M0068M 2026-10-20, 2026-12-18")
