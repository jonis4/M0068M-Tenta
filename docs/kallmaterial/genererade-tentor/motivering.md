---
title: "Motivering – tre genererade övningstentor i Strömbergs stil"
lang: sv
---

# Motivering: tre genererade övningstentor (2026-12-18)

**Underlag:** `analys/profil.md` (reviderad efter fas 7), `analys/frekvens.md`, `analys/knepkatalog.md`, `analys/blindtest*.md`, `analys/inbordes-likheter.md` och de 18 uppgiftsfilerna `uppgifter/M0068M_2026-*`. M0055M och seminarierna har bara använts för att kontrollera att ingen uppgift blev en kopia.

Uppgifts-id förkortas som i profilen: **maj** = `M0068M_2026-05-29`, **aug** = `M0068M_2026-08-27` och **okt** = `M0068M_2026-10-20`.

## Principer

1. **Formen är fast.** Varje tenta har 6 uppgifter à 5p (deluppgifter 1p–3p) och följer ordningen differentialkalkyl, integraler och sist vektoranalys. Försättsbladet följer aug och okt. [alla]
2. **Kärnan finns på alla tre tentorna** (profil avsnitt 0):
   - extremvärden på ett kompakt "halvt" område eller en triangel, med `bivillkor-forenklar-f`
   - multipelintegral i polära eller cylindriska koordinater
   - Green, där fula termer försvinner
   - flödesintegral
3. **Precis en "avvikande" uppgift per tenta.** Varje riktig tenta har haft en, och blindtesten missade den varje gång. Här används tre moment som står i kursplanen men som Strömberg inte har tentat. De är fördelade så att varje tenta har ett:
   - A: variabelbyte med jacobian
   - B: Lagrange
   - C: Stokes
4. **Senaste mallarna väger tyngst.** Okt återanvände maj- och aug-mallarna nästan exakt. A följer därför okt plats för plats, B följer maj och C följer aug.
5. **Ordningen i vektoranalysblocket varierar** mellan tentorna, eftersom den har varierat varje gång. Blindtesten visade att ordningen inte går att förutsäga.
6. **Strömbergs formuleringar och notation**, ordagrant där han själv återanvänder dem:
   - "Bestäm det största och det minsta värde som funktionen … antar på området"
   - "Vilken enhetsvektor $\mathbf u$ ger det största/*minsta* värdet hos riktningsderivatan …"
   - "Bestäm och klassificera samtliga kritiska punkter till $f$"
   - "(så att normalvektorns tredje komponent är positiv)"
   - "*Ledning:* Gauss sats kan underlätta beräkningen."
   - "I denna kurvintegral är alltså vektorfältet plant och ges av …"
   - kolumnvektorer i hakparenteser
7. **Strömbergs siffervanor:**
   - radie 2 eller 3
   - pythagoreiska tal: gradienter $(3, 4)$ och $(-3, 4)/e$, punkten $(-3, 4)$ med $r = 5$
   - integralen $\int_0^2 (4 - r^2)\,r\,dr = 4$
   - $\operatorname{div}\mathbf F = 2z$
   - konstant term i $F_3$, så att locket eller botten ger ett enkelt bidrag
   - svar som är heltal, enkla bråk eller $\pi$-multiplar, och ibland $e$
   - **ett avsiktligt fult svar per tenta**, som hos honom ($2\pi(13\sqrt{13} - 35)/3$ i maj, $-6\cos 8 + \sin 8 - \sin 2$ i aug, $3 - \sin 3$ i okt). Här: A3a, B4a och C4.
8. **Inga kopior.** Ingen uppgift är en kopia av en befintlig uppgift i databasen. Mot Adams är bara stickprov gjorda: grep på uppgifternas funktioner, områden och bivillkor. Två uppgifter liknar Adams i idé, ungefär som maj u5 modifierade Adams 17.3 Ex. 3: C6 liknar 17.5 Example 1 (cylinder skuren med ett plan), och A5a liknar 16.4 övn. 10 (bestäm konstanter så att fältet blir konservativt).

## Tenta A: huvudprognos (följer okt plats för plats)

