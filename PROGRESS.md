# PROGRESS

Aktuell fas: 7 (export) – klar. Alla faser i plan.md är gjorda.
Senast klart: Fas 7 (2026-12-19). `py build.py` skriver `dist/uppgiftsbank.js` och `.json`.
Nästa enhet: inget kvar i planen. Nästa steg är att bygga hemsidan ovanpå `dist/uppgiftsbank.js` (ingår inte i den här planen).

## Beslut
- 2026-12-18: Jonatan besvarade planens frågor 1–8, se `plan.md` avsnittet Beslut.
- 2026-12-18: `INVENTERING.md` godkänd (Jonatan gick vidare till öppna frågorna). Svar på fas 1-frågorna:
  1. M0072M: "ingen aning". Därför gäller förslaget: id `M0072M_2026-05-29_u6`, under tillfället M0068M_2026-05-29 som alternativ till u6. Poängen sätts till `null` med `OSÄKER` och båda värdena (systemet 10, pdf:en 5 för övriga). Ingen siffra väljs.
  2. M0072M:s svårighetsgrad lämnas tom med motivering: ja.
  3. AI-id `AI_A_u1` … `AI_C_u6`: ja.
- 2026-12-18: Jonatan skrev "fortsätt" efter piloten. Tolkat som OK på piloten (planen: "STOPP efter piloten, sedan resten utan stopp"). Öppna frågor 1–3 är inte uttryckligen besvarade; resten görs enligt pilotens principer (se nedan), så att Jonatan kan ändra dem i efterhand.
- 2026-12-18: **Beslut 9 (Jonatan): spara vilka kapitel uppgifterna hör till.** Varje uppgift får huvudkapitel, eventuella fler kapitel, vilka deluppgifter varje kapitel gäller och en motivering. För Thomas uppgifter sparas också kapitlen ur kursverktygets `kurs.json`, och skillnader listas. Se `plan.md` fas 4c. Inlagt i schema, validering (5 nya mutationstester), exempelposter och README.
- 2026-12-18: Jonatan: "ja" till att börja fas 5.
- 2026-12-18: Jonatan: "låter bra" om ankarna. Rangordningen godkänd, ankarna ligger på nivå 2–4 (1 och 5 är lediga för uppgifter utanför Thomas spann), och alla fem kriterier väger lika.
- 2026-12-18: **Jonatans svar på fas 4-frågorna:** 1 ja (också-kapitel när metoden faktiskt används), 2 ja (formen på `korrekt_md`), 3 ja (detaljnivån i figurerna), 4 "du kan bestämma", 5 "vet inte", 6 ja.
  - **Fråga 4, mitt beslut:** ett också-kapitel tas bara med när metoden syns i källan, alltså i uppgiftstexten, det officiella svaret eller lösningen. En väntad metod räcker inte, och inte heller vår egen omräkning. Därför har fyra kapitel tagits bort: 15.4 i M0055M 2025-10-21 u5 och u7, 17.3 i 2026-01-13 u6 och 17.4 i 2026-01-13 u7.
  - **Fråga 5:** valet står kvar tills vidare: 14.3 som huvud och 14.2 som också, när ett bivillkor löses genom parametrisering (M0055M 2025-05-28 u3, PS2 u6–u7). Jonatan kan ändra det senare.
  - **Fråga 6:** AV-13 kopplas nu till PS2 u3 och u9 i stället för u3 och u10 (`AV_EXTRA` i `verktyg/importera.py`, med kommentar). Källans "3, 10" står kvar ordagrant i `uppg_md`, och `kallmaterial/` är orört.
- 2026-12-18: Jonatan: "fortsätt" efter fasrapporten för fas 5. Tolkat som OK att börja fas 6. Öppna frågor 1–2 från fas 5 är inte besvarade och står kvar.

- 2026-12-19: Jonatan om F1–F5 och fas 5-frågorna 1–2: "gör va du tror passar bäst". Besluten (står också i `KONTROLLRAPPORT.md`):
  - F1: figurer som saknas i konverteringen läggs in i `figurer[]` med `ankare: null` (PS1 u1, u2, u5, beskrivna mot pdf:en). Schemat, `importera.py` och `validera.py` är ändrade, med två nya mutationstester.
  - F2: z innerst och sedan polärt i en trippelintegral ger 15.6 (AI_A u3 och u4, AI_B u4, AI_C u3 och u5).
  - F3: huvudkapitlet är metoden, också för Thomas: 2026-08-27 u1 → 15.4, u5 → 17.3. kurs.json-kapitlen står kvar som också.
  - F4: PS1 u2 → 8.2; övriga tre oförändrade. F5: tilläggen godkända.
  - Fas 5: fråga 1 står kvar; fråga 2: ankaret aug u4 (a) per del 3 → 2.
  - Diff av `databas/manuellt/` före och efter: bara de 11 avsedda filerna.

## Miljö
- Python 3.14.6 via `py` (inte `python`, som är Microsoft Store-aliaset)
- sympy 1.14.0, scipy 1.18.1, numpy 2.5.2, pyyaml 6.0.5, jsonschema 4.26.0, PyMuPDF 1.28.2
- Node v24.18.1 (för KaTeX-kontrollen i fas 6)
- Kör skript med `PYTHONIOENCODING=utf-8` i Git Bash, annars blir å/ä/ö fel i terminalen.

## Fas 0 – Förberedelse
- [x] Källmappen kopierad till `kallmaterial/` (441 filer, 47 MB). Originalmappen är inte ändrad.
- [x] `kallmaterial/checksums.sha256` skapad. Kopian är bitidentisk med originalet (diff av sha256 för alla 441 filer).
- [x] Python-paket installerade (pyyaml, jsonschema, pymupdf). Ett verifieringsskript provkört (`M0068M_2026-10-20_u4.py` → $12\pi$).
- [x] Mappstruktur skapad: `databas/{schema,taxonomi,tillfallen,uppgifter,relationer,dokumentation}`, `verifiering/`, `verktyg/`, `dist/`.

**Kontroll av att källkopian är orörd** (görs efter varje fas där skript körs i `kallmaterial/`):
`cd kallmaterial && find . -type f ! -name checksums.sha256 -print0 | sort -z | xargs -0 sha256sum | diff - checksums.sha256`
Senast körd: 2026-12-19 i fas 6, steg 10. Orörd.

## Fas 1 – Inventering
- [x] A: 154 uppgiftsfiler lästa (bokstavlig frontmatterparser, se fynd 1)
- [x] B: uppgiftsrubriker i alla 24 konverterade frågekällor (båda kopiorna för Strömberg)
- [x] C: poängsekvenser i `_INDEX.md` (12 M0055M-tentor)
- [x] D: AI-tentorna A, B, C (tenta, lösning, motivering, snabbsvar)
- [x] Ordagrant-kontroll: uppgiftstext i uppgiftsfil ⊂ konverterad källfil
- [x] Delpoäng och delbokstäver
- [x] Textlikhet mellan alla par (kopior)
- [x] AV-1 till AV-23 kopplade till uppgifter
- [x] M0072M-uppgiften kontrollerad mot pdf (s. 2 som bild)
- [x] AI-kontrollskripten körda: alla stämmer
- [x] `INVENTERING.md` genererad (`verktyg/inventering.py`, `verktyg/inventering_tabeller.py`, mall `verktyg/mallar/INVENTERING_mall.md`)
- [x] `plan.md` rättad med de bekräftade siffrorna

## Fas 2 – Schema och taxonomi
- [x] Källor för taxonomin lästa (uppgiftstyper, kursplanmoment, knep, svarsformer, kapitel i `kurs.json`)
- [x] `databas/schema/` – JSON Schema för alla entiteter
- [x] `databas/kategorier.json`, `databas/personer.json`
- [x] `databas/taxonomi/` – uppgiftstyper, kursplanmoment, knep, svarsformer (+ mappning från fritext), kapitel
- [x] Exempelpost Strömberg: `M0068M_2026-05-29_u4` (deluppgifter, fel i originalet, handskriven lösning, figurer)
- [x] Exempelpost M0055M: `M0055M_2024-03-14_u2` (endast svar)
- [x] Exempelpost seminarium: `M0068M_seminarie_PS4_u5` (kopia, figur, svar inne i lösningen)
- [x] Exempelpost AI: `AI_A_u5` (deluppgifter, motivering)
- [x] Exempelpost tillfälle: `M0068M_2026-05-29`
- [x] `verktyg/validera.py` – schemavalidering + referenskontroller, körd på exemplen
- [x] `README.md` – datamodellen
- [x] `verktyg/test_validera.py` – mutationstest: 14 avsiktliga fel, alla fångade
- [x] Verifieringsskripten kopierade till `verifiering/` (154) och `verifiering/ai/` (3), sha256-kontrollerade
- [x] `databas/dokument.json` (43 dokument, sidantal stämmer med förra inventeringen för alla 32 pdf:er)

## Fas 3 – Automatisk import
- [x] Beslut 2026-12-18 (Jonatan: "kör") – fas 2 godkänd
- [x] `databas/manuellt/` införd: handarbete läggs ovanpå importen; de fyra exemplens manuella fält flyttade dit; `verktyg/exempelposter.py` borttagen
- [x] `verktyg/importera.py`: 173 uppgifter, 24 tillfällen, avvikelser (23), konverteringsfel (37), likheter (37), dokumentation (15 texter)
- [x] `verktyg/validera.py` utökad (att_gora omräknad, kort/kapitel ur kurs.json, kopior åt båda håll, AV-anmärkningar, M0072M ordagrant, relationsfiler, dokumentationskopior, uppgifts- och lösningstext ordagrant i de kontrollerade konverteringarna)
- [x] Validering: 0 fel, 984 varningar (bara `att_gora`)
- [x] Mutationstest: 25/25 fångade
- [x] Granskning av det tolkade: AI-fält, tillfällen, figursidor, källhänvisningar
- [x] Källkopian orörd (sha256)

