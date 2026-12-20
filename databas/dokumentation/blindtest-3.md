# Blindtest 3: M0068M 2026-10-20 utelämnad (2026-11-25)

## Underlag

- Startpunkt: bara `BLINDTEST_INSTRUKTION.md`. `PLAN.md`, `PROGRESS.md`, `analys/` och `verifiering/` öppnades inte före jämförelsen.
- Lästa i sin helhet: `uppgifter/M0068M_2026-05-29_u1–u6.md` och `uppgifter/M0068M_2026-08-27_u1–u6.md`.
- Lästa till metadata (`poang`, `uppgiftstyp`, `knep`, `tentaforfattare`): alla 84 `uppgifter/M0055M_*.md` och alla 52 `uppgifter/M0068M_seminarie_*.md` (rättat från "54" vid kontroll 2026-11-25). Uppgiftstexten lästes för M0055M 2025-10-21 (förra hösttentan) och 2026-03-12 (senaste M0055M-tentan).
- Alla filer lästes genom `grep -viE '2026-10-20|\bokt\b|oktober'`. **3 filer påverkades**, med en rad vardera: `M0068M_2026-08-27_u3.md`, `M0068M_2026-08-27_u6.md` och `M0068M_seminarie_PS2_u8.md`. Raderna syntes inte (de filtrerades innan de visades), så deras innehåll är okänt.
- Filnamnen listades också genom filtret. Det enda som var känt om okt-tentan var att den har 6 filer (u1–u6).
- Profilen och förutsägelsen sparades i `analys/profil_utan_M0068M_2026-10-20.md` **innan** `uppgifter/M0068M_2026-10-20_*` öppnades.

## Hur blint var testet?

**I stort sett helt blint.** Ingen rad som nämner okt-tentan passerade filtret. `PLAN.md` och `PROGRESS.md` lästes inte. Metadata för M0055M 2024-10-23 och 2025-10-21 lästes, men det är andra tentor (och tillåtet underlag). Att maj- och aug-filerna hänvisar till M0055M-pdf:er avslöjar inget om okt.

Säkerhet: hög.

## Jämförelse plats för plats

Graderingen följer praxis från blindtest 1 och 2: en typ på fel plats räknas som **miss** på platsen och redovisas under typtäckning.

| Plats | Förutsägelse (huvud) | Verklig uppgift | Gradering |
|---|---|---|---|
| u1 | Max/min på kompakt område (halvt område), `bivillkor-forenklar-f`, inre kritisk punkt, tabell | Max/min av $x^2(1-y) + y^2$ på triangeln $0 \le y \le x \le 2$. Längs sidorna blir $f$ en envariabelfunktion. Inre punkt $(\sqrt2, 1)$ är varken max eller min. Ordagrann formulering "Bestäm det största och det minsta värde som funktionen … antar på området" | **träff** |
| u2 | (a) gradient/riktningsderivata (största/minsta), (b) kritiska punkter och klassificering | (a) "Vilken enhetsvektor $\mathbf u$ ger det största värdet hos riktningsderivatan $D_{\mathbf u} f(0,1)$?" (2 p), (b) klassificera kritiska punkter (3 p). Knep `symmetri-ger-y-lika-x`, inte pythagoreisk gradient ($\sqrt{10}$) | **träff** (typ och mall rätt, knepen fel) |
| u3 | Dubbelintegral, ev. + trippelintegral i (b), `udda-term-symmetri` | (a) dubbelintegral mellan $y = 2x$ och $y = x^2$, (b) trippelintegral av $4z + \sin(xy^2)$ över $x^2 + y^2 \le z \le 1$; udda term försvinner | **träff** |
| u4 | Trippelintegral volym/massa i cylindriska koordinater | Flöde genom halvsfären $x^2+y^2+z^2 = 4$, $z \ge 0$, med "*Ledning:* Gauss sats kan underlätta beräkningen.", sluten med bottenskiva | **miss** (Gauss förutsades på u6) |
| u5 | Kurvintegral i planet: (a) konservativt?/potential, (b) Green (sluta kurvan) | (a) Är $\mathbf F$ (2D) konservativt? (b) Är $\mathbf G$ (3D) konservativt? potential $y^2 + \sin(xz)$, (c) kurvintegral längs ett linjestycke = slutpunkt − startpunkt | **delvis** (konservativ-frågan rätt, men potential och inte Green; alternativet hade gett träff) |
| u6 | Flödesintegral med Gauss och lock | Välj den ögla som maximerar $\oint$: Green ger $\iint (4 - x^2 - y^2)\,dA$, max för cirkeln med radie 2, svar $8\pi$. $x^3\cos x$ försvinner | **miss** (Green förutsades på u5) |

**Summa:** 3 träff + 1 delvis + 2 miss = **3,5 / 6**.

