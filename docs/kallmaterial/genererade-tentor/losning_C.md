---
title: "Lösningsförslag – övningstenta C"
subtitle: "Skrivet efter mönstret i Strömbergs handskrivna lösningar (maj och augusti 2026). Alla svar är kontrollerade i verifiering/kontroll_C.py."
lang: sv
---

## Snabbsvar

| Uppg. | Svar |
|---|---|
| 1 | $f_{\max} = f(1, \pm\sqrt3) = 1$, $f_{\min} = f(\frac32, 0) = -\frac94$ |
| 2a | $h_r = h_x \frac{x}{\sqrt{x^2 + y^2}} + h_y \frac{y}{\sqrt{x^2 + y^2}}$, $\; h_\theta = -y\, h_x + x\, h_y$ |
| 2b | $\partial h/\partial x = \frac{4}{25}$ m/m, $\; \partial h/\partial y = \frac{3}{25}$ m/m |
| 2c | $\mathbf{u} = \frac15(4, 3)$, riktningsderivatan $\frac15$ m/m (20 % lutning) |
| 3a | $\frac32$ |
| 3b | $64\pi$ |
| 4 | $5\pi - 3$ |
| 5 | Flödet genom $Y$ är $\frac{45\pi}{2}$ |
| 6a | $\operatorname{rot}\mathbf{F} = (2, 1, 3)$ |
| 6b | $16\pi$ |

***

## Uppgift 1

$$
K:\ x^2 + y^2 \le 4, \quad x \ge 0 \qquad f(x, y) = xy^2 + x^2 - 3x
$$

**i) Inre kritiska punkter**

$$
\begin{cases} f_1 = 0 \\ f_2 = 0 \end{cases}
\iff
\begin{cases} y^2 + 2x - 3 = 0 \\ 2xy = 0 \end{cases}
$$

Den andra ekvationen ger $x = 0$ eller $y = 0$.

- $x = 0$ ger $y^2 = 3$, alltså $(0, \pm\sqrt3)$. De punkterna ligger på randen ($x = 0$) och behandlas där.
- $y = 0$ ger $2x - 3 = 0$, alltså $\left( \frac32, 0 \right)$. Det är en inre punkt, eftersom $\frac94 < 4$ och $\frac32 > 0$.

$f\left( \frac32, 0 \right) = \frac94 - \frac92 = -\frac94$.

**ii)** Singulära punkter saknas.

**iii) Randen:** $\partial K = \gamma_1 \cup \gamma_2$, där $\gamma_1$ är halvcirkelbågen och $\gamma_2$ är sträckan på $y$-axeln.

Längs $\gamma_1$ är $y^2 = 4 - x^2$ och $0 \le x \le 2$, varför

$$
f(x, y) = x(4 - x^2) + x^2 - 3x = -x^3 + x^2 + x =: g(x).
$$

$g'(x) = -3x^2 + 2x + 1 = -(3x + 1)(x - 1)$, som är noll för $x = 1$ i intervallet. Där är $y^2 = 3$.

*Intressanta punkter:* $(1, \pm\sqrt3)$ med $g(1) = 1$, samt ändpunkterna $(0, \pm 2)$ med $g(0) = 0$ och $(2, 0)$ med $g(2) = -2$.

Längs $\gamma_2$ är $x = 0$, $-2 \le y \le 2$, och $f(0, y) = 0$.

*Intressanta punkter:* hela sträckan, där $f = 0$.

| $(x, y)$ | $f(x, y)$ | |
|---|---|---|
| $\left( \frac32, 0 \right)$ | $-\frac94$ | ← minst |
| $(1, \pm\sqrt3)$ | $1$ | ← störst |
| $(2, 0)$ | $-2$ | |
| $(0, y)$, $-2 \le y \le 2$ | $0$ | |

> **Svar:** Det största värdet är $f(1, \pm\sqrt3) = 1$, det minsta är $f\left( \frac32, 0 \right) = -\frac94$.

## Uppgift 2

**a)**

$$
h = f(x, y) = f(r\cos\theta, r\sin\theta), \qquad \begin{cases} x = r\cos\theta \\ y = r\sin\theta \end{cases}
$$

$$
\begin{aligned}
(1) \quad \frac{\partial h}{\partial r} &= \frac{\partial h}{\partial x}\cos\theta + \frac{\partial h}{\partial y}\sin\theta = \frac{\partial h}{\partial x} \cdot \frac{x}{\sqrt{x^2 + y^2}} + \frac{\partial h}{\partial y} \cdot \frac{y}{\sqrt{x^2 + y^2}} \\[2mm]
(2) \quad \frac{\partial h}{\partial\theta} &= \frac{\partial h}{\partial x}(-r\sin\theta) + \frac{\partial h}{\partial y}\, r\cos\theta = -\frac{\partial h}{\partial x} \cdot y + \frac{\partial h}{\partial y} \cdot x
\end{aligned}
$$

