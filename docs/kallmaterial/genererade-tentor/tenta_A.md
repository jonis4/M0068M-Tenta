---
title: "Övningstenta A – Flervariabelanalys (M0068M)"
subtitle: "Genererad 2026-12-18 i Thomas Strömbergs stil. Inte en riktig tenta."
lang: sv
---

## Försättsblad

| Fält | Innehåll |
|---|---|
| Kursnamn | Flervariabelanalys |
| Kurskod | M0068M |
| Typ | Övningstenta A (huvudprognos) |
| Antal timmar | 5 |
| Tillåtna hjälpmedel | Inget annat än penna, sudd, rithjälpmedel |
| Betygsgränser | 14–19 → 3; 20–24 → 4; 25–30 → 5 |
| Antal uppgifter och totalpoäng | Sex uppgifter om totalt 30 poäng |

Besvara endast en uppgift per lösningsblad. Skriv inte på baksidan. Lösningsförslag finns i `losning_A.md`, och motiveringen till uppgifterna i `motivering.md`.

***

### Uppgift 1 (5p)

Bestäm det största och det minsta värde som funktionen

$$
f(x, y) = 4x^2 + y^2 - 6y
$$

antar på området

$$
K:\ 4x^2 + y^2 \le 16,\ y \ge 0.
$$

### Uppgift 2

Låt

$$
f(x, y) = x^3 - 3x^2 + 3xy - y^2.
$$

**a)** Vilken enhetsvektor $\mathbf{u}$ ger det största värdet hos riktningsderivatan $D_{\mathbf{u}} f(2, 1)$? Ange också detta största värde. (2p)

**b)** Bestäm och klassificera samtliga kritiska punkter till $f$. (3p)

### Uppgift 3

Beräkna följande integraler:

**a) dubbelintegralen** (3p)

$$
\iint_\Omega x\sin(2x - y)\, dA
$$

där $\Omega$ är parallellogrammen

$$
\Omega:\ 0 \le x + y \le 2,\ 0 \le 2x - y \le 3;
$$

*Ledning:* Inför de nya variablerna $u = x + y$ och $v = 2x - y$.

**b) trippelintegralen** (2p)

$$
\iiint_D \left( 2z + y^3 e^{xz} \right) dV
$$

där

$$
D:\ \sqrt{x^2 + y^2} \le z \le \sqrt{8 - x^2 - y^2}.
$$

### Uppgift 4 (5p)

Låt $Y$ vara den del av paraboloiden $z = 4 - x^2 - y^2$ där $z \ge 0$. Denna yta är orienterad med snett uppåtpekande normal (så att normalvektorns tredje komponent är positiv). Beräkna flödet av vektorfältet

$$
\mathbf{F}(x, y, z) = \begin{bmatrix} x^3 + e^{yz} \\ y^3 + \cos(xz) \\ 2 - z \end{bmatrix}
$$

genom $Y$. *Ledning:* Gauss sats kan underlätta beräkningen.

### Uppgift 5

Betrakta vektorfältet

$$
\mathbf{F}(x, y, z) = \begin{bmatrix} 2xy + z^3 \\ x^2 + az \\ 3xz^2 + 2y \end{bmatrix}
$$

där $a$ är en reell konstant.

**a)** För vilket värde på $a$ är $\mathbf{F}: \mathbb{R}^3 \to \mathbb{R}^3$ ett konservativt vektorfält? (1p)

**b)** Ange en potential till $\mathbf{F}$ för detta värde på $a$. (2p)

**c)** Beräkna, för samma värde på $a$, kurvintegralen $\int_\gamma \mathbf{F} \cdot d\mathbf{r}$ där $\gamma$ är kurvan (2p)

$$
\gamma:\ \begin{cases} x = 1 + t \\ y = t^2 \\ z = \sin(\pi t/2) \end{cases} \qquad 0 \le t \le 1,
$$

genomlöpt från $(1, 0, 0)$ till $(2, 1, 1)$.

### Uppgift 6 (5p)

Beräkna kurvintegralen

$$
\oint_\gamma \mathbf{F} \cdot d\mathbf{r} = \oint_\gamma \left( e^{x^2} - 2x^2 y \right) dx + \left( 2x + xy^2 + \cos(y^3) \right) dy
$$

där $\gamma$ är randen till halvringen $D:\ 1 \le x^2 + y^2 \le 4,\ y \ge 0$, positivt orienterad. Det betyder att $\gamma$ genomlöps så att $D$ hela tiden ligger till vänster: den yttre halvcirkeln genomlöps moturs och den inre medurs. I denna kurvintegral är alltså vektorfältet plant och ges av

$$
\mathbf{F}(x, y) = \begin{bmatrix} e^{x^2} - 2x^2 y \\ 2x + xy^2 + \cos(y^3) \end{bmatrix}.
$$
