"""Fas 4: M0055M 2025-10-21 (u1–u7). Källan har bara svar (tenta251021_svar.pdf s. 5–6).
Svaren är jämförda med verifieringsskripten (körda 2026-12-18) och figurerna med pdf-sidorna (100 dpi)."""
from gemensamt import S, KAP, O, R, F, AX, AX2, skriv

KOLL = "tenta251021_svar.pdf s. {}, övre delen av sidan som bild (100 dpi), 2026-12-18"
P = {}

P["M0055M_2025-10-21_u1"] = {
    "titel": "Gradient och riktningar med riktningsderivata noll",
    "kort": "Gradient + två riktningar med riktningsderivata noll",
    "svar": [S("a", r"$\begin{pmatrix} 0 \\ 1 \\ -1/2 \end{pmatrix}$", r"$\nabla f(2, 0, 1) = \left(0, 1, -\tfrac12\right)$", "[0, 1, -1/2]", ["vektor"], "s. 5, svar 1 (a), sista ledet"),
             S("b", r"$\mathbf{v}_1 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \qquad \mathbf{v}_2 = \begin{pmatrix} 0 \\ 1 \\ 2 \end{pmatrix}.$",
               r"Till exempel $\mathbf{v}_1 = (1, 0, 0)$ och $\mathbf{v}_2 = (0, 1, 2)$; varje par linjärt oberoende vektorer vinkelräta mot $\nabla f(P) = \left(0, 1, -\tfrac12\right)$ duger.",
               "[[1, 0, 0], [0, 1, 2]]", ["vektor"], "s. 5, svar 1 (b)")],
    "klassificering": {"kapitel": [KAP("13.7", "huvud", [], "Gradient; riktningsderivatan är noll i riktningar vinkelräta mot gradienten.")]},
}

P["M0055M_2025-10-21_u2"] = {
    "titel": "Kritisk punkt för en funktion med logaritm",
    "kort": "Kritisk punkt + klassificering",
    "svar": [S(None, r"Funktionen har en kritisk punkt $(1/2, 2)$ som är ett lokalt minimum.", r"Den enda kritiska punkten är $\left(\tfrac12, 2\right)$, och den är en lokal minimipunkt.",
               None, ["punkter-med-typ"], "s. 5, svar 2")],
    "klassificering": {"kapitel": [KAP("14.1", "huvud", [], "Kritiska punkter och klassificering med andraderivatorna.")]},
}

P["M0055M_2025-10-21_u3"] = {
    "titel": "Taylorpolynom av ordning två med cosinus och sinus",
    "kort": "Taylorpolynom av ordning två kring origo",
    "svar": [S(None, r"$p(x, y) = 1 - 2x^2 - xy - \frac{y^2}{2}$", r"$p(x, y) = 1 - 2x^2 - xy - \tfrac12 y^2$", "1 - 2*x**2 - x*y - y**2/2", ["polynom"], "s. 5, svar 3")],
    "klassificering": {"kapitel": [KAP("13.9", "huvud", [], "Taylorpolynom av ordning två (kan fås ur kända envariabelserier).")]},
}

P["M0055M_2025-10-21_u4"] = {
    "titel": "Två itererade integraler, den ena kräver byte av integrationsordning",
    "kort": "Dubbelintegral: direkt + byt integrationsordning",
    "svar": [S("a", r"$2(e^2 - 3)$", r"$2(e^2 - 3) = 2e^2 - 6$", "2*(exp(2) - 3)", ["uttryck-e"], "s. 5, svar 4 (a), sista ledet"),
             S("b", r"$\frac{e^{16} - 1}{4}$", r"$\dfrac{e^{16} - 1}{4}$", "(exp(16) - 1)/4", ["uttryck-e"], "s. 5, svar 4 (b), sista ledet")],
    "klassificering": {"kapitel": [KAP("15.2", "huvud", [], "Itererade integraler; i (b) byts integrationsordningen.")]},
}

P["M0055M_2025-10-21_u5"] = {
    "titel": "Volym och trippelintegral under en paraboloid i en cylinder",
    "kort": "Volym + trippelintegral (symmetri)",
    "svar": [S("a", r"$|U| = \iiint_U dV = \iint_{x^2 + y^2 \le 4} (x^2 + y^2)\, dx\, dy = 8\pi \text{ v.e.}$", r"$8\pi$", "8*pi", ["pi-multipel"], "s. 5, svar 5 (a)"),
             S("b", r"$\frac{32\pi}{3}$", r"$\dfrac{32\pi}{3}$", "32*pi/3", ["pi-multipel"], "s. 6, svar 5 (b), sista ledet")],
    "klassificering": {"kapitel": [KAP("15.5", "huvud", [], "Trippelintegraler som itererade integraler över skivan x² + y² ≤ 4; symmetri ger att x- och y-termerna blir noll.")]},
}