**b)** I $P:\ (x, y) = (-3, 4)$ är $\sqrt{x^2 + y^2} = 5$. Enligt (1) och (2):

$$
\begin{cases}
0 = \dfrac{\partial h}{\partial x} \cdot \dfrac{-3}{5} + \dfrac{\partial h}{\partial y} \cdot \dfrac{4}{5} \\[3mm]
-1 = -\dfrac{\partial h}{\partial x} \cdot 4 + \dfrac{\partial h}{\partial y} \cdot (-3)
\end{cases}
\iff
\begin{cases}
3\dfrac{\partial h}{\partial x} = 4\dfrac{\partial h}{\partial y} \\[3mm]
4\dfrac{\partial h}{\partial x} + 3\dfrac{\partial h}{\partial y} = 1
\end{cases}
$$

Insättning av $\frac{\partial h}{\partial x} = \frac43 \frac{\partial h}{\partial y}$ i den andra ekvationen ger $\frac{25}{3}\frac{\partial h}{\partial y} = 1$, alltså

$$
\boxed{\frac{\partial h}{\partial y} = \frac{3}{25}\ \mathrm{m/m}}, \qquad \boxed{\frac{\partial h}{\partial x} = \frac{4}{25}\ \mathrm{m/m}}
$$

(m/m: meter höjdökning per meter i sidled. Uppgiften om $h = 120$ m behövs inte.)

**c)** Höjden ökar snabbast i gradientens riktning:

$$
\nabla h(P) = \frac{1}{25}\begin{bmatrix} 4 \\ 3 \end{bmatrix}, \qquad \lVert \nabla h(P) \rVert = \frac{5}{25} = \frac15, \qquad \mathbf{u} = \frac15\begin{bmatrix} 4 \\ 3 \end{bmatrix}
$$

Riktningsderivatan i den riktningen är $\lVert \nabla h(P) \rVert = \frac15$ m/m, alltså 20 % lutning. (Riktningen är vinkelrät mot ortsvektorn $\overrightarrow{OP} = (-3, 4)$, vilket stämmer med att $\partial h/\partial r = 0$.)

## Uppgift 3

**a)** $\Omega$ ligger mellan $x = 1$, $x = 2$, $x$-axeln och hyperbeln $y = \frac{\pi}{2x}$. Vi integrerar först med avseende på $y$, eftersom $\int x^2\sin(xy)\, dy = -x\cos(xy)$:

$$
\begin{aligned}
\iint_\Omega x^2\sin(xy)\, dA &= \int_{x=1}^{x=2} \left( \int_{y=0}^{y=\pi/(2x)} x^2\sin(xy)\, dy \right) dx \\
&= \int_1^2 \Big[ -x\cos(xy) \Big]_{y=0}^{y=\pi/(2x)} dx \\
&= \int_1^2 \left( -x\cos\frac{\pi}{2} + x \right) dx = \int_1^2 x\, dx = \left[ \frac{x^2}{2} \right]_1^2 = \frac32
\end{aligned}
$$

**b)** Skärningen mellan paraboloiderna:

$$
x^2 + y^2 = 8 - x^2 - y^2 \iff x^2 + y^2 = 2^2,
$$

så projektionen av $D$ är cirkelskivan $E$ med radie 2.

Termen $x^3 e^{yz}$ är udda i $x$, och $D$ ligger spegelsymmetriskt kring planet $x = 0$ ($yz$-planet). Därför är dess integral $0$, och

$$
\begin{aligned}
\iiint_D \left( z + x^3 e^{yz} \right) dV &= \iiint_D z\, dV = \iint_E \left( \int_{z = x^2 + y^2}^{z = 8 - x^2 - y^2} z\, dz \right) dx\, dy \\
&= \iint_E \frac{(8 - r^2)^2 - r^4}{2}\, dA = \iint_E (32 - 8r^2)\, dA \\
&= 8\iint_{\substack{0 \le r \le 2 \\ 0 \le \theta \le 2\pi}} (4 - r^2)\, r\, dr\, d\theta = 8 \cdot 2\pi \cdot \left[ 2r^2 - \frac{r^4}{4} \right]_0^2 = 64\pi
\end{aligned}
$$

## Uppgift 4

Låt $D$ vara cirkelsektorn $x^2 + y^2 \le 4$, $0 \le x \le y$, alltså $\frac{\pi}{4} \le \theta \le \frac{\pi}{2}$ och $0 \le r \le 2$ i polära koordinater. $\gamma = \partial D$ är moturs orienterad. Med Greens sats:

$$
\oint_{\gamma = \partial D} \left( x^2 e^x - y^3 \right) dx + \left( 2x^3 + x + y\sin y \right) dy
= \iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dA
$$

där

$$
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{\partial}{\partial x}\left( 2x^3 + x + y\sin y \right) - \frac{\partial}{\partial y}\left( x^2 e^x - y^3 \right) = 6x^2 + 1 + 3y^2.
$$

($x^2 e^x$ beror bara på $x$ och $y\sin y$ bara på $y$, så de försvinner.) Med