## Fas 4 – Manuell berikning
Handarbetet skrivs till `databas/manuellt/<id>.json` (pilotens källskript: `verktyg/fas4/pilot.py`). Per uppgift: svar per deluppgift (ordagrant officiellt + korrekt + maskinläsbart), kapitel, titel/kort, avslutande text, figurrekonstruktioner mot pdf-bilden.

Pilot (2026-12-18):
- [x] M0068M_2026-05-29_u1 (3 figurer)
- [x] M0068M_2026-05-29_u2
- [x] M0068M_2026-05-29_u3 (1 figur, avslutning)
- [x] M0068M_2026-05-29_u4 (2 figurer; svar/kapitel från fas 2)
- [x] M0068M_2026-05-29_u5 (1 figur)
- [x] M0068M_2026-05-29_u6 (2 figurer)
- [x] M0072M_2026-05-29_u6 (klar vid importen)
- [x] M0055M_2026-03-12_u1
- [x] M0055M_2026-03-12_u2
- [x] M0055M_2026-03-12_u3 (3 figurer)
- [x] M0055M_2026-03-12_u4 (1 figur)
- [x] M0055M_2026-03-12_u5
- [x] M0055M_2026-03-12_u6 (2 figurer, kritiska; avslutning; figurbeskrivning rättad)
- [x] M0055M_2026-03-12_u7 (2 figurer)
- [x] Maskinläsbara svar jämförda med verifieringsskripten: 20/20
- [x] `KAPITEL_JAMFORELSE.md` genererad (`verktyg/kapitel_jamforelse.py`)

**Checklista per uppgift (resten):**
1. `py verktyg/fas4/visa.py <id> --skript` – text, deluppgifter, lösning, figurer, förra analysen, skriptets utskrift.
2. Svar per deluppgift: `officiellt_md` urklippt ordagrant ur lösningen (flera utdrag skiljs med tomrad), `korrekt_md`, `maskinlasbart` (sympy-syntax, `None` för "visa", typning och klassificering), status och AV-nummer, svarsform ur taxonomin, plats i lösningen.
3. Kapitel enligt pilotens princip: ett huvudkapitel; "också" när metoden faktiskt används (polära koordinater i dubbelintegral → 15.4, cylindriska/sfäriska i trippelintegral → 15.6, massa/tyngdpunkt → 15.7 men inte ren volym, flöde genom en del räknat direkt → 16.6, Greens sats → 17.3 osv.). Förkunskaper (envariabelintegration, partiella derivatorna i en extremvärdesuppgift) räknas inte.
4. Titel (och `kort` där det saknas).
5. Varje figur mot pdf-sidan som bild (`py verktyg/fas4/sida.py <dok> <sida> <mapp> [dpi] [utsnitt]`): det som syns hålls isär från det härledda, oklart → `osakert`, figurer där orientering eller gränser avgör svaret → `kritisk`.
6. Skriptfil per tillfälle i `verktyg/fas4/<tillfälle>.py` (hjälpfunktioner i `gemensamt.py`), körs, sedan `importera.py` och `validera.py --delvis` (0 fel).
7. `py verktyg/fas4/jamfor.py <tillfälle>`: alla numeriska löv i `maskinlasbart` ska finnas i skriptets utskrift; symboliska jämförs med sympy; resten kontrolleras för hand och noteras här.

Resten:
- [x] M0068M 2026-08-27 u1–u6 (6 figurer). Jämförelse: 10 löv OK; för hand: u4a (kedjeregelns formler, standard), u5a (nej, $Q_x - P_y = -2y$ enligt skriptet), u6a (helikoid, skriptets textutskrift).
- [x] M0068M 2026-10-20 u1–u6 (1 figur). Jämförelse: alla numeriska löv OK; för hand: u2b (typerna stämmer med skriptets egenvärden), u5a (nej, enligt skriptet), u5b (∇(y² + sin xz) = G, kontrollerat för hand).
- [x] M0055M 2024-01-09 u1–u7 (13 figurer). Jämförelse: 10 löv OK; för hand: u1c (skriptets v = (12, 15, −3) = 3·(4, 5, −1)), u2a (skriptets linje 4x − 2y − 10 = 0 = 2·(2x − y − 5)), u3 (typerna stämmer med skriptets egenvärden), u5a (tolkning), u5b (skriptet ger volymen 1/6 med den officiella ordningen), u6a (∇(x³ + xy²) = F, för hand). **Fynd:** u1c skriver $t \in \mathbb{R}$ där $t \ne 0$ krävs (intern anmärkning).
- [x] M0055M 2024-03-14 u1, u3–u7 (u2 från fas 2; 3 figurer). Källan har bara svar. Jämförelse: 14 löv OK; för hand: u4a (området, härlett ur gränserna; officiellt svar saknas → `ej-verifierbar`), u4b (de nya gränserna beskriver samma område, kontrollerat för hand), u7a (tredje komponenten s − t står i skriptets utskrift).
- [x] M0055M 2024-05-28 u1–u7 (8 figurer). Jämförelse: 14 löv OK; för hand: u1b (skriptets −∇f(P) = (−3, 3) ∥ (−1, 1)), u2a–b (skriptet visar att formlerna stämmer för två testfunktioner), u3 (egenvärdena −8 och −1), u5a (skriptet ger z = 1/2 och x² + y² = 3/4), u7c (skriptets integrand). Två nya kapitelval: 2D-variabelbyte med jacobian → 15.4 (Boken.md: "Change of Variables in Double Integrals" ligger i 15.4); rotation som efterfrågas → 17.1.
- [x] M0055M 2024-08-29 u1–u7 (5 figurer). Jämförelse: 10 löv OK; för hand: u1b (skriptets v = (−2, −6, −3) = −(2, 6, 3)), u2 (egenvärdena).
- [x] M0055M 2024-10-23 u1–u7 (2 figurer). Källan har bara svar. Jämförelse: 12 löv OK; för hand: u1b (skriptet kontrollerar (1, 0, e)·N = 0), u2a (gradienten i P blir (1/2, 3/4) som i skriptet), u3a (skriptets gradient är 0 i båda punkterna), u5a–c (skriptet ger samma värde i alla tre ordningarna), u7a (formulering, `ej-verifierbar`).
- [x] M0055M 2025-01-14 (u1–u7): svar, kapitel, titel/kort och 8 figurer. jamfor: 15 löv OK, 0 saknas; för hand: u2 a/b (skriptets formelskillnad 0), u3 (det H = −2 < 0 ⇒ sadelpunkt), u5 a (skriptets ellips), u6 b (∇φ − F = 0). Figuranmärkningar: u1 l1 tolkad etikett v̄, u4 l1 oklart kryss, u7 l2 oklar streckad båge (i osakert).
- [x] M0055M 2025-03-13 (u1–u7): svar, kapitel, titel/kort och 3 figurer. jamfor: 13 löv OK, 0 saknas; för hand: u2 (taylorpolynomet räknat om, skillnad 0), u4 a/b (gränserna, skärningar (−1/2, 8) och (3, 1)), u5 a (styckvisa arean ger 1/4 och 17/8 vid z = 1,5 och 2,5, som skriptet). Fynd: u6 har knepet udda-term-symmetri, men triangeln är inte symmetrisk; ∬x dA = 0 för att tyngdpunkten har x = 0 (ej ändrat, tas upp i rapporten). Egen rättelse: 2025-01-14 u6 a hade kapitel 16.1 för rotationen, rättat till 17.1 (Gradient, Divergence, and Curl).
- [x] M0055M 2025-05-28 (u1–u7): svar, kapitel, titel/kort och 7 figurer. jamfor: 14 löv OK, 0 saknas; för hand: u2 (skriptets egenvärden: (0, 0) sadel, (−2, −2) max), u5 b (kordan har halva längden √(a² − x²)). Nya fynd (interna anmärkningar, inget ändrat): u5 l2 – skissens etikett (0, √3a/2) bör vara (0, √3 a); u6 – konverterade figurtexten säger 'inga etiketter' men axlarna är märkta x och y.
- [x] M0055M 2025-08-28 (u1–u7): svar, kapitel, titel/kort och 7 figurer. jamfor: 16 löv OK, 0 saknas; för hand: u3 a/b (skriptets testfunktioner ger skillnad 0). Inga nya fynd.
- [x] M0055M 2025-10-21 (u1–u7): svar, kapitel, titel/kort och 2 figurer (agent 1). jamfor: 21 löv OK, 0 saknas; för hand: u2 (k.p. (1/2, 2), positiva egenvärden ⇒ min), u1 b (båda riktningarna ⊥ (0, 1, −1/2)), u6 a ((2, 2) = 2(1, 1)). Redan flaggat vid konverteringen: u1 ∇f(1, 0, 2) ska vara ∇f(2, 0, 1). Att granska: u5 och u7 har 15.4 som 'ocksa' fast källan bara ger svaret (väntad metod).
- [x] M0055M 2026-01-13 (u1–u7): officiell lösning saknas ⇒ status endast-omraknat; svar, kapitel, titel/kort och 4 figurer (agent 1). jamfor: 12 löv OK, 1 saknas; för hand: u1 b ((1, 2)·(−24, 12) = 0, skriptet ger multipeln (12, 24)), u2 ((0, 0) sadel, (±1, ±1) lok. max), u5 b (gränserna y² ≤ x ≤ z, volym 4/15), u7 b (Gauss: 4π − 4πe⁻² = 4π(1 − e⁻²)). Att granska: u7 har 17.4 'ocksa' som väntad metod; u5-figuren har en omärkt uppåtpil (troligen z-axeln, i osakert).
- [x] M0068M seminarie PS1 (u1–u12): svar, kapitel och titel/kort, inga figurer (agent 1). jamfor: 9 löv OK, 10 saknas (alla multipler/omskrivningar, kontrollerade för hand), 6 för hand: u2 (insättning i ellipsen ger 0), u3/u5/u7 (multipler resp. ⊥ gradienten), u4 (planet = 2 × skriptets), u10–u12 (testfunktioner ger skillnad 0); u12 avviker (AV-15). Nytt fynd: u5 och u6 skriver g(x, y)/f(x, y) för funktioner av x, y, z (intern anmärkning, svaren opåverkade).
- [x] M0068M seminarie PS2 (u1–u12): svar, kapitel, titel/kort och 3 figurer (agent 2). jamfor: 13 löv OK, 0 saknas; för hand: u1/u2 (taylorpolynomen räknade om, skillnad 0), u3 (k.p. (0, 0), (1, 1), (−1, −1); samma som kopians original M0055M 2026-01-13 u2, avstämt), u4 (egenvärden ±1,4142 ⇒ sadel, som M0055M 2025-01-14 u3), u5 (punkter och värden räknade om, √7/(2√2) = √14/4); u10 avviker (AV-17). Fynd (kontrollerat): AV-13 är kopplad till u3 och u10, men 'Änpunkter' står i u9 och u10 har inget av stavfelen – kopplingen bör vara u3 och u9 (ej ändrat).
- [x] M0068M seminarie PS3a (u1–u8): svar, kapitel, titel/kort och 6 figurer (agent 2). jamfor: 6 löv OK, 1 saknas, 1 för hand: u2 (gränserna, samma som M0055M 2025-03-13 u4), u6 (skriptet ger numeriskt 1,38624; exakt 2 ln 2 = ln 4, 'saknas' beror på avrundning); u8 avviker (AV-19), korrekt 49/6. Fynd: tipset i u8 säger att alla sidor i T′ är axelparallella, men u + v = 1 är det inte (ingen anmärkning lagd).
- [x] M0068M seminarie PS3b (u1–u6): svar, kapitel, titel/kort och 6 figurer (agent 2). jamfor: 6 löv OK, 0 saknas; för hand: u5 a (ellipsen; samma svar och kapitel som M0055M 2025-01-14 u5). Fynd: skålen i u6-figuren är troligen inte skalenlig (öppning/botten ≈ 1,4 mot väntat √1,25 ≈ 1,12), och konverteringstexten 'buktar svagt inåt' stämmer inte med figuren (i osakert, svaret opåverkat).
- [x] M0068M seminarie PS4 (u1–u4, u6, samt saknad figur i u5): svar, kapitel, titel/kort och 2 figurer (agent 3). jamfor: 8 löv OK, 0 saknas; för hand: u1 a, d och u2 (potentialernas gradientkontroll ger 0), u1 b, e (Q_x − P_y = x resp. rot F = (z, 2x, −3y) ≠ 0 ⇒ ej konservativa).
- [x] M0068M seminarie PS5 (u1–u8): svar, kapitel, titel/kort och 3 figurer (agent 3). jamfor: 15 löv OK, 0 saknas; för hand: u1 a (samma uttryck som skriptet), u3 (rot G − F = 0; G ej entydig, står i korrekt_md; kapitel 17.2 huvud), u4 b (√(4s² + 1)|s| = s√(1 + 4s²) för s ≥ 0), u4 c (skriptet ger −N). Inga nya avvikelser utöver kända AV-23.
- [x] AI-tenta A (u1–u4, u6): svar, kapitel, titel/kort, uppgiftstyper, kursplanmoment, verifiering.metod_md; inga figurer (agent 3). jamfor: 9 löv OK, 2 'saknas' = enhetsvektorn (3/5, 4/5) i u2 a (skriptets (3, 4)/5, för hand); u2 b (egenvärden: max i (0, 0), sadel i (1/2, 3/4)). Lösningarna granskade steg för steg och omräknade i sympy: inga fel.
- [x] AI-tenta B (u1–u6): samma fält (agent 3). jamfor: 13 löv OK, 2 'saknas' = enhetsvektorn (3, −4)/5 i u2 a (för hand); för hand: u2 b (tangentplanet), u3 a (ej-verifierbar motivering; max x² + y² = 6), u5 a (Q_x − P_y = 3x² + 3y² + 2 ≠ 0), u6 a (paraboloid). Fynd: u6 a ber om en bild av ytan men lösningen har ingen (intern anmärkning).
- [x] AI-tenta C (u1–u6): samma fält (agent 3). jamfor: 11 löv OK, 4 'saknas' i u2 b–c (4/25, 3/25, (4, 3)/5; ekvationssystemet löst för hand, skriptet bekräftar h_r = 0, h_θ = −1, |∇h| = 1/5); u2 a (kedjeregelformler härledda). Inga fel i lösningarna. Föräldralösa '**' i AI_A_u3 a/b och AI_C_u3 a/b kvarstår (ej ändrat).

