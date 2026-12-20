# AI_C: andra granskningen (steg 6 och 9)
Granskare: G6, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

## AI_C_u1
**Eget svar ur lösningen (skrivet före del 2):**
- (hela): största värde $f(1, \pm\sqrt3) = 1$, minsta värde $f\left(\tfrac32, 0\right) = -\tfrac94$. Egen kontroll (sympy): inre kritisk punkt $(\tfrac32, 0)$ med $f = -\tfrac94$; på halvcirkeln $g(x) = -x^3 + x^2 + x$, $g'(x) = 0$ i $x = 1$ (och $x = -\tfrac13$ utanför intervallet), $g(0) = 0$, $g(1) = 1$, $g(2) = -2$; på sträckan $x = 0$ är $f = 0$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | `[1, -9/4]` = [max, min]. Både max och min med punkter finns i korrekt_md. |

**Kapitel:** OK (14.2 huvud: kompakt område med inre punkt och rand; bivillkorsregeln 14.3/14.2 gäller inte, uppgiften gäller ett område)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u1 svar=OK kapitel=OK titel=OK

## AI_C_u2
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\dfrac{\partial h}{\partial r} = \dfrac{x\,h_x + y\,h_y}{\sqrt{x^2+y^2}}$, $\dfrac{\partial h}{\partial\theta} = -y\,h_x + x\,h_y$
- b: $\dfrac{\partial h}{\partial x} = \dfrac{4}{25}$ m/m, $\dfrac{\partial h}{\partial y} = \dfrac{3}{25}$ m/m. Egen kontroll (sympy): systemet $-3h_x + 4h_y = 0$, $-4h_x - 3h_y = -1$ ger $(h_x, h_y) = (\tfrac{4}{25}, \tfrac{3}{25})$; dessutom $\nabla h(P)\cdot(-3,4) = 0$, i linje med $h_r = 0$.
- c: enhetsvektorn $\mathbf u = \tfrac15(4, 3)$; riktningsderivatan $\lVert\nabla h(P)\rVert = \tfrac15$ m/m

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | Utdraget är högerleden i (1) och (2) (utan vänsterled), i rätt ordning $h_r$, $h_\theta$. `None` för ett uttryck i abstrakta derivator är rimligt, men hör strängt taget inte till de uppräknade fallen (visa att, typning, formulering); ingen felaktighet. |
| b | ja | ja | ja | ja | `[4/25, 3/25]` = $[h_x, h_y]$, samma ordning som korrekt_md (lösningen anger $h_y$ först, men värdena stämmer). Enheten m/m finns med. |
| c | ja | ja | ja | ja | Uppgiften kräver enhetsvektor: $\tfrac15(4,3)$ är enhetsvektor. Båda delsvaren (riktning och riktningsderivata) finns med. |

**Kapitel:** OK (13.5 huvud för a, b; 13.7 också för c, syns i lösningen; alla delar täckta)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u2 svar=OK kapitel=OK titel=OK

## AI_C_u3
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\dfrac32$. Egen kontroll (sympy): $\int_1^2\int_0^{\pi/(2x)} x^2\sin(xy)\,dy\,dx = \int_1^2 x\,dx = \tfrac32$.
- b: $64\pi$. Egen kontroll (sympy): termen $x^3e^{yz}$ är udda i $x$ och $D$ är symmetriskt i $x$, så den ger $0$; $\int_0^{2\pi}\int_0^2 \left(\int_{r^2}^{8-r^2} z\,dz\right) r\,dr\,d\theta = 2\pi\int_0^2(32 - 8r^2)r\,dr = 64\pi$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |

**Kapitel:** OK (15.2 huvud för a; b täcks av 15.5 och 15.4 som båda syns i lösningen. Polära koordinater används i dubbelintegralen över projektionen efter att $z$ integrerats, så 15.4 enligt praxis snarare än 15.6.)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u3 svar=OK kapitel=OK titel=OK

## AI_C_u4
**Eget svar ur lösningen (skrivet före del 2):**
- (hela): $5\pi - 3$. Egen kontroll (sympy): $Q_x - P_y = 6x^2 + 1 + 3y^2$; sektorn $0 \le x \le y$, $x^2+y^2 \le 4$ är $\tfrac\pi4 \le \theta \le \tfrac\pi2$, $0 \le r \le 2$; $\int_{\pi/4}^{\pi/2}\int_0^2 \big(r^2(6\cos^2\theta + 3\sin^2\theta) + 1\big)r\,dr\,d\theta = 5\pi - 3$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK (17.3 huvud, 15.4 också, polära koordinater syns i lösningen)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u4 svar=OK kapitel=OK titel=OK

## AI_C_u5
**Eget svar ur lösningen (skrivet före del 2):**
- (hela): $\dfrac{45\pi}{2}$. Egen kontroll (sympy): $\operatorname{div}\mathbf F = 2z$, $\iiint_K 2z\,dV = \tfrac{27\pi}{2}$; bottenskivan med normal $(0,0,-1)$ ger $\mathbf F\cdot\hat{\mathbf N} = -1$ och flödet $-9\pi$; alltså $\tfrac{27\pi}{2} + 9\pi = \tfrac{45\pi}{2}$. Oberoende direkt beräkning över konen med $\mathbf r(r,\theta) = (r\cos\theta, r\sin\theta, 3 - r)$, $\mathbf r_r\times\mathbf r_\theta = (r\cos\theta, r\sin\theta, r)$ (tredje komponent positiv, rätt orientering), ger också $\tfrac{45\pi}{2}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK (17.4 huvud; 15.5, 15.4 och 16.6 syns alla i lösningen: $z$ innerst, polära koordinater över skivan, bottenflödet räknat direkt)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u5 svar=OK kapitel=OK titel=OK

## AI_C_u6
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\operatorname{rot}\mathbf F = (2, 1, 3)$ (kontrollerat med sympy)
- b: $16\pi$. Egen kontroll: $S$: $z = 3 - y$ över $x^2+y^2 \le 4$, uppåtnormal $\hat{\mathbf N}\,dS = (0, 1, 1)\,dx\,dy$, $(2,1,3)\cdot(0,1,1) = 4$, $4\cdot 4\pi = 16\pi$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |

**Kapitel:** OK (17.5 huvud för b; 17.1 också för a, rotationen efterfrågas; 16.6 också för b, flödet av rot F räknas direkt med $\hat{\mathbf N}\,dS$)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_C_u6 svar=OK kapitel=OK titel=OK
