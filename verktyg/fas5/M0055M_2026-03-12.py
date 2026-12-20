"""Fas 5 steg 3: svårighetsgrad för M0055M 2026-03-12 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömt ur uppgiften och det handskrivna lösningsförslaget (tenta260312_losn.pdf)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2026-03-12_u"
P = {
    T + "1": B((1, 0, 1, 0, 1), ["maj u3", "maj u2"],
               r"Berättelse (Pollux nät): (a) är ett rutintangentplan till en implicit yta. (b) kräver att linjen parametriseras och att $\mathbf N \cdot \mathbf v \ne 0$ tolkas som att fisken korsar tangentplanet. Tolkningen är det ovanliga; räkningen är kort. Lättare än maj u3.",
               "medel", {"a": 1, "b": 3}),
    T + "2": B((1, 0, 0, 0, 0), ["aug u4", "maj u2"],
               r"Kedjeregeln för $w = f(xz, yz)$ av första ordningen, och en identitet som följer direkt av (a). Inga fällor; lättare än kedjeregeluppgiften aug u4.",
               "hog", {"a": 1, "b": 1}),
    T + "3": B((2, 0, 0, 1, 0), ["okt u1", "maj u1"],
               r"Max och min på en triangel: en inre kritisk punkt och tre randsidor, där $f$ blir linjär på två och en nedåtvänd parabel ($4 - x^2$) på hypotenusan. Samma mall som okt u1 men med enklare randfunktioner.",
               "hog"),
    T + "4": B((1, 1, 1, 1, 0), ["okt u3", "aug u3"],
               r"(a) kräver att området skissas och att arean räknas. (b) $\iint_D e^{y^3}\,dA$ går bara med $x$ innerst ($0 \le x \le 4y^2$); tipset säger det, men den nya beskrivningen av området måste man ta fram själv. Samma idé som aug u3 (a), men med tips.",
               "hog", {"a": 2, "b": 3}),
    T + "5": B((1, 1, 1, 1, 0), ["okt u3", "maj u4"],
               r"(a) kräver att $-1 \le y \le 1$ härleds ur olikheterna (och att man kontrollerar att den andra olikheten inte begränsar mer). (b) är en itererad trippelintegral med polynom i $y$. Ungefär som okt u3.",
               "medel", {"a": 2, "b": 3}),
    T + "6": B((1, 1, 1, 1, 1), ["okt u5", "aug u5"],
               r"Kurvan saknar pilar i figuren, så (a) start- och slutpunkt ur $t = \mp 1$ är en fälla. (b) är en direkt kurvintegral där udda termer försvinner. (c) kräver att man ser potentialen $x\ln(1 + e^y)$. Självkorsande kurva; svårare än okt u5.",
               "hog", {"a": 2, "b": 2, "c": 3}),
    T + "7": B((1, 1, 1, 1, 0), ["aug u6", "okt u4"],
               r"Tältduken: kryssprodukt och orientering för en rotationsyta $z = 3e^{-s}$, och flöde där de vridande termerna tar ut varandra och kvar blir $\int_0^1 3se^{-s}\,ds$ (partiell integration). Lättare än helikoiden i aug u6.",
               "hog", {"a": 3, "b": 3}),
}
skriv(P)