## Fas 5 – Relativ svårighetsgrad
Metod: `plan.md` fas 5. Varje kriterium (steg, räkning, insikt, fällor, ovanlighet) får 0–2 poäng. Nivån bestäms av summan (0–10): ≤ 1 → 1, 2–3 → 2, 4–5 → 3, 6–7 → 4, ≥ 8 → 5. Nivå 3 är en typisk Thomas-uppgift. Ankarna bedöms i `verktyg/fas5/ankare.py`.

Steg 1–2: ankarna, alltså Thomas 18 uppgifter. De bedöms och rangordnas inbördes, och sedan **STOPP** så att Jonatan kan granska.
- [x] M0068M_2026-05-29_u1
- [x] M0068M_2026-05-29_u2
- [x] M0068M_2026-05-29_u3
- [x] M0068M_2026-05-29_u4
- [x] M0068M_2026-05-29_u5
- [x] M0068M_2026-05-29_u6
- [x] M0068M_2026-08-27_u1
- [x] M0068M_2026-08-27_u2
- [x] M0068M_2026-08-27_u3
- [x] M0068M_2026-08-27_u4
- [x] M0068M_2026-08-27_u5
- [x] M0068M_2026-08-27_u6
- [x] M0068M_2026-10-20_u1
- [x] M0068M_2026-10-20_u2
- [x] M0068M_2026-10-20_u3
- [x] M0068M_2026-10-20_u4
- [x] M0068M_2026-10-20_u5
- [x] M0068M_2026-10-20_u6

Steg 3: övriga uppgifter, jämförda med namngivna ankare. En rad per tillfälle; varje uppgift görs för sig. M0072M_2026-05-29_u6 är redan klar (essäfråga, ej bedömd, beslut 2026-12-18).
- [x] M0055M_2024-01-09 (agent 1): nivå 2: u1 u3 u5 u6; 3: u2 u4; 4: u7 (ingen Gauss-ledning). Säkerhet medel: u2, u7.
- [x] M0055M_2024-03-14 (agent 1): nivå 2: u1; 3: u2–u7. Bara svar i källan ⇒ säkerhet medel för alla; u2, u5, u7 nära gränsen.
- [x] M0055M_2024-05-28 (agent 1): nivå 1: u3; 2: u1 u6; 3: u2 u5 u7; 4: u4 (jacobian, ovanligt). Säkerhet medel: u4, u7.
- [x] M0055M_2024-08-29 (agent 1): nivå 2: u1 u2 u4 u5; 3: u3 u7; 4: u6. Säkerhet medel: u6.
- [x] M0055M_2024-10-23 (agent 1): nivå 1: u2; 2: u1; 3: u3 u5 u6; 4: u4 u7. Bara svar i källan ⇒ säkerhet medel för u3–u7.
- [x] M0055M_2025-01-14 (agent 1): nivå 1: u1; 2: u3 u6; 3: u2 u4 u7; 4: u5 (jacobian). Säkerhet medel: u5. Kopior: u3 (nivå 2) → PS2_u4, u5 (nivå 4) → PS3b_u5.
- [x] M0055M_2025-03-13 (agent 2): u1 1, u2 2, u3 3, u4 2, u5 3, u6 3, u7 3. Kopior: u2 (2) → PS2_u2, u4 (2) → PS3a_u2.
- [x] M0055M_2025-05-28 (agent 2): u1 2, u2 2, u3 2, u4 3, u5 2, u6 2, u7 4. Kopia: u6 (2) → PS4_u5. Fem av sju på nivå 2: stickprov i konsistenskontrollen.
- [x] M0055M_2025-08-28 (agent 2): u1 2, u2 2, u3 3, u4 3, u5 4 (max{x,y,z}, idéuppgift), u6 3, u7 3.
- [x] M0055M_2025-10-21 (agent 2): u1 2, u2 2, u3 2, u4 3, u5 2, u6 2, u7 3. Bara svar i källan ⇒ säkerhet högst medel; fem av sju på nivå 2: stickprov i konsistenskontrollen.
- [x] M0055M_2026-01-13 (agent 2): u1 1, u2 2, u3 2, u4 3, u5 3, u6 2, u7 4 (konen, orienteringsfälla). Ingen lösning ⇒ säkerhet högst medel. Kopia: u2 (2) → PS2_u3.
- [x] M0055M_2026-03-12 (agent 2): u1 2, u2 1, u3 2, u4 3, u5 3, u6 3, u7 3.
- [x] M0068M_seminarie_PS1 (agent 3): 12 st: nivå 1: 5, 2: 6, 3: 1. Säkerhet medel: u9–u12. Att granska: u10 (nivå 2) mot aug u4 a (3).
- [x] M0068M_seminarie_PS2 (agent 3): 12 st: nivå 1: 1, 2: 6, 3: 5. Säkerhet medel: u5, u10–u12. Kopior u2, u3, u4 har samma nivå som originalen (2).
- [x] M0068M_seminarie_PS3a (agent 3): 8 st: nivå 1: 3, 2: 4, 3: 1. Säkerhet medel: u7, u8. Kopian u2 har samma nivå som originalet (2).
- [x] M0068M_seminarie_PS3b (agent 3): 6 st: nivå 1: 1, 2: 3, 3: 2. Säkerhet medel: u2, u5, u6. Kopian u5 har nivå 3 mot originalets 4: tipset om gränserna sänker nivån (motiverat).
- [x] M0068M_seminarie_PS4 (agent 3): 6 st (inkl. u5): nivå 1: 2, 2: 4. Kopian u5 har samma nivå som originalet (2).
- [x] M0068M_seminarie_PS5 (agent 3): 8 st: nivå 1: 2, 2: 6. Säkerhet medel: u3, u8.
- [x] AI_A (agent 2): u1 3, u2 2, u3 4, u4 3, u5 2, u6 3 (u6 nära gränsen 2/3).
- [x] AI_B (agent 2): u1 3, u2 2, u3 3, u4 3, u5 4, u6 3.
- [x] AI_C (agent 2): u1 3, u2 4, u3 3, u4 3 (nära gränsen 2/3), u5 3, u6 4 (Stokes saknas bland ankarna).

