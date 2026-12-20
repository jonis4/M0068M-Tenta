"""Fas 5 steg 3: svårighetsgrad för M0055M 2024-03-14 (u1–u7), bedömd mot ankarna (ankare.py) 2026-12-18.
Underlag: uppgiftstexten och svaren (tenta240314_svar har bara svar, så lösningsvägen är den väntade; säkerheten är därför högst medel)."""
from gemensamt5 import SV, EJ, skriv

T = "M0055M_2024-03-14_u"
P = {
    T + "1": SV(1, 0, 1, 0, 0, [("maj u3", "lattare"), ("maj u2", "lattare")],
                "Punkter på en ellipsoid där tangentplanet är parallellt med ett givet plan: gradienten sätts parallell med $(1, 0, -8)$, och parametern bestäms ur ellipsoidens ekvation. Kort, med en enda idé (normalerna parallella).",
                "medel"),
    T + "2": SV(1, 1, 1, 1, 0, [("maj u2", "svarare"), ("okt u2", "lattare")],
                "Kritiska punkter till $x + y + 4/(xy^2)$: systemet $x^2y^2 = 4$, $xy^3 = 8$ måste kombineras (ger $y = 2x$), och klassificeringen görs med en hessian av rationella uttryck; den ena punkten är max, den andra min. Lite krångligare ekvationssystem än maj u2 (b).",
                "medel"),
    T + "3": SV(2, 1, 0, 1, 0, [("okt u1", "ungefar-som"), ("maj u1", "ungefar-som")],
                "Samma mall som okt u1: max/min på en triangel. En inre kritisk punkt $(3, 1)$ och tre randsegment, där hypotenusan $x + y = 5$ ger en egen kritisk punkt. Många steg men ingen särskild insikt.",
                "medel"),
    T + "4": SV(2, 1, 1, 1, 0, [("aug u3", "lattare"), ("okt u3", "svarare")],
                "(a) Skissa området mellan $y = 1$ och $y = 1/x$, (b) byt integrationsordning, (c) räkna. Integranden $ye^{xy}$ är enkel att integrera i $x$ men inte i $y$, så bytet är nödvändigt, men uppgiften säger det själv. Lättare än aug u3 (a), där man måste komma på bytet själv.",
                "medel", {"a": 1, "b": 2, "c": 3}),
    T + "5": SV(1, 1, 1, 0, 1, [("maj u4", "lattare"), ("okt u3", "ungefar-som")],
                "Tre trippelintegraler av $x^2$, $y^2$, $z^2$ över ett halvklot. Insikten är att de är lika av symmetri, så att $3I = \\iiint \\rho^2\\,dV$ räknas i sfäriska koordinater; utan den insikten blir det tre längre räkningar. Bara 3 p.",
                "medel"),
    T + "6": SV(1, 1, 2, 1, 0, [("maj u5", "ungefar-som"), ("okt u6", "lattare")],
                "Greens sats runt en förskjuten ellips: integranden blir $x + 2y$. Insikten är att $\\iint y\\,dA = 0$ av symmetri och $\\iint x\\,dA$ = arean gånger tyngdpunktens $x$-koordinat ($2\\pi \\cdot 1$), annars krävs ett variabelbyte. Fällan är att räkna $Q_x - P_y$ rätt.",
                "medel"),
    T + "7": SV(1, 1, 1, 1, 0, [("aug u6", "lattare"), ("okt u4", "lattare")],
                "Parametriserad sadelyta: kryssprodukten $\\mathbf r_s \\times \\mathbf r_t$, tecknet väljs så att $y$-komponenten blir positiv, och flödet blir en polynomintegral över kvadraten $[-1, 1]^2$. Ingen yta att känna igen och ingen partiell integration, till skillnad från aug u6.",
                "medel", {"a": 3, "b": 3}),
}
skriv(P)
