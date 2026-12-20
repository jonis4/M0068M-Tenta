# M0068M_seminarie_PS1: andra granskningen (steg 6 och 9)
Granskare: G4, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

Kontrollräkningar med sympy: `scratchpad/fas6/agent_G4/tps1.py`.

## M0068M_seminarie_PS1_u1
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $(3, 1)$ svarar mot $t = -1$ (och bara det värdet, eftersom $t = 1$ ger $x = -3$). Tangentvektorn är $\mathbf{v} = \mathbf{r}'(-1) = -\mathbf{i} - 2\mathbf{j}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | "eller varje nollskild multipel" är sant för en tangentvektor. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u1 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u2
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $x = \dfrac{1 + \sqrt3\cos t}{2}$, $y = \dfrac{1}{\sqrt2}\sin t$, $0 \le t < 2\pi$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | Insättning ger $(2x-1)^2 + 6y^2 = 3$. Parameterintervallet står inte i officiellt_md men finns i korrekt_md. Det är godtagbart. |

**Kapitel:** FÖRSLAG: byt huvudkapitel från 12.3 till 8.2 (Parametric Curves), eller lägg åtminstone till 8.2. Skäl: uppgiften gäller en plan kurva (en ellips i $xy$-planet), och standardparametriseringen $x = a\cos t$, $y = b\sin t$ av en ellips är just 8.2-stoff. 12.3 handlar främst om kurvor i rummet. Det skulle också stämma med M0055M_2026-03-12_u6, där en plan parameterkurva fått 8.2. Det här är en bedömningsfråga, inte ett säkert fel.
**Titel/kort:** OK
**Fynd:**
- Kapitel (bedömning): 12.3 eller 8.2 för parametrisering av en plan ellips, se förslaget ovan.

RESULTAT M0068M_seminarie_PS1_u2 svar=OK kapitel=FYND titel=OK

## M0068M_seminarie_PS1_u3
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\mathbf{n} = \nabla f(-1, 1) = -5\mathbf{i} + \mathbf{j}$. Tangentvektorn är $\mathbf{v} = \mathbf{i} + 5\mathbf{j}$ (eller $-\mathbf{i} - 5\mathbf{j}$). Punkten ligger på nivåkurvan ($3 - 1 + 1 = 3$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | Både $\mathbf{n}$ och $\mathbf{v}$ är med. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u3 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u4
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\nabla f(1,-1,2) = (-8, 6, 12) = 2(-4, 3, 6)$. Tangentplanet är $-4x + 3y + 6z = 5$. Punkten ligger på ytan ($9 = 9$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u4 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u5
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\nabla f(P) \times \nabla g(P) = (2,-2,0) \times (-2,-2,1) = (-2,-2,-8)$, alltså $\mathbf{v} = \mathbf{i} + \mathbf{j} + 4\mathbf{k}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga. En anmärkning om originalet som inte kräver någon åtgärd: lösningen skriver $g(x, y) = z - x^2 + y^2$, fast $g$ beror på $z$. Svaret påverkas inte.

RESULTAT M0068M_seminarie_PS1_u5 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u6
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $C = 5$. Tangeringspunkten är $(3, 2, 5)$, och där är $6\cdot3 - 4\cdot2 - 5 = 5$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga. En anmärkning om originalet som inte kräver någon åtgärd: lösningen skriver $f(x, y) = z - x^2 + y^2$ (tre variabler). Svaret påverkas inte.

RESULTAT M0068M_seminarie_PS1_u6 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u7
**Eget svar ur lösningen (skrivet före del 2):**
- a: $\nabla T(2,2) = (48, -12) = 12(4,-1)$, alltså $\mathbf{v} = 4\mathbf{i} - \mathbf{j}$.
- b: $\mathbf{v} = -4\mathbf{i} + \mathbf{j}$.
- c: $\mathbf{v} = \mathbf{i} + 4\mathbf{j}$ eller $\mathbf{v} = -\mathbf{i} - 4\mathbf{j}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |
| b | ja | ja | ja | ja | |
| c | ja | ja | ja | ja | `[1, 4]` är en av de två riktningarna i korrekt_md. Godtagbart som representant. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u7 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u8
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\nabla f(1,1) = \tfrac14(3, -1)$ och $\hat{\mathbf{v}} = \tfrac{1}{\sqrt2}(1,-1)$, så $D_{\hat{\mathbf{v}}}f(1,1) = \dfrac{1}{\sqrt2}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u8 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u9
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $x + y = 6$ och $3x - 4y = 25$ ger $\nabla f(a, b) = 7\mathbf{i} - \mathbf{j}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u9 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u10
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\dfrac{\partial z}{\partial\theta} = -r\sin\theta\,f_x + r\cos\theta\,f_y = -yf_x + xf_y$ och $\dfrac{\partial z}{\partial r} = \cos\theta\,f_x + \sin\theta\,f_y = \dfrac{xf_x + yf_y}{\sqrt{x^2+y^2}}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | Utdraget är slutleden på båda raderna. Sista likheten för $z_r$ förutsätter $r > 0$, vilket är underförstått. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u10 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u11
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $g'(x) = f_1 + y'f_2 + (u_1 + y'u_2)f_3$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS1_u11 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS1_u12
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $g_{xy} = f_2 + 6f_{11} + (2x + 3y)f_{12} + xyf_{22}$ (med $f_{12} = f_{21}$). Lösningens sista rad har $f_1$ i stället för $f_2$, vilket är ett skrivfel i originalet, eftersom raden ovanför ger $f_2$. Svaret är kontrollerat med sympy.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | `avviker (AV-15)` är rätt: officiellt_md återger den felaktiga sista raden ordagrant, och korrekt_md har den rättade $f_2$. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga. Felet i originalet (sista raden: $f_1$ i stället för $f_2$) är redan registrerat som AV-15.

RESULTAT M0068M_seminarie_PS1_u12 svar=OK kapitel=OK titel=OK