Steg 5: konsistenskontroll (mallar i `analys/inbordes-likheter.md`, fördelning per kategori) och fasrapport.
- [x] konsistenskontroll (`py verktyg/fas5/konsistens.py`): en rättelse (L3-15), övriga flaggor motiverade, se fasrapporten.
- [x] fasrapport

## Fas 6 – Korrekthetskontroll
Metod: `plan.md` fas 6. Skripten ligger i `verktyg/fas6/`. Resultatet samlas i `KONTROLLRAPPORT.md`, och siffrorna där räknas fram av skript.

Steg 1–2: struktur och ordagrant (automatiskt)
- [x] `py verktyg/validera.py` (full): schema, referenser, ordagrant mot källan och de konverterade originalen, ihopsättning av deluppgifter, poäng, styrtecken, `att_gora` tom. **0 fel, 0 varningar.**
- [x] `py verktyg/fas6/struktur.py`: kontroller som `validera.py` inte gör (antal per kategori, 30 p och 6 × 5 p för Thomas och AI-tentorna, tillfällena har exakt sina uppgifter, unika id, kapitelindexet går att bygga). **7/7 OK.** Kapitel utan uppgifter: 13.1, 13.2, 15.1, 15.3, 16.1, 16.3 (rimligt; 16.3 läses i steg 9).
- [x] `py verktyg/test_validera.py`: mutationstestet fångar allt

Steg 3: verifieringsskripten
- [x] `py verktyg/fas6/kor_skript.py`: kör alla 154 + 3 skript, sparar utdata i `verifiering/utdata/` och kontrollerar felkod och tid. **157/157 felkod 0, alla med utskrift**, 40 s. Två scipy-varningar (för få delintervall): M0055M 2025-03-13 u5 och PS3a u6.
- [x] `py verktyg/fas6/jamfor6.py`: jämför `svar[].maskinlasbart` med den sparade utdatan, med automatisk kontroll av multipler och avrundning. **412 löv: 303 i utdatan, 28 saknas, 81 kan inte jämföras automatiskt** (samma som fas 4; de 81 läses i steg 6).
- [x] varje löv som saknas i utdatan förklaras i `verktyg/fas6/forklaringar.json` (skriptet kräver en förklaring för varje). **28/28 förklarade** (antal framräknade ur `verktyg/fas6/ut/jamfor6.txt`): 18 multipler av en vektor i utdatan, 1 klartext ('(1,0,e).n = 0'), 9 räknade exakt i `verktyg/fas6/egna_kontroller.py` (AI A2a, B2a, C2b, C2c, PS3a u6): alla stämmer.

Steg 4: avvikelser
- [x] `py verktyg/fas6/avvikelser.py`: AV-1, AV-15, AV-17 och AV-19 har `avviker`, rätt `korrekt_md` och hänvisning. Ingen annan uppgift har ett `korrekt_md` som skiljer sig från det officiella utan förklaring. **0 fel:** de fyra uppfyller alla 7 krav; 12 `endast-omraknat` (alla i 2026-01-13, där lösningen saknas); 5 `ej-verifierbar` (formuleringar) läses i steg 6.

Steg 5: visuell kontroll mot pdf (urval: `py verktyg/fas6/urval.py`, fast frö; * = slumpad)
Per uppgift jämförs pdf-sidorna som bild med posten: uppgiftstext, deluppgifter, poäng, officiellt svar och korrekt svar. Fynden skrivs i `verktyg/fas6/visuellt/<tillfälle>.md`.
- [x] AI_A: u1 u2 u3 u4 u5 u6 (agent V4): 0 fynd
- [x] AI_B: u1 u2 u3 u4 u5 u6 (agent V4): 0 fynd
- [x] AI_C: u1 u2 u3 u4 u5 u6 (agent V4): 0 fynd. Notering: rubrikerna i A2, A3, A5, B2–B6, C2, C3 och C6 saknar "(5p)", men delpoängen summerar till 5 och försättsbladet anger 6 × 5 = 30.
- [x] M0055M_2024-01-09: u2* u3* u5* u6 u7
- [x] M0055M_2024-03-14: u6
- [x] M0055M_2024-05-28: u6* u7
- [x] M0055M_2024-08-29: u3* u6 u7
- [x] M0055M_2024-10-23: u4*
- [x] M0055M_2025-01-14: u1 u3 u5 u7
- [x] M0055M_2025-03-13: u1* u3* u4* u5*
- [x] M0055M_2025-08-28: u2 u5* u7
- [x] M0055M_2025-10-21: u2* u6
- [x] M0055M_2026-01-13: u1* u3* u6* u7
- [x] M0055M_2026-03-12: u1 u6
- [x] M0068M_2026-05-29: u1 u2 u3 u4 u5 u6 M0072M-u6
- [x] M0068M_2026-08-27: u1 u2 u3 u4 u5 u6
- [x] M0068M_2026-10-20: u1 u2 u3 u4 u5 u6
- [x] M0068M_seminarie_PS1: u1* u4* u12
- [x] M0068M_seminarie_PS2: u4* u8* u10
- [x] M0068M_seminarie_PS3a: u8
- [x] M0068M_seminarie_PS3b: u1* u4*
- [x] M0068M_seminarie_PS4: u5* u6*
- [x] M0068M_seminarie_PS5: u7 u8*

Steg 6 och 9: andra granskningen av svar och kapitel (separat genomgång, utan fas 4:s anteckningar)
Per uppgift tas svaret först fram ur lösningen utan att titta på posten. Sedan jämförs det med `korrekt_md`, `officiellt_md` och `status`, och kapitlen läses om mot lösningen. Fynden skrivs i `verktyg/fas6/granskning/<tillfälle>.md`.
- [x] AI_A
- [x] AI_B
- [x] AI_C
- [x] M0055M_2024-01-09
- [x] M0055M_2024-03-14
- [x] M0055M_2024-05-28
- [x] M0055M_2024-08-29
- [x] M0055M_2024-10-23
- [x] M0055M_2025-01-14
- [x] M0055M_2025-03-13
- [x] M0055M_2025-05-28
- [x] M0055M_2025-08-28
- [x] M0055M_2025-10-21
- [x] M0055M_2026-01-13
- [x] M0055M_2026-03-12
- [x] M0068M_2026-05-29
- [x] M0068M_2026-08-27
- [x] M0068M_2026-10-20
- [x] M0068M_seminarie_PS1
- [x] M0068M_seminarie_PS2
- [x] M0068M_seminarie_PS3a
- [x] M0068M_seminarie_PS3b
- [x] M0068M_seminarie_PS4
- [x] M0068M_seminarie_PS5

Resultat steg 5 och 6/9 (`py verktyg/fas6/sammanstall.py`): steg 5 81/81 uppgifter, steg 6/9 173/173. 19 FYND, alla med en åtgärd i `verktyg/fas6/atgarder.json` (sammanstall.py kräver det): 6 rättade, 2 anmärkningar, 1 motiverat, 10 väntar på frågorna F1–F4. Agenternas resultatfiler är inte ändrade.
- [x] Utökning enligt plan 6.5 (två fynd var avklippta svarsutdrag): `py verktyg/fas6/utdrag.py` söker igenom alla 303 svarsutdrag. Provat genom att lägga tillbaka de två gamla felen: båda fångas. **Nytt fynd, rättat:** M0055M 2024-05-28 u2 (b), andra utdraget tappade det inledande "+" (i `verktyg/fas4/M0055M_2024-05-28.py`, omkört; diff av `databas/manuellt/`: bara det fältet). 1 flagga förklarad (2024-03-14 u4 b frågar bara efter integralen).

Steg 7: KaTeX
- [x] `node verktyg/fas6/katex_kontroll.js`: alla textfält körs genom `text.js` och KaTeX 0.16.11 (samma som M0067M-sidan), och varje formel som inte renderas listas. 2956 textfält, 8169 formler. **Rättat:** PS2 u6 `korrekt_md` (vårt eget fält) hade `30\,^\circ` som KaTeX inte kan rendera; nu `30\,{}^\circ` (i `verktyg/fas4/M0068M_seminarie_PS2.py`, omkört, bara den raden ändrad). Kvar: 8 ensamma `**` i deluppgifter (kända, fas 7) och 1 ensamt `$` i M0055M 2026-03-12 u1 `verifiering.metod_md` (nytt fynd, se nedan).

