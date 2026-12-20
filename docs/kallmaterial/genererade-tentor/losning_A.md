---
title: "Lösningsförslag – övningstenta A"
subtitle: "Skrivet efter mönstret i Strömbergs handskrivna lösningar (maj och augusti 2026). Alla svar är kontrollerade i verifiering/kontroll_A.py."
lang: sv
---

## Snabbsvar

| Uppg. | Svar |
|---|---|
| 1 | $f_{\max} = f(\pm 2, 0) = 16$, $f_{\min} = f(0, 3) = -9$ |
| 2a | $\mathbf{u} = \frac{1}{5}(3, 4)$, största värdet $5$ |
| 2b | $(0, 0)$ lokal maxpunkt, $(\frac12, \frac34)$ sadelpunkt |
| 3a | $\frac{2(1 + \sin 3 - 4\cos 3)}{9}$ |
| 3b | $16\pi$ |
| 4 | Flödet genom $Y$ är $32\pi$ |
| 5a | $a = 2$ |
| 5b | $\varphi = x^2 y + xz^3 + 2yz$ |
| 5c | $8$ |
| 6 | $\frac{69\pi}{8}$ |

***

## Uppgift 1

$$
K:\ 4x^2 + y^2 \le 16, \quad y \ge 0 \qquad f(x, y) = 4x^2 + y^2 - 6y
$$

$K$ är den övre halvan av ellipsskivan med halvaxlarna $2$ (i $x$-led) och $4$ (i $y$-led).

**1. Inre kritiska punkter**

$$
\begin{cases} f_1 = 0 \\ f_2 = 0 \end{cases}
\iff
\begin{cases} 8x = 0 \\ 2y - 6 = 0 \end{cases}
\iff (x, y) = (0, 3)
$$

Detta är en inre punkt, eftersom $4 \cdot 0^2 + 3^2 = 9 < 16$ och $3 > 0$.

**2.** Inre singulära punkter saknas.

**3. Randgenomsökning:** $\partial K = \gamma_1 \cup \gamma_2$, där $\gamma_1$ är ellipsbågen från $(2, 0)$ via $(0, 4)$ till $(-2, 0)$ och $\gamma_2$ är sträckan på $x$-axeln.

- Längs $\gamma_1$ är $4x^2 + y^2 = 16$, $0 \le y \le 4$, och därför är
$$
f(x, y) = (4x^2 + y^2) - 6y = 16 - 6y.
$$
Det största värdet fås för $y = 0$ (och $x = \pm 2$), det minsta för $y = 4$ (och $x = 0$).

- Längs $\gamma_2$ är $y = 0$, $-2 \le x \le 2$, och
$$
f(x, 0) = 4x^2.
$$
Det minsta värdet fås för $x = 0$, det största för $x = \pm 2$.

Vi samlar de intressanta punkterna:

| $(x, y)$ | $f(x, y)$ | |
|---|---|---|
| $(0, 3)$ | $-9$ | ← minst |
| $(\pm 2, 0)$ | $16$ | ← störst |
| $(0, 4)$ | $-8$ | |
| $(0, 0)$ | $0$ | |

> **Svar:** Det största värdet är $f(\pm 2, 0) = 16$, det minsta är $f(0, 3) = -9$.

## Uppgift 2

$$
\begin{aligned}
f_1 &= 3x^2 - 6x + 3y & &\to\quad f_{11} = 6x - 6, \quad f_{12} = 3 \\
f_2 &= 3x - 2y & &\to\quad f_{22} = -2
\end{aligned}
$$

**a)**

$$
\nabla f(2, 1) = \begin{bmatrix} 12 - 12 + 3 \\ 6 - 2 \end{bmatrix} = \begin{bmatrix} 3 \\ 4 \end{bmatrix}
$$

För enhetsvektorer $\mathbf{u}$ är $D_{\mathbf{u}} f(2, 1) = \nabla f(2, 1) \cdot \mathbf{u}$. Det största värdet fås i gradientens riktning:

$$
\mathbf{u} = \frac{1}{\lVert \nabla f(2, 1) \rVert}\nabla f(2, 1) = \frac{1}{5}\begin{bmatrix} 3 \\ 4 \end{bmatrix},
$$

och detta största värde är $\lVert \nabla f(2, 1) \rVert = 5$.

**b) Kritiska punkter**

$$
\nabla f = \begin{bmatrix} 0 \\ 0 \end{bmatrix}
\iff
\begin{cases} y = \tfrac{3}{2}x \\ 3x^2 - 6x + \tfrac{9}{2}x = 0 \end{cases}
\iff
\begin{cases} y = \tfrac{3}{2}x \\ 3x\left( x - \tfrac12 \right) = 0 \end{cases}
$$

alltså $(x, y) = (0, 0)$ eller $(x, y) = \left( \tfrac12, \tfrac34 \right)$.

**$(x, y) = (0, 0)$:** $f_{11} = -6$, $f_{12} = 3$, $f_{22} = -2$.

$$
\begin{aligned}
Q(h, k) &= -6h^2 + 6hk - 2k^2 = -6(h^2 - hk) - 2k^2 \\
&= -6\left( \left( h - \tfrac{k}{2} \right)^2 - \tfrac{k^2}{4} \right) - 2k^2 \\
&= \underbrace{-6\left( h - \tfrac{k}{2} \right)^2}_{-} \underbrace{- \tfrac12 k^2}_{-}
\end{aligned}
$$

$Q$ är negativt definit, så $(0, 0)$ är en lokal maxpunkt ($f(0, 0) = 0$).

**$(x, y) = \left( \tfrac12, \tfrac34 \right)$:** $f_{11} = -3$, $f_{12} = 3$, $f_{22} = -2$.

$$
\begin{aligned}
Q(h, k) &= -3h^2 + 6hk - 2k^2 = -3(h^2 - 2hk) - 2k^2 \\
&= \underbrace{-3(h - k)^2}_{-} + \underbrace{k^2}_{+}
\end{aligned}
$$

$Q$ är indefinit ($Q(1, 0) = -3 < 0$ medan $Q(1, 1) = 1 > 0$), så $\left( \tfrac12, \tfrac34 \right)$ är en sadelpunkt.

## Uppgift 3

**a)** Med $u = x + y$, $v = 2x - y$ avbildas $\Omega$ på rektangeln $R:\ 0 \le u \le 2,\ 0 \le v \le 3$. Omvänt är

$$
x = \frac{u + v}{3}, \qquad y = \frac{2u - v}{3}.
$$

$$
\frac{\partial(u, v)}{\partial(x, y)} = \begin{vmatrix} 1 & 1 \\ 2 & -1 \end{vmatrix} = -3
\quad\Longrightarrow\quad
dA = dx\, dy = \left| \frac{\partial(x, y)}{\partial(u, v)} \right| du\, dv = \frac{1}{3}\, du\, dv
$$

$$
\begin{aligned}
\iint_\Omega x\sin(2x - y)\, dA &= \iint_R \frac{u + v}{3}\sin v \cdot \frac13\, du\, dv \\
&= \frac19 \int_{u=0}^{u=2} \left( u\int_0^3 \sin v\, dv + \int_0^3 v\sin v\, dv \right) du
\end{aligned}
$$

där

$$
\int_0^3 \sin v\, dv = 1 - \cos 3, \qquad
\int_0^3 v\sin v\, dv = \Big[ -v\cos v \Big]_0^3 + \int_0^3 \cos v\, dv = -3\cos 3 + \sin 3
$$

(partiell integration). Alltså är

$$
\begin{aligned}
\iint_\Omega x\sin(2x - y)\, dA &= \frac19 \int_0^2 \Big( u(1 - \cos 3) + \sin 3 - 3\cos 3 \Big)\, du \\
&= \frac19 \Big( 2(1 - \cos 3) + 2(\sin 3 - 3\cos 3) \Big) \\
&= \frac{2(1 + \sin 3 - 4\cos 3)}{9}
\end{aligned}
$$

