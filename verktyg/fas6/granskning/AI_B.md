# AI_B: andra granskningen (steg 6 och 9)
Granskare: G1, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

## AI_B_u1
**Eget svar ur lösningen (skrivet före del 2):**
- hela: Största värdet $6$ i $(3,3)$, minsta värdet $-3$ i $(1,2)$. (Kontroll: $f(3,3) = 27-18+9-6-6 = 6$; $f(1,2) = -3$; övriga kandidater $0, 3, -1, -\tfrac73, -2$.)

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_B_u1 svar=OK kapitel=OK titel=OK

## AI_B_u2
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\nabla f(1,2) = \tfrac1e(-3,4)$; $\mathbf u = \tfrac15(3,-4)$, minsta värdet $-\tfrac5e$.
- b: $z = \tfrac5e - \tfrac3e(x-1) + \tfrac4e(y-2)$, dvs. $z = \dfrac{4y-3x}{e}$ ($3x-4y+ez=0$).
- c: $f(0{,}9;\,2{,}1) \approx \dfrac{5{,}7}{e} \approx 2{,}10$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |
| c | ja | ja | ja | ja | `57/(10*E)` $= 5{,}7/e$. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_B_u2 svar=OK kapitel=OK titel=OK

## AI_B_u3
**Eget svar ur lösningen (skrivet före del 2):**
- a: Förklaring: $xy \ge -\tfrac12(x^2+y^2)$ ger $x^2+y^2\le 6$ på $\gamma$, så $\gamma$ är begränsad; den är sluten som nivåkurva till en kontinuerlig funktion; $f$ kontinuerlig, så extremvärdessatsen ger max och min.
- b: Lagrange ger $y=\pm x$. Största värdet $1$ i $(1,1)$ och $(-1,-1)$; minsta värdet $-3$ i $(\sqrt3,-\sqrt3)$ och $(-\sqrt3,\sqrt3)$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | `ej-verifierbar` passar för en förklaring; `None` tillåtet. (Jfr M0068M_2026-05-29_u3 a där ett "visa att" fick `stammer` eftersom det är en räkning; här är det ett resonemang, så skillnaden är rimlig.) |
| b | ja | ja | ja | ja | Alla fyra punkterna finns med. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_B_u3 svar=OK kapitel=OK titel=OK

## AI_B_u4
**Eget svar ur lösningen (skrivet före del 2):**
- a: Skärning vid $z=3$, $r=3$. $\operatorname{vol}(K) = 2\pi\left(18\sqrt2 - \tfrac{63}{4}\right) = \dfrac{9\pi(8\sqrt2-7)}{2} \approx 60{,}98$ v.e.
- b: $m = \pi\left[9r^2-\tfrac{r^4}{4}-\tfrac{r^6}{54}\right]_0^3 = \pi\left(81-\tfrac{81}{4}-\tfrac{27}{2}\right) = \dfrac{189\pi}{4}$ m.e.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |

**Kapitel:** FÖRSLAG (konsekvens, inte fel): uppgiften är en direkt motsvarighet till M0068M_2026-05-29_u4 (volym och massa, $z$ innerst och sedan polärt över projektionen), som har 15.5 + 15.6 + 15.7. Här står 15.5 + 15.4 + 15.7. Skäl: samma räknemönster bör ge samma kapitel; en människa bör välja 15.4 eller 15.6 för mönstret. Valet här följer i sig praxisregeln "polära koordinater i en dubbelintegral → 15.4".
**Titel/kort:** OK
**Fynd:**
- Kapitel, OSÄKER: 15.4 här mot 15.6 i den likadana tentauppgiften M0068M_2026-05-29_u4.

RESULTAT AI_B_u4 svar=OK kapitel=FYND titel=OK

## AI_B_u5
**Eget svar ur lösningen (skrivet före del 2):**
- a: Nej, $Q_x - P_y = 3x^2+3y^2+2 \ne 0$, så $\mathbf F$ är inte konservativt.
- b: Slut med sträckan $\sigma$ från $(-3,0)$ till $(3,0)$ ($\int_\sigma = 0$ eftersom $P(x,0)=0$, $dy=0$); Greens sats: $\iint_D(3r^2+2)r\,dr\,d\theta = \pi\left(\tfrac{243}{4}+9\right) = \dfrac{279\pi}{4}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |

**Kapitel:** OK (17.3 som huvud för en kurvintegral som löses genom att sluta kurvan och använda Greens sats; jämför M0068M_2026-08-27_u5 där samma uppgiftstyp har 16.4 som huvud, se fyndet där)
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_B_u5 svar=OK kapitel=OK titel=OK

## AI_B_u6
**Eget svar ur lösningen (skrivet före del 2):**
- a: Ingen av de uppräknade: delen av den nedåtöppna rotationsparaboloiden $z = 4-x^2-y^2$ med $0<z<4$ (topp i $(0,0,4)$).
- b: $\mathbf R_r\times\mathbf R_\theta = (2r^2\cos\theta,\ 2r^2\sin\theta,\ r)$, tredje komponent $r>0$: $\hat{\mathbf N}\,dS = (2r^2\cos\theta,\ 2r^2\sin\theta,\ r)\,dr\,d\theta$.
- c: $\tfrac{32\pi}{3} + 8\pi + 4\pi = \dfrac{68\pi}{3}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | `None` tillåtet för typning. |
| b | ja | ja | ja | ja | |
| c | ja | ja | ja | ja | Skriptets kontroll via Gauss sats ger samma värde. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT AI_B_u6 svar=OK kapitel=OK titel=OK