**Fynd under steg 7:** i förra projektets uppgiftsfil `uppgifter/M0055M_2026-03-12_u1.md` (rad 98–99, avsnittet Verifiering) har `$\ne 0$` blivit radbrytning + "e 0$" (det kända backslash-felet). Databasen kopierar texten ordagrant, så felet finns i `verifiering.metod_md`. Hela databasen är sökt efter samma skada (`\n` följt av abla, eq, e, u, ot …, och vagnretur `\r`): inga fler fall. Tas upp i rapporten; visningen rättas i fas 7.

Steg 8: kritiska figurer, tredje jämförelsen mot pdf:en
- [x] M0055M_2026-03-12_u6 u1 (150 dpi): röd kurva utan pilar, ändpunkterna, självskärningen i (9/4, 3/4) och punkterna på öglan stämmer med bilden och parametriseringen. **Egen rättelse:** beskrivningen sa "ögla runt origo", men origo ($t = 0$) ligger på öglan ($-\sqrt3/2 \le t \le \sqrt3/2$), vilket också syns i bilden. Nu: "ögla som går genom origo". y-axelns utsträckning är rättad från [−1,3; 2,5] till uppmätt [−1,0; 4,0]. Rättat i `verktyg/fas4/pilot.py` och omkört.
- [x] M0055M_2026-03-12_u6 l1 (150 och 400 dpi): de tre pilarna (nedåt efter (2, 2), uppåt på öglans vänstra sida, mot (4, 0)) stämmer med bilden och med växande $t$. Etiketterna stämmer. Samma ordrättelse ("ögla som går genom origo").
- [x] M0068M_2026-08-27_u5 l1 (110 och 400 dpi): skrafferad halvskiva D, σ med två pilar åt vänster, den högra pilen på γ moturs, och etiketterna stämmer. Den vänstra pilspetsen på γ är fortfarande inte entydig (står kvar i osakert). **Egen rättelse:** axlarnas utsträckning är uppmätt (194 px per enhet) och rättad från x [−2,6; 3,2], y [−2,5; 0,6] till x [−2,9; 3,8], y [−2,4; 1,3]. Rättat i `verktyg/fas4/M0068M_2026-08-27.py`.

Efter rättelserna: diff av alla 172 manuella filer visar bara de avsedda fälten i de två uppgifterna. `importera.py` och `validera.py` ger 0 fel och 0 varningar, och KaTeX ger samma 9 fynd som förut.


### Avstämning efter agenterna (2026-12-19)
Steg 5 och 6/9 är gjorda av agenterna (V1–V4, G1–G6). `py verktyg/fas6/sammanstall.py`: steg 5 81/81 (5 med FYND), steg 6/9 173/173 (14 med FYND). Underlaget i scratchpad skapas på nytt med `py verktyg/fas6/paket.py <mapp>`.

**Avstämt och rättat** (i fas 4-skripten, omkört; diff mot kopian före: bara de 10 avsedda manuella filerna ändrade):
- 2024-10-23 u7 (a): `officiellt_md` var avklippt före formeln (en sidmarkering ligger mitt i meningen). Nu tre utdrag: meningen, formeln och "förutsatt att …". (b): intern anmärkning om att originalet skriver delintegralerna i omvänd ordning (13π/192 och 9π/64, omräknat). Summan 5π/24 är rätt.
- 2025-05-28 u5: 15.7 borttaget (ren volym, enligt praxisregeln).
- 2026-08-27 u3: kapitelmotiveringen "0 < x ≤ 4/y" ändrad till "1 ≤ x ≤ 4/y" (lösningen integrerar från 1).
- 2025-08-28 u3 (b): `korrekt_md` har nu med definitionen av u och v.
- Interna anmärkningar om konverteringen: 2025-01-14 u7 ("del del" rättat tyst), PS4 u5 ("(5 p)" i pdf:en, `poang` null), PS1 u1, u2 och u5 (figurer som saknas i konverteringen), 2026-03-12 u1 (dekorfoto som saknas).
- 2025-03-13 u1 (b), "avklippt officiellt_md": databasen har hela ledet. `M0055M_2025-03-13.py` ändrades 00:12, alltså efter agenternas rapporter, och var troligen min rättelse av just detta. Den gamla versionen går inte att se.
- 2026-03-12 u6, "(1,8; 1)": redan känt och dokumenterat i anmärkningen från fas 4.
- `verktyg/fas6/figurer_pdf.py`: förstår nu `<!-- ark N -->` och flaggar sidor med fler bilder än figurrader. Kvar efter granskning med ögat: PS1 s. 1–2 (äkta, se ovan), tenta260312_losn s. 1 (dekorfoto) och två pärmblad med logotyp (inga fynd).

**Klart efter avbrottet (2026-12-19):**
1. Kontrollkedjan omkörd: 0 fel överallt (se `KONTROLLRAPPORT.md`, som kör den på nytt).
2. Åtgärden för varje FYND står i `verktyg/fas6/atgarder.json` (i stället för i agenternas filer, som lämnas orörda).
3. Steg 10 klart, se nedan.

**Frågor till Jonatan** (står också i Öppna frågor och i `KONTROLLRAPPORT.md`):
- F1. **Figurer som saknas i konverteringen** (PS1 u1, u2, u5): en figur kräver i dag en figurrad i texten. Ska schemat tillåta tillagda figurer, eller räcker anmärkningen?
- F2. **z innerst och sedan polärt i en trippelintegral**: AI-tentorna, M0055M 2024-01-09 u7, 2025-01-14 u5 och PS3b u5 har 15.5 + 15.4. Thomas uppgifter (kurs.json) har 15.6. Det är inkonsekvent. Förslag: 15.6 överallt (det är cylindriska koordinater).
- F3. **Huvudkapitlet i Thomas uppgifter följer kurs.json, inte metoden**: 2026-08-27 u1 (15.2, räknas helt polärt) och u5 (16.4, b löses med Green). Ändra eller låt stå?
- F4. Bedömningsfrågor: 2025-03-13 u7 (huvud 16.6 eller 17.4), PS1 u2 (12.3 eller 8.2), PS3a u7 (15.1 för symmetri?), 2024-01-09 u4 (15.4 för variabelbytet som bara antyds i kommentaren?).
- F5. Skillnaderna mot `kurs.json` (`KAPITEL_JAMFORELSE.md`, 9 av 18 uppgifter): alla är tillagda också-kapitel, huvudkapitlet är alltid detsamma som i kurs.json. Plan steg 9 kräver att Jonatan avgör dem. Godkänns de?

Steg 10:
- [x] `KONTROLLRAPPORT.md`, genererad av `py verktyg/fas6/rapport.py` (kör alla kontroller på nytt, felkod 1 vid fel). **Alla kontroller utan fel.**
- [x] källkopian orörd (sha256, 441 filer, i rapport.py och med kommandot under fas 0). Senast körd 2026-12-19.
- [x] fasrapport

## Fas 7 – Export och dokumentation
- [x] `build.py`: kör kontrollerna (validera, struktur, avvikelser, utdrag, sammanstall, jamfor6). Bygger exporten och lägger 9 visningsrättelser som `*_visning_md` bredvid orörda original. Kör KaTeX på exporten (0 fynd krävs) och skriver först därefter. 15 s. Provat: med ett inplanterat styrtecken avbryts bygget och `dist/` lämnas orörd.
- [x] `verktyg/fas6/katex_kontroll.js` kan nu också kontrollera en exportfil (`node … <fil>`).
- [x] README: avsnittet Export (toppnivå, visningsregeln), kapitelpraxis, `ankare: null`, 27 mutationstester.
- [x] Testskript i scratchpad (`fas7/test_bank.js`, inte i projektet): laddar `uppgiftsbank.js` som en sida gör och hittar Gauss-uppgifterna (13), en slumpad 30-poängstenta av Thomas uppgifter, kapitel 15.5 (17 huvud, 9 också), svårighet 4–5 (19) och en uppgift med AV-1. Alla frågor gick att besvara.
- [x] Källkopian orörd (sha256, 2026-12-19).

## Öppna frågor
Fas 6, F1–F5: avgjorda 2026-12-19 (se Beslut).

Fas 4-frågorna 1–6 är besvarade, se Beslut. Fråga 5 står kvar tills vidare.

Fas 5, ankarna: besvarade (se Beslut).

Fas 5, resten (Jonatan, inget av detta hindrar fas 6):
1. **Ovanlighet för moment som saknas bland ankarna:** jacobian (M0055M 2024-05-28 u4, 2025-01-14 u5, PS3a u8), vektorpotential (PS5 u3) och Stokes (AI_C u6) har fått 1–2 poäng i ovanlighet bara för att inget ankare har momentet. Ska det vara så? Med 0 i stället sjunker några uppgifter en nivå.
2. **PS1 u10** (kedjeregeln i polära koordinater) har nivå 2, men samma moment i ankaret aug u4 (a) har nivå 3 för deluppgiften. Vilken är rätt?

## Fasrapporter

### Fas 0 (2026-12-18)
Klar. Se checklistan ovan. Inga problem.

### Fas 1 (2026-12-18)

**Resultat:** 173 uppgifter i 24 tillfällen:
- 18 Strömberg + 1 M0072M-alternativ
- 84 M0055M
- 52 seminarieuppgifter
- 18 AI-uppgifter

Alla oberoende räkningar (uppgiftsfiler, källrubriker, `_INDEX.md`, AI-källorna) stämmer överens. Inga uppgifter saknas och inga är dubblerade.

