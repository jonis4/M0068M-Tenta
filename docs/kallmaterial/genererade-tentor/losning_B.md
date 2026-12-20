---
title: "Lösningsförslag – övningstenta B"
subtitle: "Skrivet efter mönstret i Strömbergs handskrivna lösningar (maj och augusti 2026). Alla svar är kontrollerade i verifiering/kontroll_B.py."
lang: sv
---

## Snabbsvar

| Uppg. | Svar |
|---|---|
| 1 | $f_{\max} = f(3, 3) = 6$, $f_{\min} = f(1, 2) = -3$ |
| 2a | $\mathbf{u} = \frac{1}{5}(3, -4)$, minsta värdet $-\frac{5}{e}$ |
| 2b | $z = \frac{4y - 3x}{e}$ |
| 2c | $f(0{,}9;\ 2{,}1) \approx \frac{5{,}7}{e} \approx 2{,}10$ |
| 3a | $\gamma$ är sluten och begränsad ($x^2 + y^2 \le 6$ på $\gamma$) och $f$ är kontinuerlig (extremvärdessatsen) |
| 3b | $f_{\max} = f(1, 1) = f(-1, -1) = 1$, $f_{\min} = f(\sqrt3, -\sqrt3) = f(-\sqrt3, \sqrt3) = -3$ |
| 4a | $\frac{9\pi(8\sqrt2 - 7)}{2}$ v.e. |
| 4b | $\frac{189\pi}{4}$ m.e. |
| 5a | Inte konservativt ($Q_x - P_y = 3x^2 + 3y^2 + 2$) |
| 5b | $\frac{279\pi}{4}$ |
| 6a | Någon annan sorts yta: en rotationsparaboloid ($z = 4 - x^2 - y^2$, öppen nedåt) |
| 6b | $\hat{\mathbf{N}}\, dS = (2r^2\cos\theta,\ 2r^2\sin\theta,\ r)\, dr\, d\theta$ |
| 6c | $\frac{68\pi}{3}$ |

***

## Uppgift 1

$K$ är triangeln med hörnen $(0, 0)$, $(0, 3)$ och $(3, 3)$.

$$
f(x, y) = 3x^2 - 2xy + y^2 - 2x - 2y
$$

**1. Inre kritiska punkter**

$$
\begin{cases} f_1 = 0 \\ f_2 = 0 \end{cases}
\iff
\begin{cases} 6x - 2y - 2 = 0 \\ -2x + 2y - 2 = 0 \end{cases}
\iff
\begin{cases} 4x - 4 = 0 \\ y = x + 1 \end{cases}
\iff (x, y) = (1, 2)
$$

Detta är en inre punkt, eftersom $0 < 1 < 2 < 3$. $f(1, 2) = 3 - 4 + 4 - 2 - 4 = -3$.

**2.** Singulära punkter saknas.

**3. Randgenomsökning:** $\partial K = \gamma_1 \cup \gamma_2 \cup \gamma_3$.

- $\gamma_1$: $x = 0$, $0 \le y \le 3$. $f(0, y) = y^2 - 2y = (y - 1)^2 - 1$. Minst för $y = 1$. *Intressanta punkter:* $(0, 1)$, $(0, 0)$ och $(0, 3)$.
- $\gamma_2$: $y = 3$, $0 \le x \le 3$. $f(x, 3) = 3x^2 - 8x + 3$, med derivatan $6x - 8 = 0$ för $x = \frac43$. *Intressanta punkter:* $\left( \frac43, 3 \right)$, $(0, 3)$ och $(3, 3)$.
- $\gamma_3$: $y = x$, $0 \le x \le 3$. $f(x, x) = 2x^2 - 4x = 2(x - 1)^2 - 2$. Minst för $x = 1$. *Intressanta punkter:* $(1, 1)$, $(0, 0)$ och $(3, 3)$.

Tabell över de intressanta punkterna:

| $(x, y)$ | $f(x, y)$ | |
|---|---|---|
| $(1, 2)$ | $-3$ | ← minst |
| $(0, 0)$ | $0$ | |
| $(0, 3)$ | $3$ | |
| $(3, 3)$ | $6$ | ← störst |
| $(0, 1)$ | $-1$ | |
| $\left( \frac43, 3 \right)$ | $-\frac73$ | |
| $(1, 1)$ | $-2$ | |

> **Svar:** Det största värdet är $f(3, 3) = 6$, det minsta är $f(1, 2) = -3$.

## Uppgift 2

$$
f_1 = 2xe^{-x} - (x^2 + y^2)e^{-x} = (2x - x^2 - y^2)e^{-x}, \qquad f_2 = 2ye^{-x}
$$

**a)**

$$
\nabla f(1, 2) = \begin{bmatrix} (2 - 1 - 4)e^{-1} \\ 4e^{-1} \end{bmatrix} = \frac{1}{e}\begin{bmatrix} -3 \\ 4 \end{bmatrix}, \qquad \lVert \nabla f(1, 2) \rVert = \frac{5}{e}
$$

Det minsta värdet hos $D_{\mathbf{u}} f(1, 2) = \nabla f(1, 2) \cdot \mathbf{u}$ fås för

$$
\mathbf{u} = -\frac{1}{\lVert \nabla f(1, 2) \rVert}\nabla f(1, 2) = \frac{1}{5}\begin{bmatrix} 3 \\ -4 \end{bmatrix},
$$

och detta minsta värde är $-\lVert \nabla f(1, 2) \rVert = -\dfrac{5}{e}$.

**b)** I punkten är $f(1, 2) = 5e^{-1} = \frac{5}{e}$. Tangentplanet till ytan $z = f(x, y)$ är

$$
z = f(1, 2) + f_1(1, 2)(x - 1) + f_2(1, 2)(y - 2) = \frac{5}{e} - \frac{3}{e}(x - 1) + \frac{4}{e}(y - 2),
$$

alltså

$$
z = \frac{4y - 3x}{e} \qquad (\text{eller } 3x - 4y + ez = 0).
$$

(Planet går genom origo.)

**c)** Linjär approximation är att ersätta $f$ med tangentplanet nära $(1, 2)$:

$$
f(0{,}9;\ 2{,}1) \approx \frac{4 \cdot 2{,}1 - 3 \cdot 0{,}9}{e} = \frac{8{,}4 - 2{,}7}{e} = \frac{5{,}7}{e} \approx 2{,}10.
$$

(Det exakta värdet är $5{,}22\,e^{-0{,}9} \approx 2{,}12$.)

## Uppgift 3

**a)** Eftersom $xy \ge -\frac12(x^2 + y^2)$ gäller för punkter på $\gamma$ att

$$
3 = x^2 + xy + y^2 \ge \frac12(x^2 + y^2), \quad \text{dvs} \quad x^2 + y^2 \le 6.
$$

$\gamma$ är alltså begränsad. Den är också sluten (en nivåkurva till en kontinuerlig funktion). $f$ är kontinuerlig, så enligt extremvärdessatsen antar $f$ både ett största och ett minsta värde på $\gamma$.

**b)** Sätt $g(x, y) = x^2 + xy + y^2 - 3$. Eftersom $\nabla g = \begin{bmatrix} 2x + y \\ x + 2y \end{bmatrix}$ bara är nollvektorn i origo, som inte ligger på $\gamma$, antas extremvärdena i punkter där $\nabla f = \lambda\nabla g$:

$$
\begin{cases} y = \lambda(2x + y) & (1) \\ x = \lambda(x + 2y) & (2) \\ x^2 + xy + y^2 = 3 & (3) \end{cases}
$$

$\lambda = 0$ ger $x = y = 0$, som strider mot (3). Alltså är $\lambda \ne 0$, och vi kan eliminera $\lambda$ genom att korsmultiplicera (1) och (2):

$$
y(x + 2y) = x(2x + y) \iff 2y^2 = 2x^2 \iff y = \pm x.
$$

