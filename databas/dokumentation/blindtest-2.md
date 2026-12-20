# Blindtest 2: M0068M 2026-08-27 utelämnad (2026-11-25)

## Underlag

- Startpunkt: bara `BLINDTEST_INSTRUKTION.md`. `PLAN.md`, `PROGRESS.md`, `analys/` och `verifiering/` öppnades inte före jämförelsen. (`PROGRESS.md` var öppen i editorn när sessionen startade, men bara filnamnet syntes, inte innehållet.)
- Lästa i sin helhet: `uppgifter/M0068M_2026-05-29_u1–u6.md` och `uppgifter/M0068M_2026-10-20_u1–u6.md` (verifieringsavsnitten för okt hoppades över).
- Lästa till metadata (`uppgiftstyp`, `knep`, `poang`): alla 84 `uppgifter/M0055M_*.md` och alla 52 `uppgifter/M0068M_seminarie_*.md`. Uppgiftstexten lästes för M0055M 2024-08-29 och 2025-08-28 (sensommartentorna).
- Alla 148 filer lästes genom `grep -viE '2026-08-27|\baug\b|augusti'`. **2 filer påverkades**, med en rad vardera:
  - `M0068M_2026-10-20_u3.md`: "exakt samma mall som aug u3: (a) dubbelintegral och (b) "$cz +$ ful udda term" …"
  - `M0068M_seminarie_PS1_u10.md`: "samma kärna som M0068M 2026-08-27 u4a (Kleopatra)."

  Båda raderna hade avslöjat en plats (u3 respektive u4). Filtret fångade dem.
- Profilen och förutsägelsen sparades i `analys/profil_utan_M0068M_2026-08-27.md` **innan** `uppgifter/M0068M_2026-08-27_*` öppnades.

## Hur blint var testet?

**I stort sett helt blint.** Det enda som var känt om aug-tentan i förväg var att den finns och har filerna u1–u6 (6 uppgifter), vilket syntes i filräkningen. Ingen rad som nämner aug passerade filtret, och inga indirekta hänvisningar till aug hittades i de lästa filerna. Till skillnad från blindtest 1 lästes varken `PLAN.md` eller `PROGRESS.md`.

Säkerhet: hög.

## Jämförelse plats för plats

Graderingen följer praxis från blindtest 1: en typ som hamnar på fel plats räknas som **miss** på platsen och redovisas under "förskjutna träffar".

| Plats | Förutsägelse (huvud) | Verklig uppgift | Gradering |
|---|---|---|---|
| u1 | Max/min av polynom på kompakt område, `bivillkor-forenklar-f`, en inre kritisk punkt, heltalssvar | Volym mellan $z = 18 - 2x^2 - 5y^2$ och $z = 2 + 2x^2 - y^2$. Skillnaden blir rotationssymmetrisk, skärning $x^2 + y^2 = 2^2$, polära koordinater, svar $32\pi$ | **miss** (extremvärden kom på u2) |
| u2 | (a) enhetsvektor för största/minsta riktningsderivata 2 p, (b) klassificera kritiska punkter 3 p | Max/min av $(x^2 + y^2)^2 + 32y$ på halv cirkelskiva $x^2 + y^2 \le 9$, $y \le 0$. På bågen $f = 81 + 32y$, inre punkt $(0, -2)$, heltalssvar | **miss** (riktningsderivata kom som u4c, kritiska punkter saknas) |
| u3 | Kurva på yta: normal, tangent, $\mathbf n \times \mathbf v$ (moment 1, 4) | (a) dubbelintegral av $4y\sin(2xy)$ under hyperbeln $xy = 4$, (b) trippelintegral av $6z + z^2\sin(2xy)$ över konen $2\sqrt{x^2+y^2} \le z \le 4$, udda term försvinner | **miss** (alternativet hade gett träff) |
| u4 | Trippelintegral i cylindriska koordinater, volym/massa, `pythagoreisk-radie` / `udda-term-symmetri` | Berättelse ("Teknologen Kleopatra", marmorgolv): kedjeregeln i polära koordinater, $T_x$ och $T_\theta$ ur givna värden i $P = (4, 3)$, riktningsderivata mot $Q$ | **miss** (trippelintegralen kom på u3b, volymen på u1) |
| u5 | Kurvintegral med Green över sektor/cirkel/halvskiva, `green-dodar-fula-termer`. Alternativ: konservativt fält | (a) Är $\mathbf F$ konservativt? (nej, 1 p), (b) kurvintegral längs halvcirkeln $x^2 + y^2 = 4$, $y \le 0$, sluten med sträckan och Green. $\sin y$ och $x\cos y$ tar ut varandra. Svar $32/3$ | **träff** (Green, halvskiva, ful term försvinner) |
| u6 | Flöde genom öppen yta med Gauss och lock, *Ledning* | Helikoid $(r\cos\theta, r\sin\theta, \theta)$: (a) känn igen ytan, (b) $\hat{\mathbf N}\,dS$, (c) flöde $= \pi$ direkt via parametrisering. "(så att normalvektorns tredje komponent är positiv)" | **delvis** (flöde rätt, metod fel: parametrisering, inte Gauss) |

**Summa (praxis från blindtest 1):** 1 träff + 1 delvis + 4 miss = **1,5 / 6**.