**Fynd:**
1. **Frontmattern är inte giltig YAML.** `"\nabla"` skulle tyst bli radbrytning + "abla" med en vanlig YAML-läsare. Importen måste använda den bokstavliga parsern. Det är viktigt för korrektheten i fas 3.
2. **6 kopior** seminarium ← M0055M, bekräftade oberoende. Samma resultat som förra analysen.
3. **3 AV-kopplingar** saknas i uppgiftsfilerna (AV-6, AV-13 ×2) och läggs till i databasen. AV-14 gäller ett dokument, inte en uppgift.
4. **M0055M 2026-01-13** har `verifiering: stammer` trots att det inte finns något officiellt svar. Statusen blir `endast-omraknat`.
5. **Fältet `poang` har tre format**, som alla tolkas. Delpoängen stämmer med texten i alla 73 uppgifter med deluppgifter.
6. **Siffror i planen rättade:** 73 (inte 50) uppgifter med deluppgifter, och cirka 106 figurer (52 i uppgifter, 54 i lösningar) att beskriva i fas 4b.
7. **Ett eget fel upptäckt och rättat:** sammanfattningstabellen i `INVENTERING.md` hade först handskrivna summor som inte stämde med datan. Den genereras nu av skriptet. **Lärdom:** inga siffror skrivs för hand i rapporterna, de räknas alltid fram.

**STOPP.** Jonatan godkänner `INVENTERING.md` och svarar på öppna frågor 1–3 innan fas 2.

### Fas 2 (2026-12-18)

**Gjort**
- **Scheman** (`databas/schema/`):
  - `gemensamt` (delade definitioner)
  - `uppgift`
  - `tillfalle`
  - `ovriga` (kategori, person, dokument, taxonomier, avvikelse, konverteringsfel, likhet, dokumentation)

  Varje fält är märkt `x-ursprung`: `kalla`, `harledd` eller `bedomning`.
- **Taxonomier**, genererade ur källorna av `verktyg/skapa_taxonomi.py`:
  - 24 uppgiftstyper
  - 9 kursplanmoment (ordagrant)
  - 39 knep (ordagrant, identiska med knepen i uppgiftsfilerna)
  - 28 svarsformer, med mappning av alla 68 fritextvärden
  - 32 kapitel: de 31 från `kurs.json` plus 15.7 ur Boken.md
- **Register:** `kategorier.json`, `personer.json` och `dokument.json` (43 dokument med sha256).
- **Exempelposter:** `M0068M_2026-05-29_u4`, `M0055M_2024-03-14_u2`, `M0068M_seminarie_PS4_u5`, `AI_A_u5` och tillfället `M0068M_2026-05-29`. All ordagrann text är urklippt med skript (`verktyg/kalla.py`).
- **`verktyg/validera.py`:** schema plus kontroller av ordagrann text, ihopsättning, poäng, officiella svar i lösningen, referenser, kopior, AI-motivering, sha256 och styrtecken. Exemplen: **0 fel**, 20 varningar (bara referenser till poster som skapas i fas 3, och `att_gora`).
- **Mutationstest:** 14/14 avsiktliga fel fångas.

**Beslut i schemat att granska**
1. Officiella svar lagras **ordagrant** (`officiellt_md`, med originalets fel). Det svar sidan visar som facit ligger separat (`korrekt_md`), med status och AV-nummer.
2. Deluppgifter lagras så att de **bevisligen** sätts ihop till originaltexten.
3. Figurer kopplas till sin rad i texten (`ankare`), så att sidan kan byta ut raden mot en ritad figur senare.
4. Tillfället maj 2026 har `betygsgranser: null`: maj saknar försättsblad. Gränserna från aug och okt förs inte över tyst.

**Fynd**
- För maj u4 föreslår exemplet kapitlen 15.5, 15.6 och 15.7, medan `kurs.json` har 15.5 och 15.6. Sådana skillnader listas för Jonatan i fas 4. `kurs.json` ändras inte.
- Fem analysavsnitt har artefakten `\"`. Den ersätts med `"` vid import och loggas (synlig: nej).

**Tillägg (samma dag), beslut 9 – kapitel:**
- `klassificering.kapitel` är nu en lista med `{id, roll: huvud|ocksa, delar, motivering}`.
- `kapitel_kursverktyget` innehåller `kurs.json`-värdet ordagrant, inläst med skript.
- Valideringen kräver exakt ett huvudkapitel och att alla deluppgifter täcks. Mutationstestet har 19/19 fångade fel.
- `kurs.json` har kapitel på uppgiftsnivå för alla 18 av Thomas uppgifter. Delpoängen där stämmer med inventeringen. Det enda som skiljer: kurs.json har datumet "2026-08" utan dag för augustitentan, medan källorna säger 2026-08-27.

**STOPP.** Jonatan granskar schemat (`README.md`) och exempelposterna innan fas 3 (import av alla 173).

### Fas 3 (2026-12-18)

**Resultat:** `py verktyg/importera.py` bygger hela databasen ur `kallmaterial/` på några sekunder:
- **173 uppgifter:** 19 Strömberg (inkl. M0072M), 84 M0055M, 52 seminarieuppgifter, 18 AI-uppgifter
- **24 tillfällen**
- **Relationsfiler:** avvikelser, konverteringsfel och likheter
- **15 dokumentationstexter**, kopierade oförändrade

Valideringen ger **0 fel**. De 984 varningarna är bara det som fas 4–5 ska fylla i:

| Saknas | Antal |
|---|---|
| svårighetsgrad | 172 |
| titel, svar och kapitel | 168 vardera |
| `kort` | 151 (Thomas 18 har `kort` ordagrant ur `kurs.json`) |
| figurrekonstruktion | 106 |
| uppgiftstyper, kursplanmoment och verifieringsmetod för AI | 17 vardera |

**Ändringar i upplägget under fasen**
1. **Två lager.**
   - Det genererade skrivs alltid om.
   - Handarbete ligger i `databas/manuellt/<id>.json`, där bara vissa fält är tillåtna och text aldrig kan ändras.
   - `att_gora` räknas fram automatiskt.

   Det betyder att en omimport aldrig tappar manuellt arbete.
2. **AI-fältet `foljer` heter nu `belagg`.** Det automatiska utläsandet av "Mall och belägg" kan inte skilja "följer mallen" från "tar platsen" (B3 tar maj u3:s plats) eller en hänvisning i förbigående (B2 nämner maj u3). Fältet påstår därför bara vilka uppgifter motiveringen hänvisar till, med cellen ordagrant.
3. **Telefonnumret** till jourhavande lärare är utelämnat ur databasen (står i källan), med en intern anmärkning. Sidan kan bli publik.

**Fynd och kontroller**
- **Uppgifts- och lösningstexten** för alla 154 uppgifter finns ordagrant i de kontrollerade konverteringarna av originalen, inte bara i förra projektets uppgiftsfiler.
- **Importen stoppade två gånger på oväntad data,** som den ska:
  - en kombination av lösningsförfattare och säkerhet som inte var mappad (28 M0055M-uppgifter med bara "medel"). Den förs nu över exakt som den står.
  - M0072M-uppgiftens tillfälle.
- **AI-tentorna:**
  - 3 avvikande uppgifter: A3, B3 och C6.
  - Knep finns för 15 av 18 uppgifter (B1, B2 och C6 nämner inga knepnamn i motiveringen).
  - Snabbsvar finns för alla deluppgifter.
- **Uppgiftstyper och kursplanmoment för AI-uppgifterna** finns inte i källan. De sätts i fas 4 (bedömning).
- **2026-03-12 u6:** deluppgifterna heter a, b, c med en synlig anmärkning om originalets a, b, b (AV-4). Markörerna står kvar ordagrant.

**STOPP.** Fas 4 (manuell berikning) börjar med piloten: maj 2026 (u1–u6 + M0072M) och M0055M 2026-03-12 (u1–u7). Därefter stopp för granskning.

### Fas 4, pilot (2026-12-18)

**Gjort:** 14 uppgifter (maj 2026 u1–u6 + M0072M, M0055M 2026-03-12 u1–u7). Alla har svar per deluppgift, kapitel, titel och `kort`. Det enda som återstår är svårighetsgraden (fas 5). Valideringen ger 0 fel och mutationstestet fångar 25/25 fel.

**Svar**
- 20 maskinläsbara svar är jämförda med verifieringsskriptens utskrifter med sympy, och alla stämmer.
- Svar som inte är tal (klassificering, "visa att", partiella derivator) är kontrollerade mot skriptens textutskrift.
- Varje officiellt svar står bevisligen ordagrant i lösningen. Svar som står på flera ställen lagras som flera utdrag, och varje utdrag kontrolleras.
- För svar som bara är bestämda upp till en multipel (normal- och tangentvektorer) säger facit det.

**Figurer**
- 16 figurer är beskrivna direkt mot pdf-sidorna (110 dpi, detaljer i 200–300 dpi). Det som syns hålls isär från det som är härlett, och oklarheter står som osäkra.
- **Fynd:** konverteringens beskrivning av figuren i M0055M 2026-03-12 u6 anger självskärningen "vid ungefär $(1{,}8;\ 1)$". Rätt är $(9/4,\ 3/4)$, bekräftat ur parametriseringen och genom mätning i bilden. Figurbeskrivningen i databasen är rättad, uppgiftstexten är orörd och en intern anmärkning loggad.
  - **Slutsats:** konverteringens figurbeskrivningar kan innehålla fel även efter förra projektets fas 1. Varje figur måste därför kontrolleras mot bilden, vilket redan är planen.
- Figuren till 2026-03-12 u6 är markerad **kritisk**, eftersom 6a frågar efter orienteringen och figuren saknar pilar.

**Struktur**
- **Avslutande text:** en manuell fil kan ange var text för hela uppgiften börjar efter sista deluppgiften (`avslutning_fran`). Ihopsättningskontrollen garanterar fortfarande ordagrann text. Använd i maj u3 ("Ingen av vektorerna …") och 2026-03-12 u6 (konverteringsanmärkningen).
- **Kandidater för resten:** aug u4, PS1 u7, PS3b u5 och PS5 u4.

**Kapitel:** jämförelsen med `kurs.json` finns i `KAPITEL_JAMFORELSE.md`. Maj: 3 av 6 samma och 3 med fler kapitel i databasen. Se öppen fråga 1.