| Plats | Uppgift | Mall och belägg | Knep | Svar |
|---|---|---|---|---|
| 1 | Extremvärden på halv ellipsskiva $4x^2 + y^2 \le 16$, $y \ge 0$ | maj u1 (halv ellips), aug u2, okt u1 | `bivillkor-forenklar-f`: på bågen blir $f = 16 - 6y$. Inre punkt $(0, 3)$ | max 16, min −9 |
| 2 | (a) största riktningsderivata (b) kritiska punkter | maj u2, okt u2 (samma mall och poäng 2 + 3) | `pythagoreisk-gradient` $(3, 4)$, `kvadratkomplettering-Q` | 5; max $(0,0)$, sadel $(\frac12, \frac34)$ |
| 3 | (a) dubbelintegral **med variabelbyte** (b) trippel "$cz$ + udda term" | aug u3, okt u3 ((a)/(b)-mallen). (a) är den **avvikande** delen: kursplanmoment 6 | Jacobian, omvänd avbildning och partiell integration; `udda-term-symmetri` ($y^3 e^{xz}$). (a) har tentans fula svar, som aug u3a | $\frac{2(1 + \sin 3 - 4\cos 3)}{9}$; $16\pi$ |
| 4 | Flöde genom paraboloid med Gauss och botten | maj u6, okt u4 (ledningen ordagrant) | `sluta-ytan-gauss`, `div-dodar-fula-komponenter` | $32\pi$ |
| 5 | Konservativt fält: bestäm konstanten $a$, potential, kurvintegral | okt u5. Varianten "bestäm $a$" finns i Adams 16.4 övn. 10. Krånglig kurva, så potentialen behövs, och alla tre termerna i $\varphi$ bidrar | `potential-ger-slutpunkt-minus-startpunkt` | $a = 2$; $8$ |
| 6 | Green över en halvring, positivt orienterad rand (förklarat i texten) | maj u5 (polära koordinater, kräver $\cos^2$) | `green-dodar-fula-termer` ($e^{x^2}$, $\cos(y^3)$) | $69\pi/8$ |

## Tenta B: maj-upplägg (3 diff, 1 integral, 2 vektoranalys)

| Plats | Uppgift | Mall och belägg | Knep | Svar |
|---|---|---|---|---|
| 1 | Extremvärden på triangeln $0 \le x \le y \le 3$ | okt u1 (triangel med hörn i origo) | En-variabelfunktioner på varje sida, tre kritiska punkter på randen | max 6, min −3 |
| 2 | (a) *minsta* riktningsderivata (b) tangentplan (c) linjär approximation för $(x^2 + y^2)e^{-x}$ | maj u2 (*minsta*, kursivt), okt u2 (exponentialfaktor). (b) och (c) ersätter de kritiska punkterna, så att tentan inte blir för optimeringstung. Kursplanmoment 4, som bara berörts i maj u3 | gradient $\frac1e(-3, 4)$; tangentplanet går genom origo | $-5/e$; $z = (4y - 3x)/e$; $\approx 5{,}7/e$ |
| 3 | **Lagrange** på en snedställd ellips $x^2 + xy + y^2 = 3$ (**avvikande**) | maj u3:s plats. Kursplanmoment 5 ("optimering med bivillkor"). Finns i PS2 u10–u12 men aldrig hos Strömberg. Bivillkoret går inte att lösa ut enkelt, så Lagrange behövs | `lagrange-kvot` (korsmultiplikation ger $y = \pm x$) | max 1, min −3 |
| 4 | (a) volym av kroppen innanför sfären $x^2 + y^2 + z^2 = 18$ och ovanför paraboloiden $3z = x^2 + y^2$ (b) massa med $\varrho = z$ | maj u4 (fult volymsvar med rotuttryck, rent massvar) | `pythagoreisk-radie` (skärning vid $r = 3$), substitution $u = 18 - r^2$ | $\frac{9\pi(8\sqrt2 - 7)}{2}$; $\frac{189\pi}{4}$ |
| 5 | (a) konservativt? (b) kurvintegral längs halvcirkel | aug u5 | `sluta-kurvan-green`; $\cos x$-termerna tar ut varandra. Radie 3 | nej; $279\pi/4$ |
| 6 | Parametriserad yta: känn igen ytan, $\hat{\mathbf N}\,dS$, flöde | aug u6 (samma frågor, samma poäng 1 + 2 + 2) | `kann-igen-ytan` (svaret är "annan sorts yta", som i aug); $\int\cos^2$ och $\int\sin^2$ | paraboloid; $68\pi/3$ |

## Tenta C: aug-upplägg (berättelse och tre vektoranalysuppgifter)