**Enligt skalans bokstav** ("rätt typ på en annan plats" = delvis) hade u1, u2 och u4 fått ½ var, vilket ger 3 / 6. Skalan och praxis från blindtest 1 säger alltså olika saker. Tabellen i `blindtest.md` använder praxis, så att testen går att jämföra.

**Alternativen** (räknas inte): u3-alternativet (dubbel + trippel) hade gett träff, u4-alternativet (dubbelintegral med polära koordinater) delvis, u5-alternativet (konservativt fält) delvis, u6-alternativet (Green) miss.

## Förskjutna träffar

| Förutsagd typ (plats) | Verklig plats | Kommentar |
|---|---|---|
| Extremvärden på kompakt område (u1) | **u2** | träff: halvt område (halv cirkelskiva), `bivillkor-forenklar-f` (linjär på bågen), en inre kritisk punkt, heltalssvar, ordagrann formulering |
| Riktningsderivata + kritiska punkter (u2) | **u4c** | delvis: bara riktningsderivatan (1 p), inbakad i en kedjeregeluppgift. Kritiska punkter saknas helt |
| Kurva på yta, normal, tangent (u3) | (u6) | svag: u6 handlar om en parametriserad yta, men inte om kurva/normal/tangent |
| Trippelintegral, cyl. koord., `udda-term-symmetri` (u4) | **u3b** | träff: kon, cylindriska koordinater, udda term försvinner, $z$-faktor förenklar |
| Volym, `pythagoreisk-radie` (u4) | **u1** | träff på idé: volym, polära koordinater, heltalsradie $2$, $\pi$-svar |
| Green (u5) | u5 | träff |
| Gauss-flöde (u6) | u6 | delvis (flöde men parametrisering) |
| — | u4 | kedjeregel i polära koordinater med berättelse förutsades inte (förutsades uttryckligen bort) |

Utan hänsyn till ordningen täcks 4 av 6 uppgifter av förutsägelsen (u1, u2, u3, u5), och u6 delvis. Det som missades helt är kedjeregeluppgiften (u4). Kritiska punkter och Gauss förutsades men kom inte.

## Övergripande förutsägelser

| Nr | Förutsägelse | Utfall | Gradering |
|---|---|---|---|
| Ö1 | 6 uppgifter à 5 p, Thomas Strömberg | 6 × 5 p, Strömberg | träff |
| Ö2 | u1 och u2 följer maj/okt-mallen | u1 är en volym, extremvärden på u2, inga kritiska punkter | miss |
| Ö3 | Gauss med lock och "*Ledning:* Gauss sats …" | ingen Gauss, ingen ledning | miss |
| Ö4 | Minst en kurvintegraluppgift (Green eller potential) | u5: konservativ-fråga + Green | träff |
| Ö5 | Minst en "ful" term som försvinner | u3b ($z^2\sin(2xy)$ udda), u5 ($\sin y$, $x\cos y$) | träff |
| Ö6 | Polära/cylindriska koordinater i minst två uppgifter, minst två $\pi$-svar | u1, u3b, u4 (polärt), u6 (cyl.); $32\pi$, $96\pi$, $\pi$ | träff |
| Ö7 | Inget Lagrange, Taylor eller kedjeregel | inget Lagrange/Taylor, men u4 är en kedjeregeluppgift | miss |
| Ö8 | Ingen ytparametrisering med $\hat{\mathbf N}\,dS$ som huvudmetod | u6 är exakt det | miss |

**Summa:** 4 träff, 0 delvis, 4 miss av 8.

## Lärdomar

1. **Platsordningen är inte fast, inte ens för u1 och u2.** Blindtest 1 drog slutsatsen att plats 1 och 2 är stabila. Aug visar att extremvärden kan ligga på u2 och att u1 kan vara en integral. Förutsägelser bör göras som en **mängd uppgiftstyper** och inte per plats.
2. **Extremvärden på kompakt område med "halvt" område finns på alla tre tentorna** (halv ellipsskiva, triangel, halv cirkelskiva), alltid med `bivillkor-forenklar-f` och heltalssvar. Det är den säkraste förutsägelsen.
3. **Kritiska punkter och Gauss kommer inte varje gång** (2 av 3 vardera). Flöde finns däremot på alla tre, men metoden varierar (Gauss eller parametrisering).
4. **Integraler (moment 6) kan ta två platser** (aug u1 och u3). Mallen "(a) dubbel, (b) trippel med udda term" finns i aug u3 och okt u3.
5. **Green finns på alla tre tentorna** (maj u5, aug u5b, okt u6). "Är $\mathbf F$ konservativt? Ange i så fall en potential." finns i aug u5a och okt u5a.
6. **M0055M-trenden ska vägas in.** Berättelseinramning (M0055M 2025-10-21, 2026-01-13, 2026-03-12) och kedjeregeln (fanns i M0055M nästan varje termin) kom med i aug u4. Profilen förutsade dem uttryckligen bort, bara för att maj och okt saknade dem. Två tentor räcker inte för att utesluta ett moment.
7. **Pythagoreiska tal håller som kännetecken:** $P = (4, 3)$ i u4, radie $2$ i u1 och u5, $(0, -2)$ som heltalspunkt i u2.
