# Kontrollrapport, fas 6

Genererad av `verktyg/fas6/rapport.py` 2026-12-19. Redigeras inte för hand. Varje siffra är framräknad ur kontrollernas utdata eller ur databasen.

**Resultat: alla kontroller utan fel.** Databasen har 173 uppgifter (Thomas tentor (inkl. M0072M) 19, M0055M 84, Problemseminarier 52, AI-genererade 18).

## Automatiska kontroller (körda nu)

| Steg | Kommando | Vad | Felkod | Resultat |
|---|---|---|---|---|
| 1, 2 | `py verktyg/validera.py` | Schema, unika id, referenser, ordagrant mot källan och de konverterade originalen, ihopsättning av deluppgifter, poäng, styrtecken, tomt att_gora | 0 | Validerat: 173 uppgifter, 24 tillfällen, 43 dokument, 24 uppgiftstyper, 39 knep, 28 svarsformer, 32 kapitel. → 0 fel, 0 varningar |
| 1 | `py verktyg/test_validera.py` | Mutationstest: varje inplanterat fel ska fångas av validera.py | 0 | 27 mutationer fångade, 0 missade; Orörd databas: OK (0 fel) |
| 1 | `py verktyg/fas6/struktur.py` | Antal per kategori, 6 × 5 = 30 p, tillfällen ↔ uppgifter, svar tolkbara, svårighet, kapitelindex | 0 | 7 kontroller OK, 0 fel |
| 3 | `py verktyg/fas6/jamfor6.py` | Lagrade maskinläsbara svar mot verifieringsskriptens sparade utdata | 0 | 172 uppgifter, 412 löv: 303 hittade i utdatan, 28 saknas (28 förklarade, 0 oförklarade), 81 kan inte jämföras automatiskt (läses i steg 6). Inaktuella förklaringar: 0 |
| 3 | `py verktyg/fas6/egna_kontroller.py` | Exakt omräkning av svar som skripten inte skriver ut | 0 | 5 av 5 stämmer |
| 4 | `py verktyg/fas6/avvikelser.py` | AV-1, AV-15, AV-17, AV-19: status, korrekt_md, hänvisning; inga oförklarade skillnader | 0 | Avvikelser totalt: 23. Som påverkar svaret: AV-1, AV-15, AV-17, AV-19. Svar med status endast-omraknat: 12 (alla i uppgifter där lösningen saknas). |
| 5 | `py verktyg/fas6/utdrag.py` | Utökning: alla svarsutdrag sökta efter avklippta utdrag | 0 | 303 utdrag lästa, 1 flaggade, 0 oförklarade, 0 inaktuella förklaringar [] |
| 5, 6, 9 | `py verktyg/fas6/sammanstall.py` | Varje uppgift i urvalet (steg 5) och alla 173 (steg 6/9) har ett resultat; varje FYND har en åtgärd | 0 | FYND: 19. rattat: 13, anmarkning: 2, motiverat: 4 |
| 7 | `node verktyg/fas6/katex_kontroll.js` | All LaTeX genom text.js och KaTeX 0.16.11 | 0 | 205 filer, 2971 textfält, 8207 formler. Fynd: 9 {"ensamt **":8,"ensamt $":1}. |
| 2 | sha256 av `kallmaterial/` | Källkopian är orörd | 0 | 441 filer, 0 ändrade, 0 nya |

## Steg 3: verifieringsskripten

`verktyg/fas6/kor_skript.py`, körd 2026-12-18 23:58 med Python 3.14.6 och sympy 1.14.0, scipy 1.18.1, numpy 2.5.2. 157 skript (154 uppgiftsskript + 3 AI-kontrollskript): 157 med felkod 0 och utskrift. Varningar på stderr: 2 (M0055M_2025-03-13_u5, M0068M_seminarie_PS3a_u6; scipy: för få delintervall, resultaten stämmer ändå). Skript som ändrats efter körningen: 0, så körningen gäller för dagens skript.

## Steg 5: visuell kontroll mot pdf-sidorna

Urvalet görs av `verktyg/fas6/urval.py` med fast frö. Varje uppgift i urvalet jämförs som bild med posten: uppgiftstext, deluppgifter, poäng, officiellt och korrekt svar. Resultatfiler: `verktyg/fas6/visuellt/`.

| Kategori | Uppgifter | Kontrollerade | Andel |
|---|---|---|---|
| Thomas tentor (inkl. M0072M) | 19 | 19 | 100 % |
| M0055M | 84 | 31 | 37 % |
| Problemseminarier | 52 | 13 | 25 % |
| AI-genererade | 18 | 18 | 100 % |

Skäl till att en uppgift kom med (en uppgift kan ha flera): slumpurval 24, figur-med-orientering 19, stromberg 19, ai-genererad 18, handskriven-med-anm 9, avvikelse 4. Slumpurvalet: 24 av 116 övriga M0055M- och seminarieuppgifter (20.7 %, kravet är minst 20 %).

