---
title: "Övningstenta C – Flervariabelanalys (M0068M)"
subtitle: "Genererad 2026-12-18 i Thomas Strömbergs stil. Inte en riktig tenta."
lang: sv
---

## Försättsblad

| Fält | Innehåll |
|---|---|
| Kursnamn | Flervariabelanalys |
| Kurskod | M0068M |
| Typ | Övningstenta C (aug-upplägg) |
| Antal timmar | 5 |
| Tillåtna hjälpmedel | Inget annat än penna, sudd, rithjälpmedel |
| Betygsgränser | 14–19 → 3; 20–24 → 4; 25–30 → 5 |
| Antal uppgifter och totalpoäng | Sex uppgifter om totalt 30 poäng |

Besvara endast en uppgift per lösningsblad. Skriv inte på baksidan. Lösningsförslag finns i `losning_C.md`, och motiveringen till uppgifterna i `motivering.md`.

***

### Uppgift 1 (5p)

Bestäm det största och det minsta värde som funktionen

$$
f(x, y) = xy^2 + x^2 - 3x
$$

antar på området

$$
K:\ x^2 + y^2 \le 4,\ x \ge 0.
$$

### Uppgift 2

Teknologen Hypatia vandrar i ett kuperat område. På hennes karta pekar $x$-axeln österut och $y$-axeln norrut, och längdenheten är meter (m). Höjden över havet $h$ (i meter) beror bara på läget och varierar över området. Hypatia konstaterar att $h$ kan behandlas som en funktion av $x$ och $y$ eller som en funktion av de polära koordinaterna $r$ och $\theta$.

**a)** Uttryck de partiella derivatorna $\partial h/\partial r$ och $\partial h/\partial\theta$ i $\partial h/\partial x$, $\partial h/\partial y$, $x$ och $y$. (2p)

Hypatia står i punkten $P:\ (x, y) = (-3, 4)$. Genom mätningar i och kring $P$ drar hon slutsatsen att följande gäller i $P$:

$$
h = 120\ \mathrm{m}, \qquad \frac{\partial h}{\partial r} = 0, \qquad \frac{\partial h}{\partial\theta} = -1\ \mathrm{m}\ (\text{per radian}).
$$

**b)** Räkna ut värdena på $\partial h/\partial x$ och $\partial h/\partial y$ i punkten $P$. Använd korrekta enheter. (2p)

**c)** I vilken riktning (ange en enhetsvektor) ska Hypatia gå från $P$ för att höjden ska öka så snabbt som möjligt? Hur stor är riktningsderivatan av $h$ i den riktningen? (1p)

### Uppgift 3

Beräkna följande integraler:

**a) dubbelintegralen** (3p)

$$
\iint_\Omega x^2 \sin(xy)\, dA
$$

där $\Omega$ är området

$$
\Omega:\ 1 \le x \le 2,\ y \ge 0 \text{ och } xy \le \frac{\pi}{2};
$$

**b) trippelintegralen** (2p)

$$
\iiint_D \left( z + x^3 e^{yz} \right) dV
$$

där

$$
D:\ x^2 + y^2 \le z \le 8 - x^2 - y^2.
$$

### Uppgift 4 (5p)

Beräkna kurvintegralen

$$
\oint_\gamma \mathbf{F} \cdot d\mathbf{r} = \oint_\gamma \left( x^2 e^x - y^3 \right) dx + \left( 2x^3 + x + y\sin y \right) dy
$$

där $\gamma$ är den moturs orienterade randen till cirkelsektorn $x^2 + y^2 \le 4$, $0 \le x \le y$. I denna kurvintegral är alltså vektorfältet plant och ges av

$$
\mathbf{F}(x, y) = \begin{bmatrix} x^2 e^x - y^3 \\ 2x^3 + x + y\sin y \end{bmatrix}.
$$

### Uppgift 5 (5p)

Låt $Y$ vara konen $z = 3 - \sqrt{x^2 + y^2}$, $z \ge 0$. Denna yta är orienterad med snett uppåtpekande normal (så att normalvektorns tredje komponent är positiv). Beräkna flödet av vektorfältet

$$
\mathbf{F}(x, y, z) = \begin{bmatrix} ye^z \\ x^2 + \sin z \\ z^2 + 1 \end{bmatrix}
$$

genom $Y$. *Ledning:* Gauss sats kan underlätta beräkningen.

### Uppgift 6

Betrakta vektorfältet

$$
\mathbf{F}(x, y, z) = \begin{bmatrix} e^{x^2} + z \\ 3x + \sin(y^3) \\ 2y + \cos z \end{bmatrix}
$$

och låt $\gamma$ vara skärningskurvan mellan cylindern $x^2 + y^2 = 4$ och planet $y + z = 3$, orienterad moturs sett från en punkt högt upp på $z$-axeln.

**a)** Beräkna rotationen $\operatorname{rot}\mathbf{F} = \nabla \times \mathbf{F}$. (1p)

**b)** Beräkna kurvintegralen $\oint_\gamma \mathbf{F} \cdot d\mathbf{r}$. *Ledning:* Stokes sats. (4p)
