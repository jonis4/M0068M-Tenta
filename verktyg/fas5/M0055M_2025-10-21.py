"""Fas 5 steg 3: svårighetsgrad för M0055M 2025-10-21 (u1–u7), jämförd med ankarna (verktyg/fas5/ankare.py).
Källan har bara korta svar (tenta251021_svar.pdf), så räknemängden bedöms ur uppgiften och en egen lösning."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


T = "M0055M_2025-10-21_u"
P = {
    T + "1": B((1, 0, 1, 1, 0), ["maj u2", "maj u3"],
               r"Gradienten av $\frac{e^{xy}}{1 + z^2}$ i $P = (2, 0, 1)$ (kvotregeln), och två linjärt oberoende riktningar vinkelräta mot den. Insikten är att riktningsderivatan är noll precis vinkelrätt mot gradienten; fällan är att de två riktningarna måste vara oberoende. Ungefär som maj u2.",
               "hog", {"a": 1, "b": 2}),
    T + "2": B((1, 1, 0, 1, 0), ["maj u2", "okt u2"],
               r"En kritisk punkt till $xy + 2x - \ln(x^2y)$: systemet ger $(\tfrac12, 2)$, och hessianen visar att det är ett minimum. Fällan är definitionsmängden ($y > 0$). Ungefär som (b) i maj u2.",
               "hog"),
    T + "3": B((1, 0, 1, 0, 0), ["maj u2"],
               r"Taylorpolynom av ordning två kring origo för $\cos(2x + y) + \sin(xy)$. Det går snabbast med kända serier ($\cos t \approx 1 - t^2/2$, $\sin t \approx t$), annars med sex derivator. Kort uppgift; lättare än maj u2.",
               "hog"),
    T + "4": B((1, 1, 1, 1, 0), ["okt u3", "aug u3"],
               r"(a) räknas i given ordning ($\int e^x(2 - x)\,dx$, partiell integration). (b) saknar primitiv i given ordning; tipset säger att ordningen ska bytas, och de nya gränserna är $0 \le x \le \sqrt y$. Samma idé som aug u3 (a), men med tips och enklare område.",
               "medel", {"a": 2, "b": 3}),
    T + "5": B((1, 1, 1, 0, 0), ["aug u1", "okt u3"],
               r"Volymen under paraboloiden innanför cylindern, och $\iiint (x + y + z)\,dV$ där $x$ och $y$ försvinner av symmetri. Båda delarna är enkla polära integraler; ungefär som aug u1.",
               "medel", {"a": 2, "b": 2}),
    T + "6": B((1, 0, 1, 1, 0), ["okt u5", "aug u5"],
               r"(a) ger $t = 1$ ur $y = 3$ och tangenten $\mathbf r'(1)$. (b) kräver att man ser potentialen $e^{x^2 - xy}$ och sätter in ändpunkterna ($t = -2$ och $t = 3$). Ungefär som okt u5.",
               "medel", {"a": 1, "b": 2}),
    T + "7": B((1, 1, 1, 1, 1), ["aug u6", "okt u4"],
               r"Orienterat ytelement för en vriden parameteryta (en kryssprodukt med flera termer) och flödet av $z\mathbf k$, som blir $\iint (uv + u^2v^2)\,du\,dv$ över enhetsskivan. $uv$-termen försvinner av symmetri, och resten räknas polärt. Berättelseinramning; lättare än helikoiden i aug u6.",
               "medel", {"a": 3, "b": 3}),
}
skriv(P)