- $y = x$: (3) ger $3x^2 = 3$, $x = \pm 1$. *Intressanta punkter:* $(1, 1)$ och $(-1, -1)$.
- $y = -x$: (3) ger $x^2 = 3$, $x = \pm\sqrt3$. *Intressanta punkter:* $(\sqrt3, -\sqrt3)$ och $(-\sqrt3, \sqrt3)$.

| $(x, y)$ | $f(x, y) = xy$ | |
|---|---|---|
| $(1, 1)$, $(-1, -1)$ | $1$ | ← störst |
| $(\sqrt3, -\sqrt3)$, $(-\sqrt3, \sqrt3)$ | $-3$ | ← minst |

> **Svar:** Det största värdet är $f(1, 1) = f(-1, -1) = 1$, det minsta är $f(\sqrt3, -\sqrt3) = f(-\sqrt3, \sqrt3) = -3$.

## Uppgift 4

Skärningen mellan sfären och paraboloiden: sätt in $z = \frac{x^2 + y^2}{3}$, alltså $x^2 + y^2 = 3z$, i sfärens ekvation:

$$
3z + z^2 = 18 \iff z^2 + 3z - 18 = 0 \iff (z + 6)(z - 3) = 0.
$$

Eftersom $z \ge 0$ på paraboloiden är $z = 3$, och då är $x^2 + y^2 = 9 = 3^2$. Projektionen av $K$ på $xy$-planet är alltså cirkelskivan $E:\ x^2 + y^2 \le 3^2$.

**a)**

$$
\begin{aligned}
\operatorname{vol}(K) &= \iint_E \left( \int_{z = (x^2 + y^2)/3}^{z = \sqrt{18 - x^2 - y^2}} dz \right) dx\, dy
= \iint_{\substack{0 \le r \le 3 \\ 0 \le \theta \le 2\pi}} \left( \sqrt{18 - r^2} - \frac{r^2}{3} \right) r\, dr\, d\theta \\
&= 2\pi \left[ -\frac13 (18 - r^2)^{3/2} - \frac{r^4}{12} \right]_0^3
= 2\pi \left( -\frac{27}{3} - \frac{81}{12} + \frac{18^{3/2}}{3} \right)
\end{aligned}
$$

för att

$$
\int r\sqrt{18 - r^2}\, dr = \left[ \begin{array}{l} u = 18 - r^2 \\ du = -2r\, dr \end{array} \right] = -\frac12 \int u^{1/2}\, du = -\frac13 u^{3/2} + C.
$$

Vidare är $9^{3/2} = 27$ och $18^{3/2} = 18 \cdot 3\sqrt2 = 54\sqrt2$, så att

$$
\operatorname{vol}(K) = 2\pi \left( 18\sqrt2 - 9 - \frac{27}{4} \right) = 2\pi \left( 18\sqrt2 - \frac{63}{4} \right) = \frac{9\pi(8\sqrt2 - 7)}{2} \text{ v.e.}
$$

**b)**

$$
\begin{aligned}
m &= \iint_E \left( \int_{z = (x^2 + y^2)/3}^{z = \sqrt{18 - x^2 - y^2}} z\, dz \right) dx\, dy
= \iint_E \frac12 \left( 18 - x^2 - y^2 - \frac{(x^2 + y^2)^2}{9} \right) dx\, dy \\
&= \frac12 \iint_{\substack{0 \le r \le 3 \\ 0 \le \theta \le 2\pi}} \left( 18 - r^2 - \frac{r^4}{9} \right) r\, dr\, d\theta
= \pi \left[ 9r^2 - \frac{r^4}{4} - \frac{r^6}{54} \right]_0^3 \\
&= \pi\left( 81 - \frac{81}{4} - \frac{27}{2} \right) = \frac{189\pi}{4} \text{ m.e.}
\end{aligned}
$$

## Uppgift 5

**a)** $\mathbf{F} = \begin{bmatrix} P \\ Q \end{bmatrix}$

$$
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = (\cos x + 3x^2 + 2) - (\cos x - 3y^2) = 3x^2 + 3y^2 + 2,
$$

vilket *inte* är konstant $= 0$. Därför är $\mathbf{F}$ *inte* konservativt.

