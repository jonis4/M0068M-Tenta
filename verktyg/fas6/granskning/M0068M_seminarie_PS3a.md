# M0068M_seminarie_PS3a: andra granskningen (steg 6 och 9)
Granskare: G5, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

## M0068M_seminarie_PS3a_u1
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\frac94$ (kontrollerat: $\frac83 - \frac5{12} = \frac{27}{12}$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u1 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u2
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\int_{-1/2}^{3}\int_{4/(x+1)}^{7-2x} f\,dy\,dx = \int_1^8 \int_{4/y-1}^{(7-y)/2} f\,dx\,dy$ (kontrollerat: $2x^2 - 5x - 3 = 0$ ger $x = -\frac12, 3$ med $y = 8, 1$; området ligger ovanför hyperbeln, så $x \ge 4/y - 1$, och under linjen, så $x \le (7-y)/2$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | `None` för integrationsgränser; svaret är ett uppställt uttryck, inte ett värde. Skriptets "0" tolkar jag som att skillnaden mellan de två ordningarna är noll. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u2 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u3
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $7$ (kontrollerat: arean är 1, tyngdpunktens $y$ är $\frac23$, så $5\cdot 1 + 3 \cdot \frac23 = 7$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u3 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u4
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\frac{\sin 81}{4}$.

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | Skriptets numeriska värde i den givna ordningen bekräftar. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u4 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u5
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\frac{81}{4}$ (kontrollerat: $\int_0^{\pi/2}\sin 2\theta\,d\theta = 1$, $\int_0^3 r^3\,dr = \frac{81}4$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u5 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u6
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $\ln 4 = 2\ln 2$ (kontrollerat: $\ln 2 \cdot [\sin\theta - \cos\theta]_0^\pi = \ln 2 \cdot 2$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | Skriptets $1{,}38624 \approx \ln 4$. |

**Kapitel:** OK
**Titel/kort:** OK
**Fynd:** inga

RESULTAT M0068M_seminarie_PS3a_u6 svar=OK kapitel=OK titel=OK

## M0068M_seminarie_PS3a_u7
**Eget svar ur lösningen (skrivet före del 2):**
- hela: $4$ (kontrollerat: $\iint_T x^2\,dA = \frac1{12}$, $48 \cdot \frac1{12} = 4$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | |

**Kapitel:** FÖRSLAG: lägg till 15.1 (Double Integrals) som ocksa, delar: hela. Skäl: kärnan i lösningen, och tipset i uppgiftstexten, är symmetriargument (udda term ger noll, spegling i $y = x$ ger $\iint x^2 = \iint y^2$). Det är egenskaper hos dubbelintegralen som Adams behandlar i 15.1, inte iteration (15.2). Metoden syns alltså i källan. 15.2 som huvud står kvar, eftersom den återstående integralen över $T$ itereras. OSÄKER: jag vet inte om projektet hittills har knutit symmetriargument till 15.1; en människa bör avgöra.
**Titel/kort:** OK
**Fynd:**
- Kapitel (förslag, osäkert): 15.1 som ocksa för symmetriargumenten, se ovan.

RESULTAT M0068M_seminarie_PS3a_u7 svar=OK kapitel=FYND titel=OK

## M0068M_seminarie_PS3a_u8
**Eget svar ur lösningen (skrivet före del 2):**
- hela: Lösningen ger $\frac{14}{3}$, men det är fel: $2(2u - v) + (3u + 2v) = 7u$, inte $4u$. Rätt svar är $49 \iint_{T'} u\,du\,dv = \frac{49}{6}$ (kontroll: arean är $\frac72$ och tyngdpunkten $(\frac13, \frac53)$, så $\frac72(\frac23 + \frac53) = \frac{49}6$).

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| hela | ja | ja | ja | ja | `avviker (AV-19)` är rätt. Utdraget är lösningens sista led med $\frac{14}3$; korrekt_md ger $\frac{49}6$ med en riktig förklaring. Skriptet ger också $\frac{49}6$. |

**Kapitel:** OK (2D-variabelbyte med jacobian → 15.4 enligt praxis)
**Titel/kort:** OK
**Fynd:** inga (felet i originalet är redan registrerat som AV-19)

RESULTAT M0068M_seminarie_PS3a_u8 svar=OK kapitel=OK titel=OK