P["M0055M_2025-10-21_u6"] = {
    "titel": "Tangentvektor och kurvintegral längs en parabelbåge",
    "kort": "Tangentvektor + kurvintegral med potential",
    "svar": [S("a", r"$\mathbf{v} = \mathbf{i} + \mathbf{j}$", r"$\mathbf{v} = (1, 1)$ (eller varje nollskild multipel, t.ex. $\mathbf{r}'(1) = (2, 2)$)", "[1, 1]", ["vektor"], "s. 6, svar 6 (a)"),
             S("b", r"$e^{-6} - e^4$", r"$e^{-6} - e^4$", "exp(-6) - exp(4)", ["uttryck-e"], "s. 6, svar 6 (b), sista ledet")],
    "klassificering": {"kapitel": [KAP("16.4", "huvud", [], "Orienterad kurva och kurvintegral av ett vektorfält."),
                                   KAP("16.2", "ocksa", ["b"], "Fältet är konservativt med potentialen e^(x² − xy)."),
                                   KAP("12.1", "ocksa", ["a"], "Tangentvektorn r′(t) till den parametriserade kurvan.")]},
    "figurer": [
        F("u1", R("2d", dict(AX2, skalstreck="Inga skalstreck eller koordinater."),
            [O("kurva", "Parabelbågen C, som öppnar sig åt höger.", r"$x = t^2 - 3,\ y = 2t + 1\ (-2 \le t \le 3)$", exakt="exakt-ur-texten", stil="blå", orient="från startpunkten nere strax till höger om y-axeln, upp och åt vänster runt vändpunkten till vänster om y-axeln, sedan upp åt höger till slutpunkten"),
             O("pil", "Sex svarta tangentpilar längs kurvan som visar genomloppsriktningen; den sista pekar ut förbi slutpunkten.", stil="svarta pilar"),
             O("punkt", "Startpunkten (1, −3) och slutpunkten (6, 7).", koord=[[1, -3], [6, 7]], exakt="exakt-ur-texten", stil="blå prickar")],
            [("x", "under x-axelns pil"), ("y", "vid y-axelns pil")],
            ["blå parabelbåge med svarta riktningspilar", "markerad start- och slutpunkt"],
            ["punkternas koordinater (ur parametriseringen)"], [], KOLL.format(3)),
          besk=r"Ett koordinatsystem med den orienterade kurvan $C$, en blå parabelbåge som öppnar sig åt höger. Den startar i en markerad punkt nere strax till höger om $y$-axeln, $(1, -3)$, går upp och åt vänster, vänder vid $x = -3$ strax ovanför $x$-axeln och fortsätter upp åt höger till den markerade slutpunkten $(6, 7)$. Svarta tangentpilar längs kurvan visar riktningen. Figuren har inga koordinater; punkterna följer av parametriseringen."),
    ],
}

P["M0055M_2025-10-21_u7"] = {
    "titel": "Ytelement och flöde genom en vriden parameteryta",
    "kort": "Ytelement N̂ dS för parameteryta + flöde",
    "svar": [S("a", r"$\pm\begin{pmatrix} u^2 - v \\ -u - v^2 \\ 1 + uv \end{pmatrix} du\, dv$" + "\n\n" + r"För att $z$-komponenten ska bli positiv måste vi välja plustecken.",
               r"$\hat{\mathbf{N}}\,dS = (u^2 - v,\ -u - v^2,\ 1 + uv)\,du\,dv$ (plustecknet, eftersom $1 + uv \ge \tfrac12 > 0$)", "[u**2 - v, -u - v**2, 1 + u*v]", ["vektor"], "s. 6, svar 7 (a)"),
             S("b", r"$\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \iint_{u^2 + v^2 \le 1} uv(1 + uv)\, du\, dv = \frac{\pi}{24}$", r"$\dfrac{\pi}{24}$", "pi/24", ["pi-multipel"], "s. 6, svar 7 (b)")],
    "klassificering": {"kapitel": [KAP("16.6", "huvud", [], "Orienterat ytelement för en parameteryta och flödesintegral.")]},
    "figurer": [
        F("u1", R("3d", {"axlar": [], "axlar_syns": False, "vy": "Snett från sidan; inga axlar."},
            [O("yta", "Den vridna, bladlika ytan Y (sadelformad skiva): vänstra delen vrider sig så att undersidan syns i en mörk spets nedtill.", exakt="exakt-ur-texten", stil="blå, skuggad 3D-rendering; undersidan mörkare"),
             O("kurva", "Ytans randkurva.", stil="röd, tunn")],
            [], ["blå vriden skiva med röd rand", "inga axlar eller etiketter"],
            ["ytans parametrisering (ur texten)"], [], KOLL.format(4)),
          besk=r"3D-rendering av ytan $Y$: en blå, vriden och bladlik skiva (sadelformad) med röd randkurva. Ytan vrider sig så att undersidan syns som en mörkare spets nedtill till vänster. Figuren har inga axlar eller etiketter."),
    ],
}

skriv(P, "M0055M 2025-10-21, 2026-12-18")
