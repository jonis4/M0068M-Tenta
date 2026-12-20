# AI_A: andra granskningen (steg 6 och 9)
Granskare: G1, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

## AI_A_u1
**Eget svar ur lösningen (skrivet före del 2):**
- hela: Största värdet $16$ i $(\pm 2, 0)$, minsta värdet $-9$ i $(0,3)$. (Kontroll: inre punkt $f(0,3) = 9-18 = -9$; på ellipsbågen $f = 16-6y\in[-8,16]$; på $x$-axeln $4x^2\in[0,16]$.)

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_A_u1 svar=OK kapitel=OK titel=OK

## AI_A_u2
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\nabla f(2,1) = (3,4)$; $\mathbf u = \tfrac15(3,4)$, största värdet $5$.
- b: $(0,0)$: lokalt max (Hessian $\begin{bmatrix}-6&3\\3&-2\end{bmatrix}$, det $=3>0$, $f_{11}<0$); $\left(\tfrac12,\tfrac34\right)$: sadelpunkt (Hessian $\begin{bmatrix}-3&3\\3&-2\end{bmatrix}$, det $=-3<0$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | `None` tillåtet för typning. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_A_u2 svar=OK kapitel=OK titel=OK

## AI_A_u3
**Eget svar ur lösningen (skrivet före del 2):**
- a: $u=x+y$, $v=2x-y$, $dA = \tfrac13\,du\,dv$ över $[0,2]\times[0,3]$; integralen blir $\tfrac19\big(2(1-\cos 3) + 2(\sin 3 - 3\cos 3)\big) = \dfrac{2(1+\sin 3 - 4\cos 3)}{9} \approx 1{,}1336$.
- b: $y^3e^{xz}$ udda i $y$ ger $0$; $\iiint_D 2z\,dV = \iint_{r\le 2}(8-2r^2)\,dA = 2\pi(16-8) = 16\pi$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |

**Kapitel:** FÖRSLAG (konsekvens, inte fel): b räknas genom att integrera $z$ först och sedan ta dubbelintegralen över $E$ i polära koordinater. Här har det gett 15.4 (täcks av huvudkapitlet med delar=hela), medan exakt samma mönster i M0068M_2026-05-29_u4, M0068M_2026-05-29_u6 och M0068M_2026-08-27_u3 har gett 15.6 (som också). Antingen läggs 15.6 till som också för b här, eller så behandlas mönstret som 15.4 överallt. Skäl: samma metod bör ge samma kapitel. Kapitelvalet här är i sig förenligt med praxisregeln "polära koordinater i en dubbelintegral → 15.4" och "2D-variabelbyte med jacobian → 15.4".
**Titel/kort:** OK
**Fynd:**
- Kapitel, OSÄKER: z-först-sedan-polärt i en trippelintegral ger 15.4 här men 15.6 i tre tentauppgifter. En människa bör bestämma vilket som gäller.

RESULTAT AI_A_u3 svar=OK kapitel=FYND titel=OK

## AI_A_u4
**Eget svar ur lösningen (skrivet före del 2):**
- hela: Slut med bottenskivan $B$. $\operatorname{div}\mathbf F = 3x^2+3y^2-1$; $\iiint_K = 2\pi\int_0^2(13r^3-3r^5-4r)\,dr = 2\pi(52-32-8) = 24\pi$; flödet genom $B$ (normal nedåt) $= -8\pi$; flödet genom $Y$ är $24\pi+8\pi = 32\pi$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** FÖRSLAG (konsekvens, inte fel): volymintegralen räknas med $z$ innerst och sedan polärt över skivan, vilket här har gett 15.5 + 15.4 som också. I M0068M_2026-05-29_u6 (Gauss sats över en kon, samma räknemönster) blev det i stället bara 15.6 som också, och i M0068M_2026-10-20_u4 15.6. Skäl: samma metod bör ge samma kapitel; en människa bör välja 15.4 (+15.5) eller 15.6 för mönstret.
**Titel/kort:** OK
**Fynd:**
- Kapitel, OSÄKER: samma räknemönster (z innerst, sedan polärt) kodas olika mellan uppgifterna (15.5+15.4 här, 15.6 i M0068M_2026-05-29_u6). Kapitelvalet här är förenligt med praxisregeln för polära koordinater i dubbelintegral.

RESULTAT AI_A_u4 svar=OK kapitel=FYND titel=OK

## AI_A_u5
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\operatorname{rot}\mathbf F = (2-a, 0, 0)$, så $\mathbf F$ är konservativt precis när $a = 2$.
- b: $\varphi = x^2y + xz^3 + 2yz$ (plus konstant).
- c: $\varphi(2,1,1) - \varphi(1,0,0) = 8 - 0 = 8$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |
| c | ja | ja | ja | ja | |

**Kapitel:** OK (rotationen används bara som test för konservativt fält, den efterfrågas inte, så 17.1 behövs inte)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_A_u5 svar=OK kapitel=OK titel=OK

## AI_A_u6
**Eget svar ur lösningen (skrivet före del 2):**
- hela: Greens sats: $Q_x - P_y = 2 + 2x^2 + y^2$; över halvringen $1\le r\le 2$, $0\le\theta\le\pi$ blir integralen $3\pi + \tfrac{15}{4}\cdot\tfrac{3\pi}{2} = \dfrac{69\pi}{8}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_A_u6 svar=OK kapitel=OK titel=OK
