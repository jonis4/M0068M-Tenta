"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 5 (u1–u8) mot ankarna (bedömning 2026-12-18)."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)

S = "M0068M_seminarie_PS5_u"
P = {
    S + "1": B((0, 0, 0, 0, 0), ["okt u5", "okt u4"],
               r"Divergensen av tre fält; bara tre partiella derivator per fält ((c) med en kvot och $\ln$). Ren definitionsövning; klart lättare än alla ankare.",
               "hog", {"a": 1, "b": 1, "c": 1}),
    S + "2": B((1, 0, 0, 0, 0), ["okt u5", "okt u4"],
               r"Rotationen av två fält och om de är konservativa: (a) ger $(7, -5, 1) \ne \mathbf 0$, alltså inte konservativt; (b) $e^{y + 2z}(1, x, 2x)$ ger $\mathbf 0$ och är konservativt på $\mathbb R^3$ (potential $xe^{y + 2z}$). Rutin; klart lättare än okt u5.",
               "hog", {"a": 1, "b": 1}),
    S + "3": B((1, 0, 1, 0, 1), ["okt u5", "okt u4"],
               r"Visa att $(0,\ x - 3z,\ y)$ är divergensfritt och bestäm $\mathbf G$ med $\nabla \times \mathbf G = \mathbf F$, givet $G_1 = xz$. Komponentekvationerna ger $\partial G_3/\partial x = 3z$ och $\partial G_2/\partial x = y$, och insikten är att välja de fria funktionerna som noll och kontrollera den första komponenten. Vektorpotential förekommer inte i ankarna, därav ovanlighet 1. Ungefär som okt u5."),
    S + "4": B((1, 1, 0, 1, 0), ["maj u4", "aug u6"],
               r"Paraboloiden $\mathbf r(s, t) = (s\cos t,\ s\sin t,\ s^2)$: (a) $\mathbf r_s \times \mathbf r_t = (-2s^2\cos t,\ -2s^2\sin t,\ s)$; (b) $dS = s\sqrt{1 + 4s^2}\, ds\, dt$; (c) orienteringen med negativ $z$-komponent kräver teckenbyte. Fällan är tecknet i (c). Ingen integral ska räknas; lättare än kalotten i maj u4 och helikoiden i aug u6.",
               "hog", {"a": 1, "b": 2, "c": 2}),
    S + "5": B((1, 1, 0, 0, 0), ["maj u4", "aug u6"],
               r"Arean av sadelytan $z = xy$ över enhetsskivan. Tipset ger parametrarna $x, y$; sedan $dS = \sqrt{1 + x^2 + y^2}\, dA$ och polära koordinater med substitutionen $u = 1 + r^2$, vilket ger $\tfrac{2\pi}{3}(2\sqrt2 - 1)$. Standardkedja; lättare än maj u4 och aug u6.",
               "hog"),
    S + "6": B((1, 1, 0, 0, 0), ["okt u4", "maj u4"],
               r"Flödet av $(x, -z, y)$ ut genom övre enhetshalvsfären, direkt. Tipset ger $\hat{\mathbf N} = (x, y, z)$ och att sfäriska koordinater ska användas; $\mathbf F \cdot \hat{\mathbf N} = x^2$, och $\int\!\!\int \sin^3\varphi\cos^2\theta\, d\varphi\, d\theta = \tfrac{2\pi}{3}$. Lättare än okt u4, där halvsfären ska slutas och Gauss användas.",
               "hog"),
    S + "7": B((1, 1, 1, 0, 0), ["okt u4", "maj u6"],
               r"Gauss för $(x^3,\ -y^2z,\ yz^2 - 2x^2z)$ ut ur sfären med radie $2$: divergensen förenklas till $x^2$, och insikten är symmetrin $\iiint x^2 = \tfrac13\iiint \rho^2$, som ger $\tfrac{128\pi}{15}$ med sfäriska koordinater. Ytan är redan sluten, så det som gör okt u4 och maj u6 svårare saknas.",
               "hog"),
    S + "8": B((1, 1, 0, 1, 0), ["maj u5", "okt u4"],
               r"Stokes för $(xz + y,\ -(x + yz),\ y^2 - x^2)$ längs $z = xy$, $x^2 + y^2 = 1$. Kommentaren ger ytan (sadelytan från u5) och dess normal $(-y, -x, 1)$; rotationen $(3y, 3x, -2)$ ger integranden $-3(x^2 + y^2) - 2$ och svaret $-\tfrac{7\pi}{2}$ i polära koordinater. Fällan är att kontrollera att normalen stämmer med orienteringen sedd från $(0, 0, 1)$. Lättare än maj u5 och okt u4, eftersom ytan är given och inget behöver slutas.",
               "medel"),
}
skriv(P)