**Tidsåtgång:** de 13 uppgifterna tog en lång session. Resten (159 uppgifter, cirka 90 figurer) kräver flera sessioner. Checklistan per uppgift skrivs in här innan nästa del börjar.

**STOPP.** Jonatan granskar piloten och svarar på öppna frågor 1–3.

### Fas 4, resten (2026-12-18)

**Gjort:** de återstående 159 uppgifterna, enligt pilotens principer och checklistan ovan. Jag gjorde M0055M-tentorna 2024-01-09 till 2025-08-28 och båda M0068M-tentorna själv. Resten gjordes av tre parallella agenter: M0055M 2025-10-21, 2026-01-13 och PS1; PS2–PS3b; PS4, PS5 och AI-tentorna. Varje agent skrev en fil per enhet i `verktyg/fas4/`. Jag stämde av deras resultat och förde in raderna i listan ovan. Stickprov: kopian PS2 u3 är samma som originalet 2026-01-13 u2, 2026-01-13 saknar verkligen lösning, och AV-13-fyndet stämmer.

**Siffror** (framräknade av `py verktyg/fas4/rapport.py verktyg/fas4/jamfor_alla_2026-12-18.txt`, omkörd efter besluten om fråga 4 och 6):
- Uppgifter: 173; med titel: 173; med kort: 173; manuella filer: 172.
- Kvar enligt att_gora: {'svarighet': 172}.
- Svar (deluppgifter): 283; status: {'stammer': 262, 'ej-verifierbar': 5, 'endast-omraknat': 12, 'avviker': 4}; med maskinläsbart svar: 234.
- Vanligaste svarsformer: pi-multipel 43, rationellt 41, vektor 40, heltal 36, punkter 24, uttryck-e 20, rotuttryck 15, punkter-med-typ 14.
- Figurer: 106; status: {'beskriven': 106}; kritiska: 3; med osäkerheter noterade: 39.
- Kapitel: 172 huvudkapitel (22 olika), 110 också-kapitel på 77 uppgifter.
- Vanligaste huvudkapitel: 13.7 (22), 15.2 (20), 15.5 (17), 14.1 (14), 14.2 (12), 14.3 (11), 16.4 (11), 17.4 (10).
- Anmärkningar tillagda i fas 4 (manuella filer): 7, varav 7 utan AV-nummer (nya fynd):
  - AI_B_u6: Deluppgift (a) ber om en bild av ytan, men lösningsförslaget har ingen bild.
  - M0055M_2024-01-09_u1: Svaret på (c) skriver $t \in \mathbb{R}$, men uppgiften kräver $\mathbf{v} \ne \mathbf{0}$, alltså $t \ne 0$. Snabbsvarstabellen skriver $t \ne 0$. Facit (`korr…
  - M0055M_2025-05-28_u5: I den handritade skissen till (b) (s. 9) står toppen på den största triangeln (vid $x = 0$, bas från $-a$ till $a$) som $(0, \frac{\sqrt3 a}{2})$. Med sidan $2a…
  - M0055M_2025-05-28_u6: Figurbeskrivningen i den konverterade texten säger att figuren saknar etiketter, men axlarna är märkta $x$ och $y$ (s. 4). Figurposten (`beskrivning_md`) säger …
  - M0055M_2026-03-12_u6: Fas 4 (2026-12-18): konverteringens figurbeskrivning i uppgiftstexten anger att kurvan korsar sig själv "vid ungefär $(1{,}8;\ 1)$". Rätt är $\left(\tfrac94, \t…
  - M0068M_seminarie_PS1_u5: Lösningen skriver $g(x, y) = z - x^2 + y^2$, men funktionen beror på tre variabler, $g(x, y, z)$. Uträkningen använder rätt gradient $(-2x, 2y, 1)$; svaret påve…
  - M0068M_seminarie_PS1_u6: Lösningen skriver $f(x, y) = z - x^2 + y^2$ men sedan $\nabla f(x, y, z)$; funktionen beror på tre variabler. Svaret påverkas inte.
- jamfor.py över 24 enheter: 303 löv hittade i skriptens utskrift, 28 'saknas' (multipler/omskrivningar, kontrollerade för hand), 81 kontrolleras för hand.

**Kontroller**
- `validera.py --delvis`: 0 fel. Alla varningar gäller svårighetsgrad (fas 5).
- `test_validera.py`: alla mutationer fångade.
- `kallmaterial/`: kontrollsummorna stämmer för alla filer, alltså oförändrat.
- `KAPITEL_JAMFORELSE.md` är regenererad. Thomas uppgifter: 18 bedömda, 9 med fler kapitel än `kurs.json`. Alla skillnader är "också"-kapitel med motivering; principen är godkänd (fråga 1).
- Alla svar som `jamfor.py` rapporterar som "saknas" är multipler, omskrivningar eller avrundningar, och varje sådant svar är kontrollerat för hand (se raderna ovan).

**Nya fynd** (inget ändrat i källan, interna anmärkningar enligt listan ovan):
- M0055M 2025-05-28 u5: skissens etikett $(0, \tfrac{\sqrt3 a}{2})$ bör vara $(0, \sqrt3\,a)$. Svaret påverkas inte.
- M0055M 2025-05-28 u6 och PS3b u6: konverteringens figurtexter stämmer inte med bilderna (etiketter finns; profilen "buktar inåt" vidgar sig i själva verket). Databasens figurbeskrivningar följer bilden.
- PS1 u5–u6: funktioner av tre variabler skrivs $f(x, y)$. Svaren påverkas inte.
- M0055M 2025-03-13 u6: knepet "udda-term-symmetri" stämmer inte, eftersom triangeln inte är symmetrisk. $\iint x\,dA = 0$ beror på att tyngdpunkten har $x = 0$. Klassificeringen kommer från importen och är inte ändrad.
- PS3a u8: tipset säger att alla sidor i $T'$ är axelparallella, vilket inte gäller hypotenusan.
- AI_B u6 a ber om en bild som lösningen inte har. Inga matematiska fel hittades i AI-lösningarna.
- AV-13 var kopplad till fel uppgift. Rättat med Jonatans OK, se Beslut.
- Visningsfel till fas 7: åtta deluppgifter har ett ensamt "**" (AI_A u3, AI_C u3, M0068M 2026-08-27 u3 och 2026-10-20 u3, del a och b i varje).

**Egen rättelse:** 2025-01-14 u6 a hade kapitel 16.1 för rotationen. Jag rättade det till 17.1, och ingen annan uppgift använder 16.1.

**STOPP.** Jonatan har svarat på frågorna 1–6, och svaren är inarbetade. Fas 5 (svårighetsgrad) börjar efter Jonatans OK.

### Fas 5, steg 1–2: ankarna (2026-12-18)

**Gjort:** Thomas 18 tentauppgifter är bedömda ur uppgiftstexten och den officiella lösningen, och rangordnade inbördes. Värdena står i `svarighet` i varje post. Varje post har kriterier, nivå, percentil, nivå per deluppgift (när uppgiften har delar), motivering, säkerhet och jämförelser med grannarna i rangordningen och med ankare av samma uppgiftstyp. Allt är bedömning, inte fakta. Valideringen ger 0 fel.

**Rangordningen** (lättast först; genererad av `py verktyg/fas5/ankare.py --tabell`):

| Rang | Uppgift | Kort | Steg | Räkn. | Insikt | Fällor | Ovanl. | Summa | Nivå | Per del | Säkerhet |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | okt u5 | Två fält: konservativa? potential, kurvintegral längs linjestycke | 1 | 1 | 1 | 0 | 0 | 3 | 2 | a 2, b 2, c 2 | hog |
| 2 | aug u1 | Volym mellan två ytor | 1 | 0 | 1 | 1 | 0 | 3 | 2 | – | hog |
| 3 | maj u2 | Riktningsderivata (min) + bestäm och klassificera kritiska punkter | 1 | 1 | 0 | 1 | 0 | 3 | 2 | a 2, b 3 | hog |
| 4 | okt u3 | Dubbelintegral + trippelintegral | 1 | 1 | 1 | 1 | 0 | 4 | 3 | a 2, b 3 | medel |
| 5 | aug u2 | Största/minsta värde på område (halv cirkelskiva) | 1 | 1 | 1 | 1 | 0 | 4 | 3 | – | hog |
| 6 | maj u1 | Största/minsta värde på område (halv ellipsskiva) | 1 | 1 | 1 | 1 | 0 | 4 | 3 | – | hog |
| 7 | okt u1 | Största/minsta värde på område (triangel) | 2 | 1 | 0 | 1 | 0 | 4 | 3 | – | hog |
| 8 | okt u4 | Flöde genom halvsfär (Gauss sats) | 2 | 1 | 1 | 1 | 0 | 5 | 3 | – | medel |
| 9 | maj u5 | Kurvintegral längs randen till cirkelsektor (Greens sats) | 1 | 2 | 1 | 1 | 0 | 5 | 3 | – | medel |
| 10 | maj u4 | Volym och massa av sfärisk kalott (trippelintegral) | 1 | 2 | 1 | 1 | 0 | 5 | 3 | a 3, b 3 | medel |
| 11 | okt u2 | Riktningsderivata (max) + bestäm och klassificera kritiska punkter | 1 | 2 | 1 | 1 | 0 | 5 | 3 | a 2, b 4 | medel |
| 12 | aug u4 | Kedjeregeln i polära koordinater, partiella derivator, riktningsderivata | 2 | 1 | 1 | 1 | 1 | 6 | 4 | a 3, b 3, c 2 | medel |
| 13 | maj u6 | Flöde genom kon (Gauss sats) | 2 | 1 | 1 | 2 | 0 | 6 | 4 | – | medel |
| 14 | aug u5 | Konservativt fält? + kurvintegral längs halvcirkel | 2 | 1 | 2 | 1 | 0 | 6 | 4 | a 2, b 4 | medel |
| 15 | okt u6 | Välj sluten kurva som maximerar kurvintegral (Greens sats) | 1 | 1 | 2 | 1 | 2 | 7 | 4 | – | medel |
| 16 | aug u3 | Dubbelintegral + trippelintegral | 2 | 1 | 2 | 1 | 1 | 7 | 4 | a 4, b 3 | medel |
| 17 | maj u3 | Kurva på yta: normalvektor, tangentvektor, ortogonal tangentvektor | 2 | 1 | 1 | 2 | 1 | 7 | 4 | a 1, b 4, c 3 | medel |
| 18 | aug u6 | Parametriserad yta: typ av yta, orienterat ytelement, flöde | 1 | 2 | 1 | 1 | 2 | 7 | 4 | a 3, b 3, c 3 | medel |

**Iakttagelser**
- Alla 18 är på 5 poäng, så poängen skiljer dem inte åt. Rangordningen bygger helt på kriterierna och helhetsbedömningen.
- Det lättaste är rutinuppgifter med en tydlig mall: potential och kurvintegral (okt u5), volym mellan två ytor (aug u1) och riktningsderivata plus kritiska punkter (maj u2). Det svåraste kräver en egen idé eller är ovanligt: helikoiden (aug u6), kurva på yta med fällan $t = -1$ (maj u3), byte av integrationsordning (aug u3) och maximering med Green (okt u6).
- De tre uppgifterna om största och minsta värde (maj u1, aug u2, okt u1) har samma mall och hamnar bredvid varandra på nivå 3, vilket stämmer med konsistenskravet.
- Säkerheten är "hög" där mallen är tydlig och "medel" där ordningen mellan uppgifter med samma summa är en ren helhetsbedömning.

**STOPP.** Jonatan granskar ankarrangordningen (öppna frågor fas 5, 1–3). Övriga uppgifter bedöms först därefter.

### Fas 5, resten och konsistenskontroll (2026-12-18)

**Gjort:** alla 173 uppgifter har `svarighet`. De 18 ankarna godkände du. 154 uppgifter är jämförda med namngivna ankare, helst av samma uppgiftstyp. M0072M-essän är markerad som ej bedömbar. Tre agenter gjorde steg 3 med de gemensamma reglerna i `verktyg/fas5/gemensamt5.py`, en fil per enhet i `verktyg/fas5/`. Nivå och percentil räknas fram ur kriterierna på samma sätt överallt. Relationen till varje ankare (lättare, ungefär som, svårare) räknas fram ur kriteriesummorna, så den kan inte säga emot nivån. Vilka ankare som jämförs, och motiveringen, är bedömda uppgift för uppgift.

**Fördelning** (genererad av `py verktyg/fas5/konsistens.py`):

| Kategori | Bedömda | Nivå 1 | 2 | 3 | 4 | 5 | Ej bedömbar | Medelnivå | Medelsumma |
|---|---|---|---|---|---|---|---|---|---|
| stromberg | 18 | 0 | 3 | 8 | 7 | 0 | 1 | 3.22 | 5.06 |
| m0055m | 84 | 6 | 33 | 37 | 8 | 0 | 0 | 2.56 | 3.62 |
| problemseminarium | 52 | 14 | 28 | 10 | 0 | 0 | 0 | 1.92 | 2.42 |
| ai-genererad | 18 | 0 | 3 | 11 | 4 | 0 | 0 | 3.06 | 4.72 |

(Kategorin stromberg innehåller de 18 ankarna och M0072M-essäfrågan.)

- Ordningen är rimlig. Thomas tentor och AI-tentorna, som är skrivna för att likna dem, ligger runt 3. M0055M-tentorna ligger något lägre, och seminarierna lägst, eftersom de ofta är delar av tentauppgifter eller ger ett tips.
- Stickprov per tenta: M0055M-tentornas snitt ligger mellan 2,29 (2025-10-21) och 2,86. Ingen tenta sticker ut.
- Nivån följer poängen: M0055M-uppgifter på 3 p har i snitt nivå 1,9, på 4 p 2,2 och på 5 p 3,0, nära ankarnas 3,2 (alla 5 p). Poängen användes som en signal bland flera, inte som facit.

**Likheter** (kopior, samma mall och samma objekt ur `analys/inbordes-likheter.md`): Flaggade likheter: 6 av 37.
- **Rättat:** L3-15, $\min$/$\max$ av koordinaterna. 2025-08-28 u5 hade ovanlighet 2 men samma mall i 2024-08-29 u4 hade 1. Jag satte ovanlighet 1 på båda, och då gick 2025-08-28 u5 från nivå 4 till 3. Skälet står i motiveringen.
- **Motiverade flaggor:**
  - **L1-4:** kopian PS3b u5 har nivå 3 och originalet M0055M 2025-01-14 u5 nivå 4. Seminarieversionen ger gränserna som tips.
  - **L2-2:** samma kurva, men olika uppgifter: Lagrange respektive normal och tangent.
  - **L3-4:** aug u5 och okt u5 delar bara del (a). Del (b) är sluten kurva med Green respektive potential. Båda är godkända ankare.
  - **L3-8:** mallen "bestäm och klassificera kritiska punkter" spänner över nivå 1–3. 2024-05-28 u3 har separata ekvationer och en diagonal hessian, medan 2024-03-14 u2 har ett rationellt ekvationssystem.
  - **L3-14:** i 2024-05-28 u4 måste man själv hitta den linjära avbildningen. I PS3a u8 är variabelbytet givet.
  - **L3-20:** de delar bara knepet $\mathbf n \times \mathbf v$. Ankaret maj u3 har dessutom parameterfällan och fler steg.
- **Kopiorna i övrigt:** PS2 u2, u3 och u4, PS3a u2 och PS4 u5 har samma nivå som sina original.

| L1-4 | kopia | M0055M_2025-01-14_u5 (4/6), M0068M_seminarie_PS3b_u5 (3/5) | **kopior med olika nivå** |
| L2-2 | samma-objekt | M0055M_2024-08-29_u3 (3/4), M0055M_2025-01-14_u1 (1/1) | **skiljer mer än 1 nivå** |
| L3-4 | samma-mall | M0068M_2026-08-27_u5 (4/6), M0068M_2026-10-20_u5 (2/3) | **skiljer mer än 1 nivå** |
| L3-8 | samma-mall | M0055M_2024-01-09_u3 (2/3), M0055M_2024-03-14_u2 (3/4), M0055M_2024-05-28_u3 (1/1), M0055M_2024-08-29_u2 (2/3), M0055M_2025-01-14_u3 (2/2), M0055M_2025-05-28_u2 (2/2), M0055M_2025-10-21_u2 (2/3), M0055M_2026-01-13_u2 (2/2) | **skiljer mer än 1 nivå** |
| L3-14 | samma-mall | M0055M_2024-05-28_u4 (4/7), M0068M_seminarie_PS3a_u8 (2/3) | **skiljer mer än 1 nivå** |
| L3-20 | samma-mall | M0068M_2026-05-29_u3 (4/7), M0055M_2024-01-09_u1 (2/2), M0055M_2024-08-29_u1 (2/2), M0055M_2025-05-28_u1 (2/2) | **skiljer mer än 1 nivå** |

**Kontroller:** full validering (inte delvis-läge) ger 0 fel och 0 varningar, och `att_gora` är tom för alla 173 uppgifter. `test_validera.py` fångar alla mutationer. En mutation ("att_gora stämmer inte") var tom när databasen blev komplett, så den påstår nu att något återstår. Kontrollsummorna i `kallmaterial/` stämmer, och inga styrtecken finns i de manuella filerna.

**STOPP.** Jonatan granskar fas 5. De öppna frågorna 1–2 hindrar inte fas 6 (korrekthetskontroll).

### Fas 6 (2026-12-19)
Alla tio steg är gjorda. Resultatet står i `KONTROLLRAPPORT.md`. Den genereras av `py verktyg/fas6/rapport.py`, som kör alla kontroller på nytt, så siffrorna där är inte skrivna för hand.

- **Automatiska kontroller:** 0 fel i validering (schema, referenser, ordagrant, deluppgifter, poäng, styrtecken), mutationstest, struktur, avvikelser, svarsjämförelse mot skripten och åtgärdskontrollen. Källkopian är orörd.
- **Verifieringsskripten:** 157/157 körda utan fel. 303 svarsdelar jämförda automatiskt, 28 förklarade, och 81 som inte går att jämföra automatiskt är lästa i steg 6.
- **Visuell kontroll:** 81 uppgifter, alla Thomas- och AI-uppgifter och 20,7 % slumpurval av resten. **Andra granskningen:** alla 173.
- **Hittat och rättat i fas 6:** 9 uppgifter (rapporten har tabellen). Inget av det var ett fel i ett slutsvar. Det var avklippta eller ofullständiga svarsutdrag (4), kapitel och motivering (2), figurmått och en ordrättelse (2) och en KaTeX-formel (1). Dessutom har 7 uppgifter fått interna anmärkningar om originalet eller konverteringen.
- **Kvar:** frågorna F1–F5, fas 5-frågorna 1–2 och 9 KaTeX-fynd som rättas i visningen i fas 7.

F1–F5 avgjordes samma dag (se Beslut), och rapporten är genererad på nytt.

### Fas 7 (2026-12-19)
`dist/uppgiftsbank.js` (1,7 MB) och `dist/uppgiftsbank.json` innehåller 173 uppgifter och 24 tillfällen. Där finns taxonomi, kapitelindex, avvikelser, likheter och dokumentation. Bygget avbryts om någon kontroll fallerar, och då rörs inte `dist/`. All text går att visa med KaTeX, eftersom de 9 kända visningsfelen är rättade i separata fält. Planen är genomförd.