**Alternativen** (räknas inte): u5-alternativet (kurvintegral med potential, slutpunkt − startpunkt) hade gett träff. u1-, u2-, u3-alternativen behövdes inte. u4-alternativet (kedjeregel) och u6-alternativet (parametriserad yta) hade gett miss.

## Typtäckning (utan hänsyn till ordningen)

| Verklig uppgift | Bäst passande förutsagd typ | Gradering |
|---|---|---|
| u1 extremvärden, triangel | u1 extremvärden | träff |
| u2 riktningsderivata + kritiska punkter | u2 samma | träff |
| u3 (a) dubbel, (b) trippel med udda term | u3 samma | träff |
| u4 Gauss-flöde, halvsfär + bottenskiva, ledning | u6 Gauss med lock och ledning | träff (`sluta-ytan-gauss`, ordagrann ledning) |
| u6 Green, maximera över öglor | u5 Green, `green-dodar-fula-termer` | träff (Green, ful term dör, polärt) |
| u5 konservativa fält + potential | u4 trippelintegral (kvar) | miss (typen fanns bara som (a)-del och som alternativ) |

**Typtäckning: 5 träff, 0 delvis av 6.** Om u5 i stället paras med u5-förutsägelsen blir det delvis där, men då blir u6 utan partner. Det som saknades i huvudförutsägelsen var en egen uppgift om konservativa fält och potential. Den förutsagda volym-/masstrippelintegralen kom inte (trippelintegralen fanns bara som u3b).

## Övergripande förutsägelser

| Nr | Förutsägelse | Utfall | Gradering |
|---|---|---|---|
| Ö1 | 6 uppgifter à 5 p, minst 3 med deluppgifter | 6 × 5 p; deluppgifter i u2, u3, u5 | träff |
| Ö2 | Exakt en extremvärdesuppgift, ordagrann formulering, `bivillkor-forenklar-f` | u1, ordagrann | träff |
| Ö3 | u5 = Green-kurvintegral, u6 = flöde | u4 = flöde, u5 = potential, u6 = Green | miss |
| Ö4 | Polära/cylindriska koordinater i minst 3 uppgifter | u3b, u4 (cylindriska), u6 (polära) | träff |
| Ö5 | Pythagoreiska tal i minst 2 uppgifter | inga: $\sqrt{10}$ i u2, radierna 1 och 2 är givna direkt | miss |
| Ö6 | Ingen Lagrange, inget Taylorpolynom | inget av dem | träff |
| Ö7 | Minst en uppgift där fula termer försvinner | u3b ($\sin(xy^2)$), u4 (konstanter i div), u6 ($x^3\cos x$) | träff |
| Ö8 | "Snälla" svar, möjligen ett fult delsvar | $0, 4$; $e\sqrt{10}$; $52/5$; $4\pi/3$; $12\pi$; $3 - \sin 3$; $8\pi$ | träff |

**Summa:** 6 träff, 0 delvis, 2 miss av 8.

## Lärdomar

1. **u1–u3 följde maj/aug-mallarna exakt.** u1 = maj u1 / aug u2 (extremvärden), u2 = maj u2 (samma tvådelade mall med "största" i stället för "*minsta*"), u3 = aug u3 ("(a) dubbel, (b) $cz$ + udda term"). Strömberg återanvänder mallar från de närmast föregående tentorna, och en ny förutsägelse bör utgå från dem.
2. **Vektoranalysblocket (u4–u6) byter ordning.** Gauss, kurvintegral (konservativ/potential) och Green kom alla tre, men i ordningen Gauss → potential → Green. Förutsägelsen hade typerna nästan rätt men ordningen fel, vilket kostade 2,5 poäng på platserna.
3. **Konservativa fält kan få en egen plats.** I aug var "Är $\mathbf F$ konservativt?" bara 1 p i en Green-uppgift. I okt blev det en hel uppgift med 3D-fält och potential. Profilen borde ha gett `potential-ger-slutpunkt-minus-startpunkt` en egen plats, eftersom det finns i nästan varje M0055M-tenta.
4. **När u3 innehåller en trippelintegral kommer ingen separat volymuppgift.** Så var det i aug (volymen låg som dubbelintegral i u1) och i okt. Profilen räknade med två integralplatser, men okt hade bara en.
5. **Pythagoreiska tal är inte ett säkert kännetecken.** Blindtest 1 och 2 pekade på dem, men okt har inga.
6. **Nya inslag:** maskinskrivet lösningsförslag (trolig författare John Fabricius i stället för Strömberg) och ett nytt knep, `maximera-via-integrandens-tecken` (välj området där Green-integranden är positiv).
7. **Placering vs typer:** typtäckningen var 5/6 men platspoängen 3,5/6. Precis som i blindtest 1 och 2 är det lättare att förutsäga vilka typer som kommer än i vilken ordning.
