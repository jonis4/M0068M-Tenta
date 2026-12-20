---
title: "Övningstenta B – Flervariabelanalys (M0068M)"
subtitle: "Genererad 2026-12-18 i Thomas Strömbergs stil. Inte en riktig tenta."
lang: sv
---

## Försättsblad

| Fält | Innehåll |
|---|---|
| Kursnamn | Flervariabelanalys |
| Kurskod | M0068M |
| Typ | Övningstenta B (maj-upplägg) |
| Antal timmar | 5 |
| Tillåtna hjälpmedel | Inget annat än penna, sudd, rithjälpmedel |
| Betygsgränser | 14–19 → 3; 20–24 → 4; 25–30 → 5 |
| Antal uppgifter och totalpoäng | Sex uppgifter om totalt 30 poäng |

Besvara endast en uppgift per lösningsblad. Skriv inte på baksidan. Lösningsförslag finns i `losning_B.md`, och motiveringen till uppgifterna i `motivering.md`.

***

### Uppgift 1 (5p)

Låt

$$
K:\ 0 \le y \le 3,\ 0 \le x \le y.
$$

Bestäm det största och det minsta värde som funktionen

$$
f(x, y) = 3x^2 - 2xy + y^2 - 2x - 2y
$$

antar på området $K$.

### Uppgift 2

Låt

$$
f(x, y) = (x^2 + y^2)e^{-x}.
$$

**a)** Vilken enhetsvektor $\mathbf{u}$ ger det *minsta* värdet hos riktningsderivatan $D_{\mathbf{u}} f(1, 2)$? Ange också detta minsta värde. (2p)

**b)** Bestäm en ekvation för tangentplanet till ytan $z = f(x, y)$ i den punkt på ytan där $(x, y) = (1, 2)$. (2p)

**c)** Använd linjär approximation för att uppskatta $f(0{,}9;\ 2{,}1)$. (1p)

### Uppgift 3

Betrakta funktionen $f(x, y) = xy$ och ellipsen

$$
\gamma:\ x^2 + xy + y^2 = 3.
$$

**a)** Förklara varför $f$ antar ett största och ett minsta värde på $\gamma$. *Ledning:* Visa först att $\gamma$ är en begränsad mängd. (1p)

**b)** Bestäm det största och det minsta värde som funktionen $f$ antar på $\gamma$, och i vilka punkter dessa värden antas. (4p)

### Uppgift 4

Betrakta den kropp $K$ som ligger innanför sfären $x^2 + y^2 + z^2 = 18$ och ovanför paraboloiden $3z = x^2 + y^2$, alltså

$$
K:\ \frac{x^2 + y^2}{3} \le z \le \sqrt{18 - x^2 - y^2}.
$$

**a)** Beräkna volymen av $K$. (3p)

**b)** Kroppen är fylld av ett material som har massdensiteten $\varrho(x, y, z) = z$. Beräkna kroppens massa, dvs trippelintegralen (2p)

$$
m = \iiint_K \varrho(x, y, z)\, dV.
$$

### Uppgift 5

Betrakta det plana vektorfältet

$$
\mathbf{F}(x, y) = \begin{bmatrix} y\cos x - y^3 \\ \sin x + x^3 + 2x \end{bmatrix}.
$$

**a)** Är $\mathbf{F}$ ett konservativt vektorfält? Ange i så fall en potential. (1p)

**b)** Beräkna kurvintegralen (4p)

$$
\int_\gamma \mathbf{F} \cdot d\mathbf{r} = \int_\gamma (y\cos x - y^3)\, dx + (\sin x + x^3 + 2x)\, dy
$$

där $\gamma$ är den moturs orienterade cirkelbågen $x^2 + y^2 = 9$, $y \ge 0$.

### Uppgift 6

Låt $Y$ vara den parametriserade ytan

$$
Y:\ \begin{cases} x = r\cos\theta \\ y = r\sin\theta \\ z = 4 - r^2 \end{cases} \qquad 0 < r < 2, \quad 0 < \theta < 2\pi
$$

Här är $r$ och $\theta$ två av de tre cylindriska koordinaterna. Denna yta är orienterad med snett uppåtriktad normal (så att normalvektorns tredje komponent är positiv).

**a)** Är $Y$ en halvsfär, en cirkulär kon, en cirkulär cylinder eller någon annan sorts yta? Förklara, motivera och rita en bild på ytan. (1p)

**b)** Uttryck det orienterade ytelementet $\hat{\mathbf{N}}\, dS$ i parametrarna $r$ och $\theta$. (2p)

**c)** Beräkna flödet av vektorfältet

$$
\mathbf{F}(x, y, z) = \begin{bmatrix} xz \\ y \\ 1 \end{bmatrix}
$$

genom $Y$. (2p)
