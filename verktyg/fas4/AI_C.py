"""Fas 4: AI-genererad övningstenta C (u1–u6).
Lösningarna (genererade-tentor/losning_C.md) är granskade steg för steg för hand, kontrollerade med
verifiering/ai/kontroll_C.py (körd 2026-12-18, "Alla stämmer") och med en egen sympy-räkning av de exakta värdena.
Tentan har inga figurer."""
from gemensamt import S, KAP, skriv

P = {}

P["AI_C_u1"] = {
    "titel": "Största och minsta värde på en halv cirkelskiva",
    "kort": "Max/min på halv cirkelskiva (kritisk punkt + randen)",
    "svar": [S(None, r"Det största värdet är $f(1, \pm\sqrt3) = 1$, det minsta är $f\left( \frac32, 0 \right) = -\frac94$.",
               r"Största värdet är $f(1, \pm\sqrt3) = 1$ och minsta värdet är $f\left(\tfrac32, 0\right) = -\tfrac94$.", "[1, -9/4]", ["rationellt", "punkter"], "Uppgift 1, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i två delar.")],
                       "uppgiftstyper": ["extremvarden-kompakt-omrade"], "kursplanmoment": [5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C söker max och min med ett numeriskt rutnät över halvskivan och räknar f(1, √3) = 1 och f(3/2, 0) = −9/4 exakt (körning 2026-12-18)."},
}

P["AI_C_u2"] = {
    "titel": "Höjdfunktion i polära koordinater: kedjeregeln och snabbaste stigning",
    "kort": "Kedjeregeln i polära koordinater + gradient ur h_r, h_θ",
    "svar": [S("a", r"$\frac{\partial h}{\partial x} \cdot \frac{x}{\sqrt{x^2 + y^2}} + \frac{\partial h}{\partial y} \cdot \frac{y}{\sqrt{x^2 + y^2}}$" + "\n\n" + r"$-\frac{\partial h}{\partial x} \cdot y + \frac{\partial h}{\partial y} \cdot x$",
               r"$\dfrac{\partial h}{\partial r} = \dfrac{x\,h_x + y\,h_y}{\sqrt{x^2 + y^2}}$ och $\dfrac{\partial h}{\partial \theta} = -y\,h_x + x\,h_y$", None, ["partiella-derivator"], "Uppgift 2 a), (1) och (2)"),
             S("b", r"$\boxed{\frac{\partial h}{\partial y} = \frac{3}{25}\ \mathrm{m/m}}, \qquad \boxed{\frac{\partial h}{\partial x} = \frac{4}{25}\ \mathrm{m/m}}$",
               r"$\dfrac{\partial h}{\partial x} = \dfrac{4}{25}$ m/m och $\dfrac{\partial h}{\partial y} = \dfrac{3}{25}$ m/m", "[4/25, 3/25]", ["rationellt", "enhet"], "Uppgift 2 b), inramat"),
             S("c", r"$\mathbf{u} = \frac15\begin{bmatrix} 4 \\ 3 \end{bmatrix}$" + "\n\n" + r"Riktningsderivatan i den riktningen är $\lVert \nabla h(P) \rVert = \frac15$ m/m, alltså 20 % lutning.",
               r"$\mathbf{u} = \tfrac15(4, 3)$; riktningsderivatan är $\tfrac15$ m/m (20 % lutning).", "[[4/5, 3/5], 1/5]", ["enhetsvektor", "rationellt", "enhet"], "Uppgift 2 c)")],
    "klassificering": {"kapitel": [KAP("13.5", "huvud", ["a", "b"], "Kedjeregeln för h(r cos θ, r sin θ); i (b) löses systemet för h_x och h_y."),
                                   KAP("13.7", "ocksa", ["c"], "Snabbaste ökningen sker i gradientens riktning.")],
                       "uppgiftstyper": ["kedjeregeln", "riktningsderivata-gradient"], "kursplanmoment": [3, 5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C bygger ett höjdfält med gradienten (4/25, 3/25) i P och kontrollerar att det ger h_r = 0 och h_θ = −1 där, alltså baklänges jämfört med lösningen, samt att |∇h| = 1/5. Formlerna i (a) kontrolleras därmed indirekt (körning 2026-12-18)."},
}

P["AI_C_u3"] = {
    "titel": "Dubbelintegral under en hyperbel och trippelintegral mellan två paraboloider",
    "kort": "Välj integrationsordning + trippelintegral med symmetri",
    "svar": [S("a", r"$\left[ \frac{x^2}{2} \right]_1^2 = \frac32$", r"$\dfrac32$", "3/2", ["rationellt"], "Uppgift 3 a), sista ledet"),
             S("b", r"$8 \cdot 2\pi \cdot \left[ 2r^2 - \frac{r^4}{4} \right]_0^2 = 64\pi$", r"$64\pi$", "64*pi", ["pi-multipel"], "Uppgift 3 b), sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", ["a"], "Itererad dubbelintegral där y ska integreras först."),
                                   KAP("15.5", "ocksa", ["b"], "Trippelintegralen itereras med z innerst; den udda termen ger noll av symmetri."),
                                   KAP("15.6", "ocksa", ["b"], "Efter z-integrationen räknas resten i cylindriska koordinater över projektionen; beslut F2 2026-12-19.")],
                       "uppgiftstyper": ["dubbelintegral", "trippelintegral", "polara-koordinater"], "kursplanmoment": [6]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C räknar (a) numeriskt och (b) numeriskt med den udda termen kvar. Båda stämmer (körning 2026-12-18)."},
}

P["AI_C_u4"] = {
    "titel": "Kurvintegral runt en cirkelsektor med Greens sats",
    "kort": "Greens sats över cirkelsektor (polära koordinater)",
    "svar": [S(None, r"$4\left( \frac{9\pi}{8} - \frac34 \right) + \frac{\pi}{2} = 5\pi - 3$", r"$5\pi - 3$", "5*pi - 3", ["pi-multipel"], "Uppgift 4, sista raden")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", [], "Greens sats för sektorn; de fula termerna försvinner vid deriveringen."),
                                   KAP("15.4", "ocksa", [], "Dubbelintegralen över sektorn π/4 ≤ θ ≤ π/2 räknas i polära koordinater.")],
                       "uppgiftstyper": ["greens-sats", "kurvintegral", "polara-koordinater"], "kursplanmoment": [7]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C räknar kurvintegralen direkt runt sektorns rand, numeriskt och utan Greens sats. Det ger 5π − 3 (körning 2026-12-18)."},
}

P["AI_C_u5"] = {
    "titel": "Flödet genom en kon (slut ytan, Gauss sats)",
    "kort": "Flöde genom kon med Gauss sats",
    "svar": [S(None, r"$\frac{27\pi}{2} + 9\pi = \frac{45\pi}{2}$", r"$\dfrac{45\pi}{2}$", "45*pi/2", ["pi-multipel"], "Uppgift 5, sista raden")],
    "klassificering": {"kapitel": [KAP("17.4", "huvud", [], "Gauss sats; ytan sluts med bottenskivan."),
                                   KAP("15.5", "ocksa", [], "Volymintegralen itereras med z innerst."),
                                   KAP("15.6", "ocksa", [], "Efter z-integrationen räknas resten i cylindriska koordinater över skivan; beslut F2 2026-12-19."),
                                   KAP("16.6", "ocksa", [], "Flödet genom bottenskivan räknas direkt.")],
                       "uppgiftstyper": ["gauss-sats", "flodesintegral", "polara-koordinater"], "kursplanmoment": [8]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C räknar flödet direkt som ytintegral över konen, numeriskt och utan Gauss sats. Det ger 45π/2 (körning 2026-12-18)."},
}

P["AI_C_u6"] = {
    "titel": "Rotation och kurvintegral längs en skärningskurva med Stokes sats",
    "kort": "Rotation + Stokes sats (cylinder skuren med plan)",
    "svar": [S("a", r"$\begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix}$", r"$\operatorname{rot}\mathbf{F} = (2, 1, 3)$", "[2, 1, 3]", ["vektor"], "Uppgift 6 a), sista ledet"),
             S("b", r"$4 \cdot \pi \cdot 2^2 = 16\pi$", r"$16\pi$", "16*pi", ["pi-multipel"], "Uppgift 6 b), sista ledet")],
    "klassificering": {"kapitel": [KAP("17.5", "huvud", ["b"], "Stokes sats med den plana ytan innanför cylindern."),
                                   KAP("17.1", "ocksa", ["a"], "Rotationen räknas uttryckligen."),
                                   KAP("16.6", "ocksa", ["b"], "Flödet av rot F genom den plana ytan räknas med N̂ dS = (0, 1, 1) dx dy.")],
                       "uppgiftstyper": ["stokes-sats", "kurvintegral"], "kursplanmoment": [8]},
    "bok": {"adams_md": "17.5 Example 1 (enligt motivering.md: \"C6 liknar 17.5 Example 1 (cylinder skuren med ett plan)\")", "koppling": "liknande-ide"},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta C räknar rotationen (2, 1, 3) och kurvintegralen direkt längs skärningskurvan, numeriskt och utan Stokes sats. Det ger 16π (körning 2026-12-18)."},
}

skriv(P, "AI-tenta C, 2026-12-18")