| Plats | Uppgift | Mall och belägg | Knep | Svar |
|---|---|---|---|---|
| 1 | Extremvärden för $xy^2 + x^2 - 3x$ på halv cirkelskiva | aug u2 (samma områdestyp, ny funktionstyp) | `bivillkor-forenklar-f`: på bågen blir $f = -x^3 + x^2 + x$, med en egen kritisk punkt. Kritiska punkter på randen $(0, \pm\sqrt3)$ som fälla | max 1, min $-9/4$ |
| 2 | Kedjeregeln i polära koordinater, berättelse ("Teknologen Hypatia") | aug u4 (Kleopatra). Även här ges ett onödigt värde ($h = 120$ m), som $T = 16$ °C i aug | `berattelseinramning`, `pythagoreisk-punkt` $(-3, 4)$ | $\frac{4}{25}, \frac{3}{25}$ m/m; 20 % |
| 3 | (a) dubbelintegral under hyperbel (b) trippel med udda term | aug u3 (a): `valj-integrationsordning` | `udda-term-symmetri` ($x^3 e^{yz}$) | $3/2$; $64\pi$ |
| 4 | Green över cirkelsektorn $0 \le x \le y$, $r \le 2$ | maj u5 (sektor, $\cos 2\theta$, blandat svar som $(17\pi + 6)/32$) | `green-dodar-fula-termer` | $5\pi - 3$ |
| 5 | Flöde genom kon (spets uppåt) med Gauss och botten | maj u6 (kon), okt u4 (botten) | `sluta-ytan-gauss`, $\operatorname{div}\mathbf F = 2z$ | $45\pi/2$ |
| 6 | **Stokes**: skärning mellan cylinder och plan (**avvikande**) | Kursplanmoment 8 ("Gauss och Stokes satser"). Bara PS5 u8 har Stokes. Ledningen är skriven som hans Gauss-ledning | konstant rotation, fula termer försvinner | $16\pi$ |

## Täckning

| Uppgiftstyp | A | B | C | Strömberg hittills |
|---|---|---|---|---|
| Extremvärden på kompakt område | u1 | u1 | u1 | 3/3 |
| Riktningsderivata | u2 | u2 | u2 | 3/3 |
| Kritiska punkter och klassificering | u2 | | | 2/3 |
| Tangentplan och linjär approximation | | u2 | | 1/3 |
| Kedjeregeln | | | u2 | 1/3 |
| Lagrange | | u3 | | 0/3 |
| Dubbel- och trippelintegral | u3 | u4 | u3 | 3/3 |
| Variabelbyte med jacobian | u3a | | | 0/3 |
| Volym och massa | | u4 | | 2/3 |
| Kurvintegral och Green | u6 | u5 | u4 | 3/3 |
| Konservativt fält och potential | u5 | u5a | | 2/3 |
| Flöde med Gauss | u4 | | u5 | 2/3 |
| Parametriserad yta | | u6 | | 1/3 |
| Stokes | | | u6 | 0/3 |

**Inte med:** taylorutveckling, sfäriska koordinater, gränsvärde och kontinuitet, och "kurva på yta med normal och tangent" (maj u3). De två första står också i kursplanen men har aldrig tentats av Strömberg. Kurva på yta finns som mall i maj u3.

## Osäkerheter

- Profilen bygger på tre tentor. Blindtesten träffade uppgiftstyperna bra (typtäckning 4–5 av 6) men ordningen dåligt (platspoäng 1,5–3,5 av 6). Tentorna bör alltså användas för att träna typerna, inte som en prognos för exakt vilken uppgift som kommer var.
- De tre avvikande uppgifterna (variabelbyte, Lagrange och Stokes) är medvetna gissningar. Strömberg har aldrig tentat dem, men varje riktig tenta har haft något han inte haft förut.
- Lösningsförslagen följer mönstret i de handskrivna lösningarna till maj och aug: inre punkter → singulära punkter → rand → tabell, kvadratkomplettering av $Q(h, k)$, "v.e."/"m.e." Det är bara troligt att de lösningarna är hans (medel, `forfattare.md`).
- Svårighetsgraden är bedömd för hand mot de riktiga tentorna. Den är inte testad på någon student.
- Radie 2 förekommer fortfarande oftare här än hos Strömberg (8 av 18 uppgifter, mot 4 av 18 hos honom).

## Ändringslogg

**2026-12-18, granskning 1:** A3a, A5, B3 och B5 ändrade, B6a fick ett annat svarsalternativ och Adams-hänvisningarna är rättade.

**2026-12-18, granskning 2:**
- Ett avsiktligt fult svar per tenta: A3a ($\sin 3$, $\cos 3$, partiell integration), B4a ($\sqrt2$) och C4 ($5\pi - 3$).
- C1 har fått en ny funktion, så att den inte längre kopierar funktionstypen i aug u2.
- B2b har bytts från kritiska punkter till tangentplan och linjär approximation, så att B inte har tre optimeringsuppgifter.
- A6 förklarar nu vad positiv orientering betyder för halvringens rand.
- Räkningarna är längre i A3a, A6, B4, B6c, C1 och C4.
