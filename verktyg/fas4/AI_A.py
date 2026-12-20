"""Fas 4: AI-genererad övningstenta A (u1–u4, u6; u5 gjordes i fas 2).
Lösningarna (genererade-tentor/losning_A.md) är granskade steg för steg för hand, kontrollerade med
verifiering/ai/kontroll_A.py (körd 2026-12-18, "Alla stämmer") och med en egen sympy-räkning av de exakta värdena.
Tentan har inga figurer."""
from gemensamt import S, KAP, skriv

P = {}

P["AI_A_u1"] = {
    "titel": "Största och minsta värde på en halv ellipsskiva",
    "kort": "Max/min på halv ellipsskiva (kritisk punkt + randen)",
    "svar": [S(None, r"Det största värdet är $f(\pm 2, 0) = 16$, det minsta är $f(0, 3) = -9$.", r"Största värdet är $f(\pm 2, 0) = 16$ och minsta värdet är $f(0, 3) = -9$.",
               "[16, -9]", ["heltal", "punkter"], "Uppgift 1, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i två delar.")],
                       "uppgiftstyper": ["extremvarden-kompakt-omrade"], "kursplanmoment": [5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta A parametriserar ellipsbågen i stället för att sätta in bivillkoret, och kontrollerar dessutom med ett numeriskt rutnät. Båda ger max 16 och min −9 (körning 2026-12-18)."},
}

P["AI_A_u2"] = {
    "titel": "Största riktningsderivata och klassificering av kritiska punkter",
    "kort": "Största riktningsderivata + kritiska punkter",
    "svar": [S("a", r"$\mathbf{u} = \frac{1}{\lVert \nabla f(2, 1) \rVert}\nabla f(2, 1) = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix}$" + "\n\n" + r"och detta största värde är $\lVert \nabla f(2, 1) \rVert = 5$.",
               r"$\mathbf{u} = \tfrac15(3, 4)$; det största värdet är $5$.", "[[3/5, 4/5], 5]", ["enhetsvektor", "heltal"], "Uppgift 2 a), sista meningen"),
             S("b", r"$Q$ är negativt definit, så $(0, 0)$ är en lokal maxpunkt ($f(0, 0) = 0$)." + "\n\n" + r"$Q$ är indefinit ($Q(1, 0) = -3 < 0$ medan $Q(1, 1) = 1 > 0$), så $\left( \tfrac12, \tfrac34 \right)$ är en sadelpunkt.",
               r"$(0, 0)$ är en lokal maximipunkt och $\left(\tfrac12, \tfrac34\right)$ är en sadelpunkt.", None, ["punkter-med-typ"], "Uppgift 2 b), sista meningarna")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", ["b"], "Kritiska punkter och klassificering med kvadratisk form."),
                                   KAP("13.7", "ocksa", ["a"], "Riktningsderivatan är störst i gradientens riktning.")],
                       "uppgiftstyper": ["riktningsderivata-gradient", "kritiska-punkter-klassificering"], "kursplanmoment": [5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta A räknar gradienten och dess längd 5 i (2, 1), och klassificerar de kritiska punkterna med hessianens egenvärden i stället för kvadratkomplettering: (0, 0) lokalt max, (1/2, 3/4) sadelpunkt (körning 2026-12-18)."},
}

P["AI_A_u3"] = {
    "titel": "Dubbelintegral över parallellogram (variabelbyte) och trippelintegral mellan kon och sfär",
    "kort": "Variabelbyte med jacobian + trippelintegral med symmetri",
    "svar": [S("a", r"$\frac{2(1 + \sin 3 - 4\cos 3)}{9}$", r"$\dfrac{2(1 + \sin 3 - 4\cos 3)}{9}$", "2*(1 + sin(3) - 4*cos(3))/9", ["uttryck-trig"], "Uppgift 3 a), sista raden"),
             S("b", r"$2\pi(16 - 8) = 16\pi$", r"$16\pi$", "16*pi", ["pi-multipel"], "Uppgift 3 b), sista raden")],
    "klassificering": {"kapitel": [KAP("15.4", "huvud", ["a"], "Variabelbyte med jacobian över parallellogrammen."),
                                   KAP("15.5", "ocksa", ["b"], "Trippelintegralen itereras med z innerst; den udda termen ger noll av symmetri."),
                                   KAP("15.6", "ocksa", ["b"], "Efter z-integrationen räknas resten i cylindriska koordinater (0 ≤ r ≤ 2); beslut F2 2026-12-19.")],
                       "uppgiftstyper": ["variabelbyte-jacobian", "trippelintegral", "polara-koordinater"], "kursplanmoment": [6]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta A räknar (a) dels med Monte Carlo direkt i x och y, dels med sympy via variabelbytet, och (b) numeriskt med den udda termen kvar. Allt stämmer (körning 2026-12-18)."},
}

P["AI_A_u4"] = {
    "titel": "Flödet genom en paraboloid (slut ytan, Gauss sats)",
    "kort": "Flöde genom paraboloid med Gauss sats",
    "svar": [S(None, r"$24\pi - (-8\pi) = 32\pi$", r"$32\pi$", "32*pi", ["pi-multipel"], "Uppgift 4, sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", [], "Gauss sats; ytan sluts med bottenskivan."),
                                   KAP("15.5", "ocksa", [], "Volymintegralen itereras med z innerst."),
                                   KAP("15.6", "ocksa", [], "Efter z-integrationen räknas resten i cylindriska koordinater över skivan (0 ≤ r ≤ 2); beslut F2 2026-12-19."),
                                   KAP("16.6", "ocksa", [], "Flödet genom bottenskivan räknas direkt.")],
                       "uppgiftstyper": ["gauss-sats", "flodesintegral", "polara-koordinater"], "kursplanmoment": [8]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta A räknar flödet direkt som ytintegral över paraboloiden, numeriskt och utan Gauss sats. Det ger 32π (körning 2026-12-18)."},
}

P["AI_A_u6"] = {
    "titel": "Kurvintegral runt randen till en halvring med Greens sats",
    "kort": "Greens sats över halvring (polära koordinater)",
    "svar": [S(None, r"$3\pi + \frac{45\pi}{8} = \frac{69\pi}{8}$", r"$\dfrac{69\pi}{8}$", "69*pi/8", ["pi-multipel"], "Uppgift 6, sista raden")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats för halvringen; de fula termerna försvinner vid deriveringen."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen räknas i polära koordinater.")],
                       "uppgiftstyper": ["greens-sats", "kurvintegral", "polara-koordinater"], "kursplanmoment": [7]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta A räknar kurvintegralen direkt längs halvringens fyra delar (yttre båge moturs, inre båge medurs, två sträckor), numeriskt och utan Greens sats. Det ger 69π/8 (körning 2026-12-18)."},
}

skriv(P, "AI-tenta A, 2026-12-18")