$$
6\cos^2\theta + 3\sin^2\theta = 3 + 3\cos^2\theta = \frac92 + \frac32\cos 2\theta
$$

får vi

$$
\begin{aligned}
\oint_\gamma \mathbf{F} \cdot d\mathbf{r} &= \iint_{\substack{0 \le r \le 2 \\ \pi/4 \le \theta \le \pi/2}} \left( r^2\left( \frac92 + \frac32\cos 2\theta \right) + 1 \right) r\, dr\, d\theta \\
&= \int_0^2 r^3\, dr \cdot \int_{\pi/4}^{\pi/2} \left( \frac92 + \frac32\cos 2\theta \right) d\theta + \int_0^2 r\, dr \cdot \int_{\pi/4}^{\pi/2} d\theta \\
&= 4 \cdot \left[ \frac{9\theta}{2} + \frac34\sin 2\theta \right]_{\pi/4}^{\pi/2} + 2 \cdot \frac{\pi}{4}
= 4\left( \frac{9\pi}{8} - \frac34 \right) + \frac{\pi}{2} = 5\pi - 3
\end{aligned}
$$

## Uppgift 5

För att kunna använda Gauss sats sluter vi ytan med "botten" $B:\ x^2 + y^2 \le 3^2,\ z = 0$.

Låt $K:\ 0 \le z \le 3 - \sqrt{x^2 + y^2}$. Då är $\partial K = Y \cup B$, orienterad med utåtpekande normal $\hat{\mathbf{N}}$, som pekar snett uppåt på $Y$ och nedåt på $B$. Enligt Gauss sats är

$$
(\ast) \qquad \underbrace{\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS}_{\text{söks}} = \underbrace{\iiint_K \operatorname{div}\mathbf{F}\, dV}_{(1)} - \underbrace{\iint_B \mathbf{F} \cdot \hat{\mathbf{N}}\, dS}_{(2)}
$$

**(1)** $ye^z$ beror inte på $x$ och $x^2 + \sin z$ beror inte på $y$, så $\operatorname{div}\mathbf{F} = 0 + 0 + 2z = 2z$. Med $E:\ x^2 + y^2 \le 3^2$:

$$
\begin{aligned}
\iiint_K 2z\, dV &= \iint_E \Big[ z^2 \Big]_0^{3 - \sqrt{x^2 + y^2}} dx\, dy = \iint_{\substack{0 \le r \le 3 \\ 0 \le \theta \le 2\pi}} (3 - r)^2\, r\, dr\, d\theta \\
&= 2\pi \int_0^3 (9r - 6r^2 + r^3)\, dr = 2\pi \left[ \frac{9r^2}{2} - 2r^3 + \frac{r^4}{4} \right]_0^3 \\
&= 2\pi\left( \frac{81}{2} - 54 + \frac{81}{4} \right) = \frac{27\pi}{2}
\end{aligned}
$$

**(2)** På $B$ är $z = 0$ och $\hat{\mathbf{N}} = \begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix}$, så $\mathbf{F} \cdot \hat{\mathbf{N}} = -(0^2 + 1) = -1$ och

$$
\iint_B \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = -\pi \cdot 3^2 = -9\pi.
$$

Till sist är, enligt $(\ast)$,

$$
\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \frac{27\pi}{2} + 9\pi = \frac{45\pi}{2}.
$$

## Uppgift 6

**a)**

$$
\operatorname{rot}\mathbf{F} = \begin{bmatrix} \partial F_3/\partial y - \partial F_2/\partial z \\ \partial F_1/\partial z - \partial F_3/\partial x \\ \partial F_2/\partial x - \partial F_1/\partial y \end{bmatrix} = \begin{bmatrix} 2 - 0 \\ 1 - 0 \\ 3 - 0 \end{bmatrix} = \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix}
$$

($e^{x^2}$, $\sin(y^3)$ och $\cos z$ beror var och en bara på "sin egen" variabel och bidrar inte.)

**b)** $\gamma$ är randen till den del $S$ av planet $z = 3 - y$ som ligger innanför cylindern, alltså ovanför cirkelskivan $E:\ x^2 + y^2 \le 2^2$. Kurvan är moturs orienterad sett ovanifrån, så $S$ ska orienteras med uppåtpekande normal:

$$
\hat{\mathbf{N}}\, dS = \begin{bmatrix} -\partial z/\partial x \\ -\partial z/\partial y \\ 1 \end{bmatrix} dx\, dy = \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} dx\, dy
$$

Enligt Stokes sats är

$$
\oint_\gamma \mathbf{F} \cdot d\mathbf{r} = \iint_S \operatorname{rot}\mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \iint_E \begin{bmatrix} 2 \\ 1 \\ 3 \end{bmatrix} \cdot \begin{bmatrix} 0 \\ 1 \\ 1 \end{bmatrix} dx\, dy = \iint_E 4\, dx\, dy = 4 \cdot \pi \cdot 2^2 = 16\pi.
$$