**Utökning:** två fynd var avklippta svarsutdrag. `verktyg/fas6/utdrag.py` söker därför igenom alla svarsutdrag i databasen (provat: skriptet fångar båda de ursprungliga felen). Det hittade ett nytt fall, som är rättat (se Rättelser). Övriga fynd var enstaka; saknade figurer i konverteringen söktes redan i alla pdf:er av `verktyg/fas6/figurer_pdf.py`.

## Steg 6 och 9: andra granskningen av svar och kapitel

Varje uppgift (alla, inte ett urval) granskades i en separat genomgång: svaret togs först fram ur lösningen utan att posten lästes, och jämfördes sedan med `officiellt_md`, `korrekt_md`, `status` och det maskinläsbara svaret. Kapitlen lästes om mot lösningen. Resultatfiler: `verktyg/fas6/granskning/`.

| Jämfört | OK | FYND |
|---|---|---|
| text | 78 | 3 |
| poang | 80 | 1 |
| svar | 80 | 1 |
| svar | 170 | 3 |
| kapitel | 162 | 11 |
| titel | 173 | 0 |

(De tre första raderna är steg 5, de tre sista steg 6/9.)

Alla 19 FYND har en åtgärd i `verktyg/fas6/atgarder.json`: rattat 13, anmarkning 2, motiverat 4. Fynd och åtgärd per uppgift står i `verktyg/fas6/ut/sammanstallning.md`.

## Steg 7: KaTeX

`205 filer, 2971 textfält, 8207 formler. Fynd: 9 {"ensamt **":8,"ensamt $":1}.` Fynden: 8 × ensamt **, 1 × ensamt $. De ensamma `**` uppstår när deluppgifterna delas upp: i originalet står t.ex. `**a) dubbelintegralen** (3p)`, och markören `**a) ` ingår inte i deluppgiftens `text_md`. Det ensamma `$` är ett backslash-fel från förra projektet (`$\ne 0$` blev radbrytning + ”e 0$”) i `verifiering.metod_md` för M0055M 2026-03-12 u1. Hela databasen är sökt efter samma skada: inga fler fall. Originaltexten ändras inte; visningen rättas i fas 7.

## Steg 8: kritiska figurer, tredje jämförelsen

Databasen har 109 figurer, varav 3 markerade `kritisk`. Alla är jämförda en tredje gång mot pdf-sidan:

- **M0055M_2026-03-12_u6 u1**: 150 dpi. Kurva utan pilar, ändpunkter, självskärning i (9/4, 3/4) och öglan stämmer med bilden och parametriseringen. Två egna fel rättade (se Rättelser).
- **M0055M_2026-03-12_u6 l1**: 150 och 400 dpi. De tre pilarna och etiketterna stämmer med bilden och med växande t.
- **M0068M_2026-08-27_u5 l1**: 110 och 400 dpi. Skrafferad halvskiva, σ med två pilar åt vänster, högra pilen på γ moturs och etiketterna stämmer. Axlarnas utsträckning rättad. Den vänstra pilspetsen på γ går inte att avgöra (står i osakert).

## Rättelser i fas 6 (19 uppgifter)

Alla rättelser är gjorda i fas 4-skripten (`verktyg/fas4/`) och omkörda. Efter varje omgång visade en diff av `databas/manuellt/` bara de avsedda fälten. Skriptet kontrollerar att varje rättelse finns i databasen.