**b)** Skärningen mellan konen $z = \sqrt{x^2 + y^2}$ och sfären $z = \sqrt{8 - x^2 - y^2}$:

$$
x^2 + y^2 = 8 - x^2 - y^2 \iff x^2 + y^2 = 2^2.
$$

Projektionen av $D$ på $xy$-planet är alltså cirkelskivan $E:\ x^2 + y^2 \le 2^2$.

Termen $y^3 e^{xz}$ är udda i $y$, och $D$ ligger spegelsymmetriskt kring planet $y = 0$ ($xz$-planet). Därför är

$$
\iiint_D y^3 e^{xz}\, dV = 0
$$

och

$$
\begin{aligned}
\iiint_D \left( 2z + y^3 e^{xz} \right) dV &= \iiint_D 2z\, dV
= \iint_E \left( \int_{z=\sqrt{x^2+y^2}}^{z=\sqrt{8 - x^2 - y^2}} 2z\, dz \right) dx\, dy \\
&= \iint_E \left( 8 - 2(x^2 + y^2) \right) dx\, dy
= \iint_{\substack{0 \le r \le 2 \\ 0 \le \theta \le 2\pi}} (8 - 2r^2)\, r\, dr\, d\theta \\
&= 2\pi \left[ 4r^2 - \frac{r^4}{2} \right]_0^2 = 2\pi(16 - 8) = 16\pi
\end{aligned}
$$

## Uppgift 4

För att kunna använda Gauss sats sluter vi ytan med "botten" $B:\ x^2 + y^2 \le 4,\ z = 0$.

Låt $K:\ 0 \le z \le 4 - x^2 - y^2$. Då är $\partial K = Y \cup B$, orienterad med utåtpekande normal $\hat{\mathbf{N}}$. På $Y$ pekar den utåtpekande normalen snett uppåt, alltså som i uppgiften. På $B$ pekar den nedåt.

Enligt Gauss sats är

$$
\underbrace{\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS}_{\text{söks}} + \iint_B \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \iiint_K \operatorname{div}\mathbf{F}\, dV
$$

och därför är

$$
(\ast) \qquad \iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \underbrace{\iiint_K \operatorname{div}\mathbf{F}\, dV}_{(1)} - \underbrace{\iint_B \mathbf{F} \cdot \hat{\mathbf{N}}\, dS}_{(2)}
$$

**(1)** $e^{yz}$ beror inte på $x$ och $\cos(xz)$ beror inte på $y$, så

$$
\operatorname{div}\mathbf{F} = 3x^2 + 3y^2 - 1.
$$

Med $E:\ x^2 + y^2 \le 2^2$:

$$
\begin{aligned}
\iiint_K \operatorname{div}\mathbf{F}\, dV &= \iint_E \left( \int_{z=0}^{z=4 - x^2 - y^2} (3x^2 + 3y^2 - 1)\, dz \right) dx\, dy \\
&= \iint_{\substack{0 \le r \le 2 \\ 0 \le \theta \le 2\pi}} (3r^2 - 1)(4 - r^2)\, r\, dr\, d\theta
= 2\pi \int_0^2 (13r^3 - 3r^5 - 4r)\, dr \\
&= 2\pi \left[ \frac{13r^4}{4} - \frac{r^6}{2} - 2r^2 \right]_0^2 = 2\pi(52 - 32 - 8) = 24\pi
\end{aligned}
$$

**(2)** På $B$ är $z = 0$ och $\hat{\mathbf{N}} = \begin{bmatrix} 0 \\ 0 \\ -1 \end{bmatrix}$, så

$$
\iint_B \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = \iint_E -(2 - 0)\, dA = -2 \cdot \pi \cdot 2^2 = -8\pi.
$$

