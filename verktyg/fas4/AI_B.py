"""Fas 4: AI-genererad övningstenta B (u1–u6).
Lösningarna (genererade-tentor/losning_B.md) är granskade steg för steg för hand, kontrollerade med
verifiering/ai/kontroll_B.py (körd 2026-12-18, "Alla stämmer") och med en egen sympy-räkning av de exakta värdena.
Tentan har inga figurer."""
from gemensamt import S, KAP, skriv

P = {}

P["AI_B_u1"] = {
    "titel": "Största och minsta värde på en triangel",
    "kort": "Max/min på triangel (kritisk punkt + tre randsidor)",
    "svar": [S(None, r"Det största värdet är $f(3, 3) = 6$, det minsta är $f(1, 2) = -3$.", r"Största värdet är $f(3, 3) = 6$ och minsta värdet är $f(1, 2) = -3$.",
               "[6, -3]", ["heltal", "punkter"], "Uppgift 1, Svar")],
    "klassificering": {"kapitel": [KAP("14.2", "huvud", [], "Största och minsta värde på ett kompakt område: inre kritisk punkt och randen i tre delar.")],
                       "uppgiftstyper": ["extremvarden-kompakt-omrade"], "kursplanmoment": [5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B söker max och min med ett numeriskt rutnät över triangeln och räknar f(3, 3) = 6 och f(1, 2) = −3 exakt (körning 2026-12-18)."},
}

P["AI_B_u2"] = {
    "titel": "Minsta riktningsderivata, tangentplan och linjär approximation",
    "kort": "Minsta riktningsderivata + tangentplan + linjär approximation",
    "svar": [S("a", r"$\mathbf{u} = -\frac{1}{\lVert \nabla f(1, 2) \rVert}\nabla f(1, 2) = \frac{1}{5}\begin{bmatrix} 3 \\ -4 \end{bmatrix}$" + "\n\n" + r"och detta minsta värde är $-\lVert \nabla f(1, 2) \rVert = -\dfrac{5}{e}$.",
               r"$\mathbf{u} = \tfrac15(3, -4)$; det minsta värdet är $-\dfrac{5}{e}$.", "[[3/5, -4/5], -5/E]", ["enhetsvektor", "uttryck-e"], "Uppgift 2 a)"),
             S("b", r"$z = \frac{4y - 3x}{e} \qquad (\text{eller } 3x - 4y + ez = 0)$", r"$z = \dfrac{4y - 3x}{e}$, alltså $3x - 4y + ez = 0$", "Eq(z, (4*y - 3*x)/E)", ["planekvation"], "Uppgift 2 b)"),
             S("c", r"$f(0{,}9;\ 2{,}1) \approx \frac{4 \cdot 2{,}1 - 3 \cdot 0{,}9}{e} = \frac{8{,}4 - 2{,}7}{e} = \frac{5{,}7}{e} \approx 2{,}10$",
               r"$f(0{,}9;\ 2{,}1) \approx \dfrac{5{,}7}{e} \approx 2{,}10$", "57/(10*E)", ["uttryck-e"], "Uppgift 2 c)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", ["a"], "Riktningsderivatan är minst i motsatt riktning mot gradienten."),
                                   KAP("13.3", "ocksa", ["b"], "Tangentplanet till grafen z = f(x, y)."),
                                   KAP("13.6", "ocksa", ["c"], "Linjär approximation med tangentplanet.")],
                       "uppgiftstyper": ["riktningsderivata-gradient", "tangentplan-normal-linjar-approximation"], "kursplanmoment": [5, 4]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B räknar gradienten (−3/e, 4/e) och den minsta riktningsderivatan −5/e, kontrollerar att planet z = (4y − 3x)/e har samma värde och lutning som f i (1, 2), och räknar den linjära approximationen 5,7/e ≈ 2,097 (exakt värde ≈ 2,122) (körning 2026-12-18)."},
}

P["AI_B_u3"] = {
    "titel": r"Största och minsta värde av $xy$ på en sned ellips (Lagrange)",
    "kort": "Varför antas extremvärden + Lagrange på ellips",
    "svar": [S("a", r"$\gamma$ är alltså begränsad. Den är också sluten (en nivåkurva till en kontinuerlig funktion). $f$ är kontinuerlig, så enligt extremvärdessatsen antar $f$ både ett största och ett minsta värde på $\gamma$.",
               r"På $\gamma$ gäller $x^2 + y^2 \le 6$, så $\gamma$ är begränsad; den är sluten som nivåkurva till en kontinuerlig funktion. En kontinuerlig funktion på en sluten och begränsad mängd antar ett största och ett minsta värde (extremvärdessatsen).",
               None, ["visa"], "Uppgift 3 a)", status="ej-verifierbar"),
             S("b", r"Det största värdet är $f(1, 1) = f(-1, -1) = 1$, det minsta är $f(\sqrt3, -\sqrt3) = f(-\sqrt3, \sqrt3) = -3$.",
               r"Största värdet $1$ antas i $(1, 1)$ och $(-1, -1)$; minsta värdet $-3$ antas i $(\sqrt3, -\sqrt3)$ och $(-\sqrt3, \sqrt3)$.", "[1, -3]", ["heltal", "punkter"], "Uppgift 3, Svar")],
    "klassificering": {"kapitel": [KAP("14.3", "huvud", [], "Extremvärden under ett bivillkor: existens (a) och Lagranges metod (b).")],
                       "uppgiftstyper": ["lagrange-bivillkor"], "kursplanmoment": [5]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B skriver ellipsen i polär form, r(θ)² = 3/(1 + cos θ sin θ), i stället för att använda Lagrange, och söker max och min av xy numeriskt: 1 och −3. Det kontrollerar också att x² + y² ≤ 6 på ellipsen (största värdet är 6). Motiveringen i (a) är ett resonemang och kontrolleras inte av skriptet (körning 2026-12-18)."},
}

P["AI_B_u4"] = {
    "titel": "Volym och massa av kroppen mellan en paraboloid och en sfär",
    "kort": "Volym + massa (trippelintegral, polära koordinater)",
    "svar": [S("a", r"$\frac{9\pi(8\sqrt2 - 7)}{2} \text{ v.e.}$", r"$\dfrac{9\pi(8\sqrt2 - 7)}{2}$", "9*pi*(8*sqrt(2) - 7)/2", ["pi-multipel", "rotuttryck"], "Uppgift 4 a), sista raden"),
             S("b", r"$\pi\left( 81 - \frac{81}{4} - \frac{27}{2} \right) = \frac{189\pi}{4} \text{ m.e.}$", r"$\dfrac{189\pi}{4}$", "189*pi/4", ["pi-multipel"], "Uppgift 4 b), sista raden")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Trippelintegraler med z innerst mellan paraboloiden och sfären."),
                                   KAP("15.6", "ocksa", [], "Efter z-integrationen räknas resten i cylindriska koordinater över projektionen (skivan med radie 3); beslut F2 2026-12-19."),
                                   KAP("15.7", "ocksa", ["b"], "Massa med given densitet.")],
                       "uppgiftstyper": ["trippelintegral", "polara-koordinater", "volym-massa-tillampning"], "kursplanmoment": [6, 9]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B räknar volymen och massan som numeriska trippelintegraler i cylindriska koordinater och kontrollerar att sfären och paraboloiden möts vid r = 3 (körning 2026-12-18)."},
}

P["AI_B_u5"] = {
    "titel": "Inte konservativt fält: kurvintegral längs en halvcirkel (slut kurvan, Green)",
    "kort": "Konservativt? + kurvintegral via sluten kurva och Green",
    "svar": [S("a", r"vilket *inte* är konstant $= 0$. Därför är $\mathbf{F}$ *inte* konservativt.", r"Nej: $Q_x - P_y = 3x^2 + 3y^2 + 2 \ne 0$.", "False", ["ja-nej"], "Uppgift 5 a)"),
             S("b", r"$\int_\gamma P\, dx + Q\, dy = \frac{279\pi}{4}$", r"$\dfrac{279\pi}{4}$", "279*pi/4", ["pi-multipel"], "Uppgift 5 b), sista raden")],
    "klassificering": {"kapitel": [KAP("17.3", "huvud", ["b"], "Kurvan sluts med en sträcka på x-axeln och Greens sats används."),
                                   KAP("16.2", "ocksa", ["a"], "Villkoret för konservativt fält."),
                                   KAP("15.4", "ocksa", ["b"], "Dubbelintegralen över halvskivan räknas i polära koordinater.")],
                       "uppgiftstyper": ["greens-sats", "kurvintegral", "konservativt-falt-potential"], "kursplanmoment": [7]},
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B räknar Q_x − P_y = 3x² + 3y² + 2 (inte noll, alltså inte konservativt) och kurvintegralen direkt längs halvcirkeln, numeriskt och utan Greens sats. Det ger 279π/4 (körning 2026-12-18)."},
}

P["AI_B_u6"] = {
    "titel": "Känn igen ytan, orienterat ytelement och flöde genom en paraboloid",
    "kort": "Vilken yta? + N̂ dS i r, θ + flöde",
    "svar": [S("a", r"$Y$ är alltså ingen av de tre uppräknade ytorna utan en (nedåtöppen) rotationsparaboloid med toppen i $(0, 0, 4)$",
               r"Ingen av de tre: $Y$ är den del av den nedåtöppna rotationsparaboloiden $z = 4 - x^2 - y^2$ som ligger ovanför $xy$-planet ($0 < z < 4$).", None, ["ord"], "Uppgift 6 a)"),
             S("b", r"$\hat{\mathbf{N}}\, dS = \begin{bmatrix} 2r^2\cos\theta \\ 2r^2\sin\theta \\ r \end{bmatrix} dr\, d\theta$", r"$\hat{\mathbf{N}}\, dS = (2r^2\cos\theta,\ 2r^2\sin\theta,\ r)\, dr\, d\theta$",
               "[2*r**2*cos(theta), 2*r**2*sin(theta), r]", ["vektor"], "Uppgift 6 b)"),
             S("c", r"$\frac{32\pi}{3} + 8\pi + 4\pi = \frac{68\pi}{3}$", r"$\dfrac{68\pi}{3}$", "68*pi/3", ["pi-multipel"], "Uppgift 6 c), sista raden")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", ["b", "c"], "Orienterat ytelement och flödesintegral för en parametriserad yta."),
                                   KAP("16.5", "ocksa", ["a"], "Att känna igen en parametriserad yta.")],
                       "uppgiftstyper": ["parametriserad-yta", "flodesintegral"], "kursplanmoment": [8, 1]},
    "anmarkningar": [{"typ": "ovrigt", "avvikelse": None, "synlig": False,
                      "text_md": "Deluppgift (a) ber om en bild av ytan, men lösningsförslaget har ingen bild."}],
    "verifiering": {"metod_md": "Kontrollskriptet för tenta B räknar kryssprodukten N dS = (2r² cos θ, 2r² sin θ, r) dr dθ och flödet med Gauss sats (div F = z + 1, botten med F·N̂ = −1) i stället för direkt. Det ger 68π/3. Svaret i (a) är ett resonemang och kontrolleras inte av skriptet (körning 2026-12-18)."},
}

skriv(P, "AI-tenta B, 2026-12-18")