| Uppgift | Fält | Steg | Vad |
|---|---|---|---|
| M0068M_seminarie_PS2_u6 | svar korrekt_md | 7 | `30\,^\circ` gick inte att rendera i KaTeX; nu `30\,{}^\circ`. |
| M0055M_2026-03-12_u6 | figurer u1 och l1 | 8 | ”ögla runt origo” ändrat till ”ögla som går genom origo” (origo ligger på öglan); y-axelns utsträckning uppmätt till [−1,0; 4,0]. |
| M0068M_2026-08-27_u5 | figur l1 | 8 | Axlarnas utsträckning uppmätt (194 px per enhet): x [−2,9; 3,8], y [−2,4; 1,3]. |
| M0055M_2025-03-13_u1 | svar b officiellt_md | 5, 6 | Utdraget var avklippt mitt i skalärprodukten (”vektor = 10”); nu hela ledet. |
| M0055M_2024-10-23_u7 | svar a officiellt_md, anmärkning | 6 | (a) utdraget slutade vid ”enligt”; nu meningen, formeln och ”förutsatt att …”. (b) intern anmärkning: delintegralerna står i omvänd ordning i originalet, summan 5π/24 är rätt. |
| M0055M_2025-08-28_u3 | svar b korrekt_md | 6 | Definitionen av u och v tillagd. |
| M0055M_2025-05-28_u5 | kapitel | 9 | 15.7 borttaget: ren volym, ingen massa (praxisregeln). |
| M0068M_2026-08-27_u3 | kapitelmotivering 15.2 | 9 | ”0 < x ≤ 4/y” ändrat till ”1 ≤ x ≤ 4/y” (lösningen integrerar från 1). |
| M0055M_2024-05-28_u2 | svar b officiellt_md | 5 (utökning) | Andra utdraget tappade det inledande ”+” i en summa över två rader; nu ”$+ 4x^2 f_{22} …$”. Hittat av utdrag.py. |
| M0068M_seminarie_PS1_u1 | figurer | F1 | Figuren som konverteringen saknar är beskriven mot pdf-sidan och tillagd som u1 (ankare null). |
| M0068M_seminarie_PS1_u2 | figurer, kapitel | F1, F4 | Figuren tillagd som u1 (ankare null). Kapitel 8.2 i stället för 12.3 (plan kurva). |
| M0068M_seminarie_PS1_u5 | figurer | F1 | Figuren tillagd som u1 (ankare null). |
| AI_A_u3 | kapitel | F2 | 15.4 bara för (a); 15.6 för (b). |
| AI_A_u4 | kapitel | F2 | 15.4 ersatt med 15.6. |
| AI_B_u4 | kapitel | F2 | 15.4 ersatt med 15.6. |
| AI_C_u3 | kapitel | F2 | 15.4 ersatt med 15.6 för (b). |
| AI_C_u5 | kapitel | F2 | 15.4 ersatt med 15.6. |
| M0068M_2026-08-27_u1 | kapitel | F3 | Huvudkapitel 15.4 (metoden), 15.2 också. |
| M0068M_2026-08-27_u5 | kapitel | F3 | Huvudkapitel 17.3 för (b) (Greens sats), 16.4 också. |
| M0068M_2026-08-27_u4 | svarighet.per_del | fas 5, fråga 2 | (a) har nivå 2 som deluppgift, samma som PS1 u10 (samma moment). Rangordningen är oförändrad. |

Dessutom har 7 uppgifter fått en intern anmärkning (”Fas 6 …”, inte synlig på sidan) om saker i originalet eller konverteringen: M0055M_2024-10-23_u7, M0055M_2025-01-14_u7, M0055M_2026-03-12_u1, M0068M_seminarie_PS1_u1, M0068M_seminarie_PS1_u2, M0068M_seminarie_PS1_u5, M0068M_seminarie_PS4_u5.

## Beslut (2026-12-19)

Jonatan: ”gör va du tror passar bäst”. Besluten följer plan.md fas 4c.

- **F1.** Figurer som saknas i konverteringen (PS1 u1, u2, u5) läggs in i figurer[] med ankare = null, beskrivna direkt mot pdf-sidan. Schemat, importen och valideringen tillåter det; valideringen kräver källsida och färdig beskrivning (två nya mutationstester).
- **F2.** z innerst och sedan polärt i en trippelintegral ger 15.6 (cylindriska koordinater), som i Thomas uppgifter. Ändrat i AI_A u3 och u4, AI_B u4, AI_C u3 och u5. 2D-variabelbyten med jacobian (2025-01-14 u5, PS3b u5) behåller 15.4; M0055M 2024-01-09 u7 har inte mönstret.
- **F3.** Huvudkapitlet är metoden i lösningen (plan.md 4c), även för Thomas uppgifter: 2026-08-27 u1 får 15.4 och u5 17.3. Kapitlen ur kurs.json finns kvar som också-kapitel, och kapitel_kursverktyget står kvar ordagrant.
- **F4.** PS1 u2 får 8.2 (plan kurva). Oförändrade: 2025-03-13 u7 (16.6 används i både b och c), PS3a u7 (symmetri får inget eget kapitel), 2024-01-09 u4 (ett variabelbyte som bara antyds räknas inte).
- **F5.** De tillagda också-kapitlen i KAPITEL_JAMFORELSE.md godkänns: de följer regeln att metoden ska synas i källan.
- **Fas 5:1.** Ovanlighet för moment som saknas bland ankarna står kvar: skalan är förankrad i Thomas tentor, och ett moment han inte har examinerat är ovanligt i förhållande till dem.
- **Fas 5:2.** PS1 u10 behåller nivå 2; ankarets deluppgift aug u4 (a), samma moment, sänks från 3 till 2. Rangordningen av ankarna ändras inte.

## Vad som återstår

1. **Inga öppna frågor.** Besluten står i avsnittet Beslut och kan ändras av Jonatan.
2. **Visningen i fas 7:** 9 KaTeX-fynd (se steg 7).
3. **Kvarstående osäkerhet i data**, redovisad i posterna och synlig för den som bygger sidan: 1 post med `osakert` på uppgiftsnivå (M0072M:s poäng, beslut 2026-12-18) och 39 poster med en figur där något inte går att avgöra från bilden (`rekonstruktion.osakert`, t.ex. den vänstra pilspetsen på γ i M0068M_2026-08-27_u5 l1).
