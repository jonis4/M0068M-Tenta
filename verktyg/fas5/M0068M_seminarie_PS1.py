"""Fas 5 steg 3: svårighetsgrad för M0068M problemseminarium 1 (u1–u12) mot ankarna (bedömning 2026-12-18).
Seminarieuppgifter saknar poäng; de bedöms lika strängt mot ankarna som tentauppgifter."""
from gemensamt5 import SV, skriv, ANKARSUMMA, KORT


def J(k, *ankare):
    """Relationen till varje ankare ur kriteriesummorna: lägre → lattare, lika → ungefar-som, högre → svarare."""
    s = sum(k)
    return [(a, "lattare" if s < ANKARSUMMA[KORT[a]] else "ungefar-som" if s == ANKARSUMMA[KORT[a]] else "svarare") for a in ankare]


def B(k, ankare, mot, sak="medel", pd=None):
    return SV(*k, J(k, *ankare), mot, sak, pd)


S = "M0068M_seminarie_PS1_u"
P = {
    S + "1": B((0, 0, 0, 1, 0), ["maj u3", "okt u5"],
               r"Tangentvektor $\mathbf r'(t)$ till $x = t^3 - 4t$, $y = t^2$ i $(3, 1)$. Enda fällan är att $y = 1$ ger $t = \pm 1$ och att bara $t = -1$ ger $x = 3$. Ett enda derivatasteg; klart lättare än kurvdelen i maj u3 och än potentialen i okt u5.",
               "hog"),
    S + "2": B((0, 0, 1, 0, 0), ["maj u3", "okt u5"],
               r"Parametrisera $(2x - 1)^2 + 6y^2 = 3$: man ska se att $2x - 1 = \sqrt3\cos t$ och $\sqrt6\, y = \sqrt3\sin t$. Lite omskrivning men ingen räkning; klart lättare än alla ankare.",
               "hog"),
    S + "3": B((1, 0, 0, 0, 0), ["maj u2", "okt u5"],
               r"Gradienten till $3x^2 + xy + y^2$ i $(-1, 1)$ ger normalen (tipset säger det) och en vinkelrät vektor ger tangenten. Två korta steg; lättare än maj u2 (a) och okt u5.",
               "hog"),
    S + "4": B((0, 1, 0, 0, 0), ["maj u2", "okt u5"],
               r"Tangentplan till $(z^2 + xy)^2 = x^2 + z^3$ i $(1, -1, 2)$; tipset ger $f$ och att gradienten är normal. Bara kedjeregeln på kvadraten och insättning ger lite räkning. Klart lättare än ankarna.",
               "hog"),
    S + "5": B((1, 0, 1, 0, 0), ["maj u3", "maj u2"],
               r"Tangent till skärningskurvan mellan sfären och $z = x^2 - y^2$ i $(1, -1, 0)$: man ska inse att tangenten är vinkelrät mot båda gradienterna och ta kryssprodukten. Kort räkning; lättare än maj u3 (b), där en kurva på en yta behandlas i flera steg.",
               "hog"),
    S + "6": B((1, 0, 1, 1, 0), ["maj u2", "okt u5"],
               r"Bestäm $C$ så att planet $6x - 4y - z = C$ tangerar $z = x^2 - y^2$: normalerna $(2x, -2y, -1)$ och $(6, -4, -1)$ ska vara parallella, vilket ger $(3, 2)$, och sedan ska $C$ sättas så att tangeringspunkten ligger i planet. Fällan är att glömma det sista villkoret. Ungefär som maj u2.",
               "hog"),
    S + "7": B((1, 0, 0, 0, 0), ["maj u2", "okt u5"],
               r"Riktningarna $\nabla T(2, 2)$, $-\nabla T(2, 2)$ och en vinkelrät vektor för $T = 5x^3 - 6xy$. En gradient och tre direkta svar; klart lättare än maj u2 (a).",
               "hog", {"a": 1, "b": 1, "c": 1}),
    S + "8": B((0, 1, 0, 1, 0), ["maj u2", "okt u5"],
               r"Riktningsderivatan av $\frac{x^2}{1 + xy}$ i $(1, 1)$ längs $\mathbf i - \mathbf j$. Kvotregeln ger lite räkning och fällan är att normera $\mathbf v$. Lättare än maj u2, där riktningsderivatan bara är deluppgift (a).",
               "hog"),
    S + "9": B((1, 0, 1, 0, 1), ["maj u2", "aug u4"],
               r"Omvänt problem: ur $D_{\mathbf u} f = 3\sqrt2$ och $D_{\mathbf v} f = 5$ ställs ett linjärt $2\times2$-system upp för $\nabla f(a, b)$. Insikten är att $D_{\mathbf u} f = \nabla f \cdot \mathbf u$ ger två ekvationer; ovanligt upplägg men liten räkning. Ungefär som maj u2, lättare än aug u4."),
    S + "10": B((1, 0, 1, 0, 0), ["aug u4", "maj u2"],
                r"Kedjeregeln för $z = f(r\cos\theta, r\sin\theta)$: uttryck $z_\theta$ och $z_r$ i $f_x$ och $f_y$. Två korta tillämpningar utan tal att räkna; lättare än aug u4, som bygger vidare på samma uttryck i flera deluppgifter.",
                "medel"),
    S + "11": B((1, 0, 1, 1, 0), ["aug u4", "maj u2"],
                r"$g'(x)$ för $g(x) = f(x, y(x), u(x, y(x)))$: man ska hålla isär det direkta $x$-beroendet och vägen genom $y$ i $u$, så $u_x + u_y y'$ kommer in. Fällan är att missa ett led. Ungefär som maj u2, lättare än aug u4.",
                "medel"),
    S + "12": B((1, 1, 1, 1, 0), ["aug u4", "maj u2"],
                r"$g_{xy}$ för $g = f(2x + 3y, xy)$: först $g_x = 2f_1 + yf_2$ och sedan derivering med avseende på $y$, där $f_1$ och $f_2$ själva är sammansatta och produktregeln ger termen $f_2$. Fällorna är just produktregeln och de blandade derivatorna $f_{12} = f_{21}$. Svårare än maj u2, lättare än aug u4.",
                "medel"),
}
skriv(P)
