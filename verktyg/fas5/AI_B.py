"""Fas 5 steg 3: svårighetsgrad för AI-tentan B (u1–u6), jämförd med ankarna (verktyg/fas5/ankare.py).
Bedömd som den är, ur uppgiften och AI-lösningsförslaget (inte officiellt)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "AI_B_u"
P = {
    T + "1": B((2, 1, 0, 1, 0), ["okt u1", "maj u1"],
               r"Max och min av ett andragradspolynom på triangeln $0 \le x \le y \le 3$: en inre kritisk punkt $(1, 2)$ och tre randsidor, varav diagonalen $x = y$ ger en egen parabel, plus hörnen. Samma mall och omfång som okt u1.",
               "hog"),
    T + "2": B((1, 1, 0, 1, 0), ["maj u2"],
               r"Gradienten av $(x^2 + y^2)e^{-x}$ (produktregeln). (a) minsta riktningsderivatan i riktningen $-\nabla f$, med värdet $-\frac5e$; fällan är tecknet. (b) tangentplan och (c) linjär approximation ur samma gradient. Tre korta rutindelar; ungefär som maj u2.",
               "hog", {"a": 2, "b": 2, "c": 2}),
    T + "3": B((1, 1, 1, 1, 1), ["maj u1", "okt u1"],
               r"Lagrange för $xy$ på den sneda ellipsen $x^2 + xy + y^2 = 3$. (a) kräver ett argument för att $\gamma$ är begränsad och sluten (extremvärdessatsen), vilket är ovanligt. (b) Lagrangesystemet ger $x = \pm y$ och fyra punkter. Lika omfattande som max/min på område (maj u1, okt u1), men med en teoridel.",
               "medel", {"a": 2, "b": 3}),
    T + "4": B((1, 2, 1, 1, 0), ["maj u4"],
               r"Kroppen mellan paraboloiden $3z = x^2 + y^2$ och sfären: skärningen vid $z = 3$, $r = 3$ måste hittas. Volymen polärt med $\sqrt{18 - r^2}$, och massan $\iiint z\,dV$ ger en till polär integral. Mycket räkning med rotuttryck; ungefär som maj u4.",
               "medel", {"a": 3, "b": 3}),
    T + "5": B((2, 1, 2, 1, 0), ["aug u5"],
               r"Fältet är inte konservativt ($Q_x - P_y = 3x^2 + 3y^2 + 2$). Kurvintegralen längs halvcirkeln kräver att man själv sluter kurvan med diametern, använder Green polärt och drar ifrån sträckans bidrag. Samma mall som aug u5.",
               "hog", {"a": 2, "b": 4}),
    T + "6": B((1, 1, 0, 1, 1), ["aug u6"],
               r"(a) känna igen paraboloiden $z = 4 - r^2$ ur parametriseringen, en ovanlig fråga. (b) kryssprodukten $\mathbf r_r \times \mathbf r_\theta$ med orienteringskontroll. (c) flödet blir en polär integral där vinkeltermerna försvinner. Lättare än helikoiden i aug u6.",
               "medel", {"a": 2, "b": 3, "c": 3}),
}
skriv(P)