Till sist är, enligt $(\ast)$,

$$
\iint_Y \mathbf{F} \cdot \hat{\mathbf{N}}\, dS = 24\pi - (-8\pi) = 32\pi.
$$

## Uppgift 5

**a)** $\mathbf{F}$ har kontinuerliga partiella derivator på hela $\mathbb{R}^3$, som är enkelt sammanhängande. $\mathbf{F}$ är därför konservativt om och endast om $\operatorname{rot}\mathbf{F} = \mathbf{0}$:

$$
\operatorname{rot}\mathbf{F} = \begin{bmatrix} \partial F_3/\partial y - \partial F_2/\partial z \\ \partial F_1/\partial z - \partial F_3/\partial x \\ \partial F_2/\partial x - \partial F_1/\partial y \end{bmatrix}
= \begin{bmatrix} 2 - a \\ 3z^2 - 3z^2 \\ 2x - 2x \end{bmatrix} = \begin{bmatrix} 2 - a \\ 0 \\ 0 \end{bmatrix}
$$

Alltså är $\mathbf{F}$ konservativt precis när $a = 2$.

**b)** Vi söker $\varphi$ med $\nabla\varphi = \mathbf{F}$ (och $a = 2$):

- $\varphi_x = 2xy + z^3$ ger $\varphi = x^2 y + xz^3 + C(y, z)$.
- $\varphi_y = x^2 + C_y = x^2 + 2z$ ger $C = 2yz + D(z)$.
- $\varphi_z = 3xz^2 + 2y + D'(z) = 3xz^2 + 2y$ ger $D'(z) = 0$.

En potential är alltså $\varphi(x, y, z) = x^2 y + xz^3 + 2yz$.

**c)** $\gamma$ börjar i $(1, 0, 0)$ ($t = 0$) och slutar i $(2, 1, 1)$ ($t = 1$). Eftersom $\mathbf{F} = \nabla\varphi$ behöver kurvan inte parametriseras:

$$
\int_\gamma \mathbf{F} \cdot d\mathbf{r} = \varphi(2, 1, 1) - \varphi(1, 0, 0) = (4 + 2 + 2) - 0 = 8.
$$

## Uppgift 6

Låt $D$ vara halvringen. $\gamma = \partial D$ är positivt orienterad, så Greens sats kan användas direkt:

$$
\oint_{\gamma = \partial D} \left( e^{x^2} - 2x^2 y \right) dx + \left( 2x + xy^2 + \cos(y^3) \right) dy
= \iint_D \left( \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} \right) dA
$$

där

$$
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = \frac{\partial}{\partial x}\left( 2x + xy^2 + \cos(y^3) \right) - \frac{\partial}{\partial y}\left( e^{x^2} - 2x^2 y \right) = 2 + y^2 + 2x^2.
$$

($e^{x^2}$ beror bara på $x$ och $\cos(y^3)$ bara på $y$, så de försvinner.) Alltså är

$$
\begin{aligned}
\oint_\gamma \mathbf{F} \cdot d\mathbf{r} &= \iint_D (2 + 2x^2 + y^2)\, dA
= \iint_{\substack{1 \le r \le 2 \\ 0 \le \theta \le \pi}} \left( 2 + r^2(2\cos^2\theta + \sin^2\theta) \right) r\, dr\, d\theta \\
&= \int_1^2 2r\, dr \cdot \int_0^\pi d\theta + \int_1^2 r^3\, dr \cdot \int_0^\pi (1 + \cos^2\theta)\, d\theta \\
&= 3 \cdot \pi + \frac{15}{4} \cdot \left( \pi + \frac{\pi}{2} \right) = 3\pi + \frac{45\pi}{8} = \frac{69\pi}{8}
\end{aligned}
$$

för att $\displaystyle\int_0^\pi \cos^2\theta\, d\theta = \int_0^\pi \frac{1 + \cos 2\theta}{2}\, d\theta = \frac{\pi}{2}$.