**b)** Vi sluter integrationsvägen med sträckan $\sigma$ på $x$-axeln från $(-3, 0)$ till $(3, 0)$. Då är $\partial D = \gamma + \sigma$, där $D$ är den övre halvcirkelskivan med radie 3, och enligt Greens sats är

$$
\begin{aligned}
(\ast) \qquad \oint_{\gamma + \sigma} P\, dx + Q\, dy &= \iint_D (3x^2 + 3y^2 + 2)\, dA = \iint_{\substack{0 \le r \le 3 \\ 0 \le \theta \le \pi}} (3r^2 + 2)\, r\, dr\, d\theta \\
&= \pi \left[ \frac{3r^4}{4} + r^2 \right]_0^3 = \pi\left( \frac{243}{4} + 9 \right) = \frac{279\pi}{4}
\end{aligned}
$$

$$
\text{VL}(\ast) = \underbrace{\int_\gamma P\, dx + Q\, dy}_{\text{söks!}} + \underbrace{\int_\sigma P\, dx + Q\, dy}_{= 0}
$$

På $\sigma$ är $y = 0$ och $dy = 0$, och $P(x, 0) = 0$, så integralen längs $\sigma$ är $0$. Alltså är

$$
\int_\gamma P\, dx + Q\, dy = \frac{279\pi}{4}.
$$

## Uppgift 6

**a)** $x^2 + y^2 = r^2$ och $z = 4 - r^2$, så $Y$ ligger på ytan $z = 4 - x^2 - y^2$. $Y$ är alltså ingen av de tre uppräknade ytorna utan en (nedåtöppen) rotationsparaboloid med toppen i $(0, 0, 4)$, och eftersom $0 < r < 2$ är $0 < z < 4$. Ytan är den del av paraboloiden som ligger ovanför $xy$-planet.

**b)**

$$
\mathbf{R}(r, \theta) = \begin{bmatrix} r\cos\theta \\ r\sin\theta \\ 4 - r^2 \end{bmatrix}, \qquad
\frac{\partial\mathbf{R}}{\partial r} \times \frac{\partial\mathbf{R}}{\partial\theta} = \begin{bmatrix} \cos\theta \\ \sin\theta \\ -2r \end{bmatrix} \times \begin{bmatrix} -r\sin\theta \\ r\cos\theta \\ 0 \end{bmatrix} = \begin{bmatrix} 2r^2\cos\theta \\ 2r^2\sin\theta \\ r \end{bmatrix}
$$

Tredje komponenten $r > 0$, så orienteringen är den rätta:

$$
\hat{\mathbf{N}}\, dS = \begin{bmatrix} 2r^2\cos\theta \\ 2r^2\sin\theta \\ r \end{bmatrix} dr\, d\theta.
$$

**c)** Med $\mathbf{F} = \begin{bmatrix} xz \\ y \\ 1 \end{bmatrix}$ är, på $Y$,

$$
\mathbf{F} = \begin{bmatrix} r\cos\theta\,(4 - r^2) \\ r\sin\theta \\ 1 \end{bmatrix}
$$

och

$$
\begin{aligned}
\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS &= \iint_{\substack{0 \le r \le 2 \\ 0 \le \theta \le 2\pi}} \left( 2r^3(4 - r^2)\cos^2\theta + 2r^3\sin^2\theta + r \right) dr\, d\theta \\
&= \int_0^2 2r^3(4 - r^2)\, dr \cdot \int_0^{2\pi} \cos^2\theta\, d\theta + \int_0^2 2r^3\, dr \cdot \int_0^{2\pi} \sin^2\theta\, d\theta \\
&\qquad + \int_0^2 r\, dr \cdot 2\pi \\
&= \left[ 2r^4 - \frac{r^6}{3} \right]_0^2 \cdot \pi + 8 \cdot \pi + 2 \cdot 2\pi = \frac{32\pi}{3} + 8\pi + 4\pi = \frac{68\pi}{3}
\end{aligned}
$$

för att $\displaystyle\int_0^{2\pi} \cos^2\theta\, d\theta = \int_0^{2\pi} \sin^2\theta\, d\theta = \pi$.
