# PROGRESS – tentasidan M0068M

**Aktuell fas:** S8 Kontrast, storlekar och luft (2026-12-20), inbyggd. Kvar: Schema är platshållare tills Jonatans pluggschema finns.

**Sidospår:** prototyp med sidomeny (Hem, Kapitel, Tentan, Alla uppgifter, Schema; Inställningar nederst) i `../prototyp-sidomeny/`, påbörjad 2026-12-19. Lånar sida/:s kod och status; sida/ är orörd. build.py lägger nu också `kurs` (tentadatum) och `forelasningar` i dist/kursdata.js. Variant 2 med en rad överst (S7-plan.md, beslut 1) i `../prototyp-toppnav/`, samma kod. Avgjort (beslut 1): raden överst byggdes in i sida/ i S7.2. Prototyperna används inte längre.

## Underlag
- [x] FUNKTIONER.md: den gamla sidans funktioner, Jonatans beslut A–F (2026-12-19)
- [x] DESIGNLAG.md kopierad oförändrad från kursverktyget
- [x] layout.md (utkast)
- [x] backend.md (utkast)
- [x] PLAN.md
- [x] Jonatans OK på underlaget (alla frågor besvarade 2026-12-19)
- [x] Rader 45–50, 52 i FUNKTIONER.md: J
- [x] En enda statusskala: ej gjord 0 / med hjälp 1 / själv 3, ingen "sitter"
- [x] Så vill Thomas ha det: skrivs ur hans lösningsförslag (S1)
- [x] Rad 51 slumpad tenta: J
- [x] Formelsamling: ingen knapp, tentan tillåter inga hjälpmedel
- [x] Treemap grupperad per modul, färg röd → grön efter poäng
- [x] Poäng i tentalägets genomgång: ja
- [ ] Kursverktygets Tentan-modul länkar hit? (layout.md §8.2)

## S0 Grund
- [x] build.py skriver dist/kursdata.js ur kursverktygets kurs.json (31 kapitel; 15.7 finns bara i banken)
- [x] index.html, style.css (kursverktygets värden), KaTeX 0.16.11 och text.js kopierade oförändrade från den gamla sidan (cmp/diff lika)
- [x] router.js, nav Uppgifter · Schema, valet Källa · Kapitel · Tentan sparas, sidfot, Schema-platshållare
- [x] bank.js + test/test_bank.js: 15 kontroller OK (vikter 286, treemap täcker ytan utan överlapp, 173 placeringar, andel, visningsregeln, I boken)
- [x] test/konsol.ps1: headless Edge på fyra adresser, 0 konsolrader från sidan (mekanismen kontrollerad med ett avsiktligt fel)
- [x] Skärmbild 1100 px och 320 px
- Iakttagelser till S3/S4: 15.7 saknar modul och hamnar i gruppen "Utanför kursens moduler"; plats 3 får 63 av 173 uppgifter (dubbelintegral och cylindriska koordinater står oftast där hos Thomas); 4 uppgifter får ingen plats (M0055M 2025-03-13 u2, 2025-10-21 u3, PS2 u1, u2)

## S1 Uppgiftsvyn
- [x] Utkast `databas/manuellt/dokumentation/sa-vill-thomas.md`: bara maj och aug (okt-lösningen är troligen Fabricius), 8 avsnitt, varje punkt med uppgiftshänvisning; 17 typ-id finns i taxonomin, alla maj/aug-typer har ett avsnitt, KaTeX 0 fel, validera 0 fel
- [x] Jonatans granskning av sa-vill-thomas.md (OK 2026-12-19)
- [x] importera.py tar med texter ur databas/manuellt/dokumentation/ (DOKUMENTATION_MANUELL); validera kontrollerar sha256 mot källan (provat: ändrad källa ger FEL); test_validera alla fångade
- [x] text.js (sidans kopia): sidkommentarer, tabeller, `kod`, fotnoter; matten tas ut som förut; 338 texter, 0 KaTeX-fel
- [x] status.js: en skala (med hjälp / själv), bokmärken, sparläge i sidfoten, export/import/rensa/ångra förberedda för S6
- [x] Uppgiftsvyn: huvud (titel, källa, poäng, kapitel, svårighet), AI-rad, kopia-rad, figurer som bara finns i PDF:en hopfällda, Kopiera · PDF, lösning med facit per del, fel i originalet (AV), knep (utan stilmarkörer), Så vill Thomas ha det (158 av 173 uppgifter), liknande uppgifter, Hur gick det?, Nästa
- [x] Tangentbord ← → L 1 2 S K; Tillbaka och Nästa efter varifrån man kom (tillfälle, kapitel, plats, sparade); kommer man från en lista uppgiften inte hör till gäller dess tillfälle
- [x] test/klick.js (styr Edge via DevTools): fem utvalda uppgifter + tabell + 320 px i bild; tangenter, status, bokmärke, sidfot, kontexter; 0 konsolfel. test/steg_uppgift.json sparad
- [x] Rättat under kontrollen: visningsrättelsen i hela uppgiftstexten gav lösa ** (togs bort, test 7 bevakar det); AI-märkningen stod två gånger; stilmarkörer visades som knep; "Sista uppgiften" när uppgiften inte hörde till listan
## S2 Källa
- [x] filter.js: svårighet (bara nivåerna 1–4 som finns) och uppgiftstyp (23 typer som finns), sparat, hopfällt, aktivt filter synligt i rubriken och som "Visar n av m"; gäller Nästa/Föregående
- [x] Översikten: källflikar Alla · Thomas · M0055M · Seminarier · AI-tentor · Sparade (n); tillfällen per kategori med lösningens slag och x/y gjorda; seminarier med innehållet; med filter: uppgifterna under sitt tillfälle
- [x] Ett tillfälle: antal (6 + 1 alternativ för maj), poäng, skrivtid, betygsgränser, beskrivning, PDF-länkar, x av y gjorda (själv/med hjälp), uppgiftsrader
- [x] Sparade: senast sparad först, med källa; tom lista förklarar bokmärket
- [x] Gemensam uppgiftsrad (Delar.uppgiftsrad) för S3/S4; rutnät på mobil
- [x] test/steg_kalla.json: 24 tillfällen, gjorda stämmer på alla rader, filtret (svårighet 4 + Gauss) ger exakt de 5 uppgifter datan ger, Nästa med filter, tillfälle, sparade, 320 px; 0 konsolfel
- Skriv som tenta läggs till i S5 (ingen knapp innan funktionen finns, DESIGNLAG L6)
## S3 Kapitel
- [x] build.py steg 6: dist/kursdata.js ur kursverktygets kurs.json (moduler, kapitel, sida i Adams, rekommenderade uppgifter); 31 kapitel, 15.7 finns bara i banken
- [x] Treemap grupperad per modul: storlek = vikt på tentan (Thomas 3, övriga 1; huvudkapitel 1, också 0,5), färg röd → grön i fem steg efter poäng (med hjälp 1, själv 3, grön först när allt är gjort själv); 26 rutor, ytfel under 1 % per modul, ingen överlappning
- [x] Text i rutorna efter storlek: nummer, titel (kortas med …) och procent; små rutor bara nummer eller ingenting; skärmläsartext med procent, själv/hjälp och vikt
- [x] Förklaring med färgskala; kapitel utan uppgifter listas (13.1, 13.2, 15.1, 15.3, 16.1, 16.3)
- [x] Flik Svagast först: lägst andel först, sedan störst vikt; valt kapitel fälls ut i listan
- [x] Utfällt kapitel: vikt, antal, andel; I boken (Adams sida, rekommenderade, påbyggnad, anmärkning); Öva det här kapitlet → (första uppgiften som inte är gjord själv); filter; Huvudkapitel här / Används också i
- [x] test/steg_kapitel.json: rutor, färger, modulnamn, utfällt 15.5 stämmer mot datan, I boken, kontext kapitel → uppgift, 320 px (karta 620 px hög); regression test_bank, steg_uppgift, steg_kalla, konsol: allt OK, 0 konsolfel
## S4 Tentan
- [x] Sex platser + Utanför: nummer, namn, stapel (själv / med hjälp / ej gjord), x/y gjorda, andel i procent med samma poäng och färgsteg som Kapitel; förklaring av placeringen och stapelns färger
- [x] Platsens namn ändrat: typer som stått på platsen i minst två av Thomas tentor (Thomas 3, AI 1), annars "Varierar" (plats 4); layout.md §4 uppdaterad, test i test_bank
- [x] layout.md §4 rättad: reservplaceringen räknar bara AI-tentorna (utkastet sa M0055M och AI-tentorna; koden har räknat AI hela tiden)
- [x] Utfälld plats på sin rad: Hos Thomas (hans tre uppgifter där), Öva uppgift N → (första som inte är gjord själv), filter, listor Thomas · AI · M0055M · Seminarier; Utanför med förklaring
- [x] Kontext plats:N och plats:utanfor ("Uppgift 4 på tentan"): Tillbaka, Nästa
- [x] Rättat i alla listor (fanns sedan S2): 30 titlar med matte visades som rå LaTeX ($xye^{-x-y}$), nu KaTeX (0 fel); AI-tentornas långa namn kortas till "Övningstenta A" i listornas metarad
- [x] test/steg_tentan.json: 173 uppgifter på exakt en plats, antal/andel/stapel stämmer mot datan på alla rader, plats 4 visar alla 13 i rätt ordning, kontext och Nästa, Utanför, filter (svårighet 3 på plats 6: 9 = datan), 320 px utan horisontell scroll; regression allt OK, 0 konsolfel
- [x] Platsen i två delar (beslut 2026-12-19): kärnan (Thomas, AI, typ på platsen i ≥2 av Thomas tentor) räknas i stapel/procent/färg; "Kan också komma här" hopfällt och räknas inte (sparar om det är utfällt); kopior visas inte, originalet får "också PS2 uppg. 4". Kärna/också: 13/3, 25/0, 40/21, 6/7, 25/0, 20/2
- [x] Rättat: alternativa uppgifter och typen "annat" räknas inte i placeringen (M0072M-uppgiften drog PS5 u1, u3 till plats 6; nu Utanför, 6 uppgifter varav 1 kopia)
- [x] Test: test_bank räknar delarna oberoende (alla uppgifter, 5 kopior bort, ingen plats bara via "annat"); steg_tentan: procenten oförändrad när alla 21 på plats 3 i Kan också komma är gjorda själv, kopieraden syns
- Slumpa en tenta läggs till i S5 tillsammans med tentaläget (ingen knapp innan funktionen finns, DESIGNLAG L6)
## S5 Tentaläge
- [x] Ingångar: Skriv som tenta (huvudhandling) på Thomas tentor, M0055M och AI-tentorna, inte på seminarierna; Slumpa en tenta → i Tentan (textlänk, eftersom en utfälld plats redan har en huvudhandling)
- [x] Startsidan räknar fram omfång, poäng, skrivtid, hjälpmedel och betygsgränser ur datan; maj och M0055M: "skrivtiden står inte i underlaget, 5 h antas"; maj: M0072M-alternativet ingår inte; saknas gränser på en Thomas-tenta eller den slumpade: jämförelserad med Thomas gränser (aug, okt)
- [x] Slumpa en tenta (Bank.slumpaTenta): en uppgift per plats ur kärnan, ej gjorda före gjorda med hjälp före gjorda själv; varje uppgift räknas som 5 p; varifrån den kommer syns först i genomgången
- [x] Under tentan: ingen nav eller sidfot, bara numret och poängen, inga lösningar eller statusval; timer från starttiden (överlever omladdning, testat med start 2 h bakåt), Dölj tiden, Lämna in / Avbryt med fråga på plats (Esc stänger), helskärm; alla andra adresser leder tillbaka till tentan
- [x] Genomgång: källa, kapitel, svårighet, svar och lösning direkt, knep, Så vill Thomas, Dina poäng (komma eller punkt, 0 till max, fel markeras), Hur gick det?; resultatraden räknar summan och visar betyget först när alla uppgifter har poäng; Avsluta genomgången tar bort tentan, statusen står kvar
- [x] Test: test_bank (slumpning 200 dragningar, prioritet ej gjord/med hjälp, betyg 13,5 U · 14 3 · 20 4 · 25 5); test/steg_tentalage.json hela flödet (aug: 4,5+5+4,5+0+0+0 = 14 ger betyg 3), slumpad tenta, 320 px; regression allt OK, 0 konsolfel
- [x] Ny status Inte klarad (beslut 2026-12-19): 0 poäng som ej gjord, men syns för sig (⊗, egen del i stapeln, "· 2 inte klarade" i Källa och Kapitel); knappar Inte klarad · Gjord med hjälp · Gjord själv, tangent 1 2 3; Öva det här kapitlet, Öva uppgift N och Slumpa en tenta i ordning A (inte klarade, ej gjorda, med hjälp, själv). Jonatans förslag 1/2/5 avstod han från efter jämförelsen (fem missade = en klarad själv)
- [x] Test: test_bank (andel 0, rakna, forstAttOva i alla fyra lägen, slumpning A, knappordning); steg_uppgift tangent 1 2 2 3 ger inteklarad, hjalp, ej, sjalv; regression allt OK, 0 konsolfel
- Breda formler i lösningarna scrollas i sidled på mobil (som i uppgiftsvyn), de klipps inte
## S6 Data och resten
- [x] Sidfoten: Hjälp · Strategi · Inställningar, sparläget, varning när kopian på disken väntar eller inte kunde skrivas
- [x] Inställningar (#/installningar): tema Auto/Ljust/Mörkt, studietips På/Av, Din data (antal med status per slag, sparade), kopia på disken (sparfil.js kopierad från M0067M-sidan, bara namnen ändrade), Ladda ner / Läs in (granskas, fråga på plats "Ersätt med kopian"), Rensa all data (fråga på plats, Ångra i 15 s), Esc stänger frågan
- [x] Strategi (#/strategi): 15 block ur sida/innehall/mind-for-numbers-tentastrategi.md (kopia av M0067M-sidans text; två exempel om linjär algebra, block 5 och 14, omskrivna för flervariabelanalys, märkt i filen); build.py steg 7 skriver dist/strategi.js och stoppar om blocken inte är 1–15
- [x] Jonatans granskning av de två omskrivna exemplen i strategitexten ("ser bra ut", 2026-12-19)
- [x] Studietips (av/på): block 3 när en lösning öppnas, block 12 på tentalägets startsida, block 14 i Lämna in-frågan
- [x] Hjälpruta första gången (siffrorna ur datan), sedan via Hjälp; tangenterna i uppgiften och tentaläget gör inget medan den är öppen; testerna stänger av den med window.INGEN_HJALP (klick.js), utom steg_data som testar den
- [x] test/steg_data.json: hjälpen (första gången, sedd, sidfoten), strategi (15 block, 0 KaTeX-fel), studietips på/av, tema, rensa → ångra (alla tre statusslag och bokmärket tillbaka), export → rensa → import ger samma status, tre felaktiga filer avvisas, 320 px; regression allt OK, 0 konsolfel
- [x] Kopia på disken provad av Jonatan i Edge: fungerar (2026-12-19)
## S7a Snabb genomgång och rättelser (2026-12-19)
- [x] Genomgång: FUNKTIONER rad 1–52 mot sidan; svep över 173 uppgifter med lösningen öppen, 24 tillfällen, 26 kapitel, 7 platser, Strategi: 0 KaTeX-fel, 0 rå $, 785 interna länkar utan fel, 36 länkade källfiler finns alla; ljust tema
- [x] Rad 46: ordning efter svårighet (Som i källan · Lättast först · Svårast först) i filterpanelen, "Filter och ordning"; gäller alla listor och Nästa/Föregående grupp för grupp som vyn visar dem; Rensa filter behåller ordningen
- [x] Rad 44: ändring i en annan flik ritar inte om en öppen uppgift (lösningen står kvar), bara knapparna och bokmärket; listor ritas om på samma scrolläge
- [x] AI-tentornas original är .md: länkarna heter "Original (text)", "Uppgifter (text)" osv. i stället för PDF
- [x] Öppen fråga layout §8.2 besvarad: kursverktyget ska inte länka hit (Jonatan 2026-12-19)
- [x] test/steg_s7a.json; regression allt OK, 0 konsolfel

## S7 Genomgång (planen i AI/S7-plan.md, faserna S7.1–S7.7 nedan)

## Beslut
- 2026-12-19: två flikar (Uppgifter, Schema); Uppgifter visas per Källa, Kapitel eller Tentan; Kapitel som treemap med vikt Thomas 3 / övriga 1, huvud 1 / också 0,5; placering på tentan efter uppgiftstyp; treemapen grupperad per modul, färg röd → grön efter poäng (ej gjord 0, med hjälp 1, själv 3), helt grön först när allt är gjort utan hjälp; poäng mot betygsgränser i tentalägets genomgång; ingen formelbladsknapp; en enda statusskala (ej gjord / med hjälp / själv), ingen sitter; filter på svårighet och uppgiftstyp; liknande uppgifter; I boken med rekommenderade uppgifter ur kursverktyget; Så vill Thomas ha det ur hans lösningsförslag; slumpad tenta i tentaläget; Schema är platshållare; uppgiftsvy, tentaläge och data som på den gamla sidan.

## S7.1 Tillgänglighet och kontrast (2026-12-19)
- [x] Fokus flyttas till innehållet (#app) vid vybyte, inte vid första visningen och inte vid utfällning på plats.
- [x] Utfällt kapitel får fokus när man väljer en ruta (förut hamnade tangentbordet överst på sidan, fanns sedan S3).
- [x] Treemapens rutor är vanliga länkar (role="listitem" bort, kartan är role="group").
- [x] Poängfältet i genomgången har namn ("Dina poäng").
- [x] --tertiar #767676 → #6e6e6e (ljust) och #8f8f8f → #939393 (mörkt): minst 4,5:1 på alla ytor (räknat: ljust 4,51–5,10, mörkt 4,55–5,89).
- [x] Dubbel fokusring i treemapen, också på vald ruta: inre ring i bakgrundsfärg (ljust ≥5,06:1 mot alla steg).
- [x] "Hoppa till innehållet" först i sidan, syns bara med fokus, flyttar fokus utan att byta adress.
- [ ] Punkt 7 (Tillbaka med namn i Inställningar och Strategi) flyttad till S7.2: länken går bakåt i historiken, så ett fast namn vore fel.
- Test: steg_s71.json; regression test_bank, steg_uppgift/kalla/kapitel/tentan/tentalage/data/s7a, konsol.ps1 (8 adresser) och båda prototyperna: alla OK, 0 konsolfel. ?v=20261219v.

## S7.2 Navigationen och Hem (2026-12-19)
- [x] Raden överst: Hem · Kapitel · Tentan · Uppgifter · Schema (beslut 1, 10). 15 px i --tyst, vald i --text. En rad på 390 px; på 320 px bryts Schema till en andra rad (planens A.4: hellre två rader än meny).
- [x] Hem är startvy (#/ och #/hem): tidslinje, förenklad treemap per modul, kommande föreläsningar. Från prototypen, oförändrad (beslut 3: ingen huvudhandling, tidslinjen kvar). Nya filer js/kurs.js, js/vyer/hem.js.
- [x] Valet Källa · Kapitel · Tentan borta; #/uppgifter → Uppgifter (källa); gamla adresser fungerar. Sparade "visning" används inte längre.
- [x] Ordet som lyser följer var man kom ifrån, också i en uppgift (fran=kapitel/plats/källa).
- [x] Schema förblir platshållare (beslut 11 = nej, beslut E står kvar).
- [x] S7.1 punkt 7: Tillbaka i Inställningar och Strategi visar vyn man kom ifrån ("← Kapitel"), "← Hem" om sidan öppnades direkt.
- [x] Hjälprutan: ny rad om Hem, "Uppgifter … per källa", Skriv som tenta "under Uppgifter".
- [x] layout.md §1 och FUNKTIONER rad 1 uppdaterade. Prototyperna fick tillbakaNamn i sin router (sida/:s Inställningar kräver den).
- Test: steg_s72.json (navval, markering, gamla adresser, Tillbaka-namn, Hem på fem datum från före kursstart till efter tentan, 390/320 px); regression test_bank, alla steg_*.json, konsol.ps1 (11 adresser), båda prototyperna: OK, 0 konsolfel. ?v=20261219w.
- Att fundera på: Hem-rutan heter Schema men visar föreläsningar, och Schema-sidan är tänkt som pluggschema.

## S7.3 Hem (2026-12-19)
- [x] Inga föreläsningar på Hem: schemarutan och prickarna i tidslinjen borta (Jonatan: irrelevanta; Schema blir hans pluggschema byggt på uppgifterna). Modulernas datum räknas fortfarande ur kurs.json men föreläsningarna visas inte. Hjälptexten ändrad.
- [x] Inga ramar (beslut A): tidslinjen och kartan skiljs med luft. "Öppna →" borta, rubriken är "Kapitel →".
- [x] Minikartan visar bara kursens fem moduler; "Utanför kursens moduler" (15.7) var en namnlös remsa och finns kvar i Kapitel.
- Test: steg_s73.json (ingen föreläsning eller sal i texten, 0 prickar, inga ramar, 5 namngivna rutor, länk till Kapitel, 390 px), steg_s72.json anpassad (schemarutan bort), data/s71/kapitel, konsol 4 adresser: OK. ?v=20261219x.

## S7.4 Lugnare plugg (2026-12-19)
- [x] Ingen glidning uppgift → uppgift (Nästa, ← →, också i tentaläget); lista ↔ uppgift glider som förut (beslut 6). Uppmätt: räknade anrop till startViewTransition.
- [x] Timern i hela minuter, avrundat uppåt: "Kvar 5 h", "Kvar 3 h", "Kvar 30 min", "Kvar 1 min" (beslut 7). Under en timme utan "0 h".
- [x] Läsytan (beslut 5): uppgift, lösning och strategi i 17 px, textspalt 34rem; formler och tabeller till 44rem. Uppmätt med ett provstycke svensk text: 70 tecken/rad (var 107). Strategins inledning samma spalt.
- [x] Skuggkant på breda formler som går att scrolla i sidled (12 uppgifter har en sådan formel på 390 px), också i mörkt tema.
- **Avsteg från DESIGNLAG §4, beslutat (beslut 5):** brödtext 17 px i läsytan (DESIGNLAG säger 15 px).
- Test: steg_s74.json + svep över 173 uppgifter med lösning öppen: 0 KaTeX-fel, 0 sidledsscroll på 320 px, 0 formler bredare än 44rem på 1100 px. Regression test_bank, alla steg_*.json (11 filer), konsol 8 adresser: OK. ?v=20261219z.

## S7.5 Färg och bakgrund (2026-12-20)
- [x] Statusskalan blågrön (HSL 190°), ljus och blek → mörk och mättad (beslut 2 = B). Ljust: #e4eff1 #b4d8df #6bb8c7 #207788 #0c515f; mörkt: #303e41 #395e65 #419daf #69c2d3 #9adcea. Textfärg per steg (--status-text-1..5).
- [x] Uppmätt i sidan (steg_s75.json, beräknade färger på riktiga rutor): text i rutorna 5,18–14,85:1 (ljust), 5,40–11,18:1 (mörkt); fokusringen (dubbel) ≥3:1 mot alla steg; steg 1 → 5 skiljer 7,60:1 (ljust) och 7,30:1 (mörkt) i ljushet, var 1,70 och 1,31. Andelsetiketterna i Tentan: 0 under 4,5:1. Bild i gråskala: stegen går att skilja.
- [x] Tentans stapel: själv = steg 5, med hjälp = steg 3, inte klarad = --tyst (grå). Rött används nu bara för fel.
- [x] Bakgrund (beslut 4): ljust #fafaf9 (ytor flyttade lika mycket), mörkt #1c1c1e. --tyst ljust #5e5e5e, --tertiar ljust #696969 och mörkt #9c9c9c så att all text håller 4,5:1 på alla ytor (räknat).
- [x] layout.md §3.1 beskriver den nya skalan. Kandidaterna räknades med ett skript (scratchpad s75/palett.js); kontrollen i sidan ligger i steg_s75.json.
- Test: steg_s75.json, regression test_bank och alla steg_*.json (12 filer), konsol 8 adresser: OK, 0 konsolfel. ?v=20261220a.

## S7.6 Text och innehåll (2026-12-20)
- [x] Tentan: förklaringen överst är en rad ("Varje uppgift på sin plats hos Thomas."); resten står i Hjälp under Tentan.
- [x] Kapitel: utfällt kapitels metarad utan "x % klart" (procenten står i rutan).
- [x] Uppgift: källan står inte två gånger när man kom från tillfället (kontextraden säger den redan); från Kapitel eller Tentan står den kvar i metaraden.
- [x] Uppgifter (källa): AI-tentorna heter "Övningstenta A/B/C" i översikten (längsta namnet nu 20 tecken).
- [x] Tillfällets beskrivning: borta bara för Thomas tentor (databasens anteckning om filerna). **Avvikelse från planens förslag** (bara seminarier): M0055M ("avvecklade kursen, inte Strömberg") och AI-tentorna ("Inte en riktig tenta") behåller sin, eftersom den säger något studenten behöver.
- [x] Sidfoten utan byggdatum; "Uppgiftsbanken byggd …" står under Inställningar › Din data.
- [x] Genomgången: resultatet kortare ("0 av 30 p · 0 av 6 ifyllda"; betyget dyker upp när alla är ifyllda), huvudraden lika bred som uppgiften (44rem), "Inlämnad efter 12 min" i stället för "0 h 12 min".
- [x] Hjälptexten följer ny struktur (gjort i S7.2–S7.3, Tentan-förklaringen tillagd här).
- Fel under arbetet, rättat: ett citattecken i tentan.js gjorde filen ogiltig (Tentan visades inte); hittat av testet, `node --check` på alla js-filer körs nu före regressionen.
- Öppet: en körning av steg_s74 gav ett "Undantag: undefined" utan detaljer; fem nya körningar med full felutskrift var rena. Följs upp i S7.7 (se där: inte återkommit).
- Test: steg_s76.json, regression test_bank och alla steg_*.json (13 filer), konsol 8 adresser. ?v=20261220c.

## S7.7 DESIGNLAG §9 på alla vyer (2026-12-20)
- [x] Avstegen loggade i AI/layout.md §9 (DESIGNLAG §10): brödtext 17 px (beslut 5), vikt 600 på valt läge m.m. och 12 px i treemapen m.m. (beslut 9), mellanrubriker 18–20 px (h2 i utfällt kapitel, Hjälp, strategiblock; fanns sedan S3/S6, loggad under #26 enligt planens förslag).
- [x] `--utfallning` borttagen ur style.css (användes inte).
- [x] **Rättat i dokumentet:** AI/layout.md §1 sa fortfarande att Hem visar "kommande föreläsningar" (borttagna i S7.3). Raden beskriver nu tidslinjen som den är.
- [x] Checklistan på 16 vyer (Hem, Kapitel, Kapitel utfällt, Tentan, plats 4, Utanför, Uppgifter, ett tillfälle, Sparade, en uppgift med lösningen öppen, Schema, Strategi, Inställningar, tentalägets start, pågående tenta, genomgång) plus Hjälp och sidfoten, på 320 px i ljust och mörkt: ingen sidledsscroll, inget element utanför skärmen, 0 KaTeX-fel, en h1, ingen tom vy, Tab ger synligt fokus i alla. Hjälprutan 288 px bred, fokus i rutan.
- [x] Kanttillstånd (L11): ny profil (Sparade har en förklarande text, Kapitel 0 %), allt gjort själv (Kapitel och Tentan 100 %, Slumpa en tenta fungerar), okänd uppgift ("Uppgiften finns inte"), okänd adress ("Sidan finns inte"). Okänt kapitel (`#/uppgifter/kapitel/99.9`) visar kartan utan fälld ruta och utan meddelande; lämnat som det är.
- [x] **Fel hittat och rättat:** tidslinjen på Hem. På tentadagen gick "Idag" utanför skärmen (405 px bred sida på 390 px), och från ca 25 dec på 320 px skulle "Idag" och "Tenta" ha krockat. Nu: etiketten står till höger om strecket upp till 70 % av tidslinjen, sedan till vänster; de sista 14 % (från 5 jan) bara ett kortare streck under "Tenta"; på tentadagen inget Idag-streck (raden ovan säger "Tentan är i dag"). Testat på 13 datum × 320/390/1100 px: ingen krock, inget utanför.
- [x] Svep: 173 uppgifter med lösningen öppen, 24 tillfällen, 26 kapitel, 7 platser, Strategi: 0 KaTeX-fel, 0 rå $, 0 tomma uppgiftstexter, 785 interna länkar, 0 trasiga; 36 länkade källfiler finns alla på disken.
- [x] Följt upp: steg_s74 körd fyra gånger till (en i regressionen, tre extra), alla rena. Undantaget från S7.6 har inte kommit tillbaka.
- Test: steg_s77.json (263 steg), regression test_bank och alla steg_*.json (14 filer), konsol.ps1 på 18 adresser: 0 konsolrader. `node --check` på alla js-filer. ?v=20261220f.

## S8 Kontrast, storlekar och luft (2026-12-20)
- [x] Förslag visat som bilder före/efter (scratchpad s8/bilder), Jonatan: "annars ser det bra ut".
- [x] style.css: brödtext #111 (mörkt #f2f2f2), en grå #6b6b6b för tyst och liten text (mörkt #9c9c9c), bas 16 px, h1 40 px, h2 18 px, liten 12 px, minst 11 px, radavstånd 1,5, steg-4 2rem, steg-5 4rem, listrader 0,8rem. Avsteget loggat i AI/layout.md §9.
- [x] Naven: "Hem" hade större mellanrum än de andra orden (min-width 44 px). Nu lika mellanrum; träffytan breddas med ::after i stället.
- Test: test_bank OK; alla steg_*.json 0 konsolfel. Testernas egna kontroller (t.ex. att naven ryms på en rad på 390 px och svepet i steg_s77) är inte genomgångna; Jonatan sa att det inte behövdes. ?v=20261220g.
- [x] Listraderna (Jonatan): titel, tyst datum (där listan blandar tillfällen), svårighet som fem staplar (ordet bara för skärmläsare) och sekundära kapitel (rollen "också"; kapitlet man står i visas inte). Numret och "svårighet" borta.
- [x] Uppgiftsvyn (andra varvet, Jonatan: "konstigt utan rubrik"): rubriken "Uppgift 1" (28 px), tillfälle och poäng som tyst rad ovanför; inte uppgiftens titel, som kan avslöja metoden. Uppgiften på en egen yta (avsteg loggat i layout.md §9). Direkt under: Hur gick det? och Nästa. Sedan hjälpen: Tips, Knep, Så vill Thomas ha det, Liknande, Visa lösningsförslag, och sist Kopiera/PDF/kapitel/svårighet. Tentaläget har samma huvud och yta.
- [x] Tips dolda: "Tips:" i 22 uppgifter (20 seminarieuppgifter, M0055M 2025-10-21 u4 och 2026-03-12 u4) flyttas till en hopfälld ruta Tips. Figurer efter tipset stannar i uppgiften (PS4 u6); poängen sist på tipsraden stannar (M0055M 2026-03-12 u4). Ledning i tentorna står kvar (stod på tentan). I tentaläget visas texten som på tentan.
- [x] Egna figurer, prov: `figurer/rita.py` ritar SVG ur databasens rekonstruktioner (alla 109 figurer har en), `figurer/figurer.js` laddas av sidan. Figuren ersätter textbeskrivningen; beskrivningen blir figurens namn för skärmläsare. Linjer i textfärg, kurvor och fyllning i accentfärgen, följer temat. 4 av 109 ritade och jämförda med PDF-sidan: ellips (240109 u2), tetraeder i kub (240109 u5), nivåkurvor (241023 u3), ögla (M0068M okt u6). Väntar på Jonatans OK innan resten.
- Test: steg_uppgift, steg_tentalage, steg_kapitel 0 konsolfel. ?v=20261220j.
- [x] Uppgiftsvyn, tredje varvet (Jonatan): raden ovanför rubriken säger var uppgiften kommer ifrån: "Thomas · 29 maj 2026 · kapitel 15.5, 15.6, 15.7 · svårighet 3 av 5 · 5 p" (M0055M, seminariet och övningstentorna med sitt namn). Kopiera uppgiften ligger i uppgiftens yta. PDF:en står bredvid Visa lösningsförslag. Raden längst ned är borta.
- [x] Så vill Thomas ha det (Jonatan): avsnittet Allmänt står nu överst under Strategi; i uppgiften bara avsnitten för uppgiftens typ (158 uppgifter har rutan, 15 inte, som förut), med en länk till Strategi. Bank.thomasAllmant() ny; test_bank OK.
- [x] Svårighet som chili (Jonatans chili-rating.md och chili.svg i Downloads, ikonen oförändrad): Delar.chili(n, höjd), fem chili, tomma med opacity 0,22, currentColor, role="img" med "Svårighetsgrad n av 5". I listorna (12 px) i stället för staplarna, i uppgiftsvyn och tentalägets genomgång (14 px).
- [x] Uppgiftsvyn: Tillbaka-raden och källraden är en rad: "← Tillbaka  Thomas · 29 maj 2026 · kapitel 13.7, 12.1 · (chili)". Poängen står vid rubriken: "Uppgift 3  5 p". Tentaläget har poängen vid rubriken och källraden (i genomgången) ovanför.
- Test: steg_uppgift, steg_tentalage, steg_s76, steg_s77 0 fel (testerna pekade om till nya klasser). ?v=20261220o.
- [x] Agentgranskning av uppgiftsvyn (2026-12-20), Jonatans beslut: Visa lösningsförslag · PDF direkt under uppgiften (man kan kontrollera innan man bedömer); bedömningen och Nästa en kompakt rad under den (36 px med mus, 44 px på pekskärm, tre lika breda knappar på mobil, rubriken "Hur gick det?" bara för skärmläsare); Tips, knep, Thomas och liknande kvar längre ned (tipsen ska vara svårare att nå). Agentens övriga punkter (hjälptext 12 px, ytans kontrast, "• (a)", "(1 p)"-brytning, tentaläget på mobil) inte gjorda.

- [x] **B Arbetsyta inbyggd** (Jonatan 2026-12-20 valde prototyp B i `prototyp-uppgiftsvy/`, efter jämförelse med A Fokus). Uppgiftsvyn: två spalter (sidan 72rem), kort till vänster med Tillbaka ovanför rubriken (dit man kommer; Jonatans punkt 3, ersätter källraden), "Uppgift 3" med poängen, uppgiften, Kopiera · Original-PDF och lösningen som utfällning i kortets fot; panel till höger med Hur gick det? (‹ 3 av 7 ›, Nästa), fakta (källa, tillfälle, kapitel, svårighet, poäng) och Hjälp. Panelen följer med vid scroll men blir aldrig högre än fönstret, och bara en hjälpdel är utfälld åt gången (punkt 2). Under 60rem: Hur gick det? som kompakt rad i kortet direkt efter lösningen (punkt 1, Jonatan: "kompakt rad"), fakta och Hjälp under. Tangentgenvägarna syns som små rutor på dator, inte på pekskärm (punkt 5).
- [x] Tentaläget i B (punkt 4, visat som prototyp och godkänt): uppgiften i kortet; panelen har tentans namn, tiden i stort, numren och Dölj tiden · Lämna in · Avbryt, frågan överst i panelen, och Nästa / ← Föregående; i genomgången resultatet och en ruta med Dina poäng, Hur gick det? och Nästa. Under 60rem tiden och numren ovanför uppgiften, resten under.
- [x] Router: `body[data-vy]` (för sidbredden). Borttaget ur style.css: den gamla uppgiftsytan (`.uppg-text`-bakgrunden), `.uppg-kopiera`, `.tyst-lank`, `.visa-rad`, `#losning`-marginalen, `.hjalpdel`, `.avslut`, `.avslut-rad`, `.tl-huvud`. Tillbaka-länken kortar tillfällets namn före " – " ("Övningstenta A", inte "Övningstenta A – Flervariabelanalys (M0068M)").
- **Avvikelse från prototypen:** tentaläget har samma textstorlek som uppgiftsvyn (18 px, spalt 40rem); i prototypen hade det sida/:s 17 px. Gjort för att samma uppgift ska se likadan ut (DESIGNLAG L9).
- Avsteg loggade i AI/layout.md §9 (kort med ram och skugga, 18 px/40rem, panelens 13–14 px och h1 32 px); §5 och §6 beskriver uppställningen.
- Test: `node --check` på alla js-filer; test_bank OK; alla 14 steg_*.json 0 konsolfel, jämförda rad för rad med en körning före ombygget. Skillnaderna är väntade: Tillbaka-texten, h1 utan poängen i texten ("Uppgift 2", poängen står bredvid), "Själv" (den kompakta radens etikett läses först), textstorlek 18 px, fokusordningen i s77 (panelen efter kortet; fokus fortfarande synligt överallt), den slumpade tentan. steg_uppgift, steg_s74 och steg_s76 pekade om till nya klasser (s76: tiden ovanför uppgiften på 390, panelen till höger på 1100). Skärmbilder ljust/mörkt på 1280, 390 och 320 px: ingen sidledsscroll. ?v=20261220q.
- Öppet (stort sett oförändrat): figurerna (4 av 109, väntar på OK), agentens övriga punkter, "Öppna i GeoGebra" (ieer.txt). Statusknapparna i tentalägets genomgång blir trånga på mobil ("Gjord med hjälp" på två rader).

- [x] **Riktning c och förslagen 1–11** (Jonatan 2026-12-20: agenten granskade resten av sidan mot B, gjorde förbättringsförslag ur sina skärmbilder, de visades före/efter; "ser bra ut, genomför"). Byggt det som visades:
  - Skal och ark: varje vy utom uppgiftsvyn och tentaläget på ett ark med ram (`--ark-yta`), h1 32 px med hårstreck under, sidan 72rem, arket kant i kant på mobil. Poängpillret i mörkt tema rättat (`--yta` pekar på arket i kort och panel).
  - 1 Hem: raden Fortsätt / Börja / Öva vidare (nästa ogjorda i senaste listan; uppgiftsvyn sparar `m0068m.tentasida.senast`), kartan lägre (140 px, 200 px på mobil) med "X % gjort".
  - 2 Filtret visar bara svårigheter och typer som finns i listan (plus valda); svårighet som chili; "(beskrivs i analysen)" borta ur typnamnen.
  - 3 Tillfället: PDF:erna sist; "Alla 6 gjorda" när allt är gjort (Delar.framsteg likadant).
  - 4 Visningen ändrar "**[Anm. vid konvertering]**" till "Not om originalet:" och tar bort "Se `analys/avvikelser.md` AV-n.". Databasen orörd; Kopiera tar råtexten. Svep över alla 173 uppgifter med lösningen öppen: 0 anm, 0 avvikelser.md, 0 KaTeX-fel.
  - 5 Listor med flera källor har källan först ("Thomas 29 maj 2026").
  - 6 Kapitel visar Svagast först som standard på mobil (Karta på dator).
  - 7 Uppgiftsvyn på mobil: "· 3 av 7" efter Tillbaka och ‹ föregående i den kompakta raden.
  - 8 Tentaläget på mobil: tid och nummer på en rad ovanför uppgiften.
  - 9–11 Hjälptexten i nav-ordningen (Hem, Kapitel, Tentan, Uppgifter); Sparade och tillfället säger "Uppgifter" i stället för "Källa"; hopfällda rutor har en vridande pil; `.val` som segment; flikarna träffyta 44 px utan att knuffa texten.
  - Efter skärmbilderna: glappet ovanför Tema i Inställningar borta; mellanrummet före "· 3 av 7" minskat.
- **Inte byggt (visades inte på jämförelsesidan):** liten text 13 px, en gemensam huvudknapp (`.huvudhandling`/`.uv-nasta`), Tillbaka-texten "‹ dit man kommer" i listorna, panelen i tillfällesvyn. **Väntar på beslut:** länk per modul i Hem-kartan (det finns ingen modulvy att länka till). **Inte åtgärdat:** dubbel rad i en kopia och "ingen officiell lösning" två gånger (agentens förslag 4).
- Avsteg loggade i AI/layout.md §9 (ark med ram, h1 32 px, `.val` med skugga); §0 och §7 beskriver skalet och Hem.
- Test: `node --check` på alla js-filer; test_bank OK; alla 14 steg_*.json 0 konsolfel, jämförda med körningen efter B: skillnaderna väntade (hjälptexten, "· N av M", källan först i listor, "Alla N gjorda", färre filterval, fokusringens inre färg, s77: Kapitel på 320 px visar listan, så andelarna i svepet är tomma; tentaläget har två statusgrupper, listan och segmentet). Skärmbilder av 12 vyer ljust/mörkt på 1280 och 390: ingen sidledsscroll. ?v=20261220s.
- [x] **Tidslinjen på Hem** (Jonatan 2026-12-20: "borde börja efter modul 5 och visa alla helger samt röda dagar"): börjar tor 17 dec (Repetition, dagen efter modul 5:s sista pass) och går till tentan ons 13 jan, en ruta per dag. Helg mellangrå, röd dag röd (juldagen, annandag jul, nyårsdagen, trettondedag jul, uppräknade under linjen), tentadagen svart, passerade dagar som låga staplar. Etiketter: vecka och datum vid första dagen och varje måndag (v 51–v 2). Helgdagarna räknas i kurs.js (`Kurs.dagtyp`, `Kurs.vecka`) enligt lagen 1989:253, påsk och midsommar inräknade, kontrollerat 2025–2027.
  - **Avvikelse att stämma av:** julafton och nyårsafton är inga röda dagar enligt lagen; de visas som helg (grå), med namnet i rutans tooltip. Söndagar visas som helg, inte som röda.
  - Följd: före 17 dec syns inget Idag-streck (tidslinjen har inte börjat); raden "N dagar kvar" står kvar. Modulerna 1–5 syns inte längre i tidslinjen.
  - Test: steg_s72–s75, s77 0 konsolfel; s77:s Idag/Tenta-kontroll OK på 320 och 390 för alla datum. s72:s "nu" (aktuell modul) är nu alltid tom. ?v=20261220t.
- [x] **Tidslinjen, andra varvet.** Agenten gjorde fem förslag: kalender, remsa, pluggdagar, veckor och linje (scratchpad tidforslag). Jonatan: "dom är alla alldeles för komplicerade. man vill ha ett hum om hur långt det är kvar", helgerna diskret markerade och de dagar man kanske inte pluggar (jul och nyår). Ersätter första versionen ovan:
  - En linje 8 px från 17 dec till tentan. Dagar som varit fylls i grått och tentadagen är svart. Helgerna är diskret mörkare, och trettondedag jul (ons 6 jan) visas som helg. Jul (24–26 dec) och Nyår (31 dec–1 jan) har en dämpad röd ton med ordet under.
  - Ingen förklaringsrad och inga veckonummer längre. Rutans tooltip säger dag och helgdagens namn.
  - Test: steg_s72 och s77 0 konsolfel. s77:s Idag/Tenta-kontroll OK för alla datum. ?v=20261220u.
  - Jonatan: "snyggt men någon brytning mellan veckorna hade hjälpt". Nu finns ett glapp på 3 px (efter "aningen tydligare" 5 px) före varje måndag, i arkets färg. ?v=20261220v.
- [x] **Modulnummer, filterruta, Ingår delvis** (Jonatan 2026-12-20):
  - Hem: varje block i kartan har "Modul N" överst. Numret kommer från kursens moduler m1–m5. Numret står också i rutans tooltip och skärmläsartext.
  - Filter och ordning öppnar en ruta ovanpå listan med Klar, och stängs med Esc eller ett klick utanför. Den står kvar öppen och fokus stannar på samma val medan man väljer. **Gäller överallt där filtret finns** (Kapitel, Tentan, Uppgifter, tillfällen, Sparade), eftersom det är samma del. Säg till om den bara ska gälla Kapitel. Det öppna läget sparas inte längre mellan vyerna.
  - Rättat på vägen: när man valde ett filter i Kapitel hoppade sidan upp till toppen (kartan mättes medan sidan var kort). Nu står scrollen kvar.
  - Kapitel: "Används också i" heter nu "Ingår delvis (N)" och är hopfällt, med en rad om vad det betyder. Det är samma mönster som Kan också komma här i Tentan. Delen är öppen om kapitlet inte är huvudkapitel för någon uppgift, och det man valde sparas (`kapocksa`). Öva det här kapitlet och Nästa räknar som förut med alla uppgifterna.
  - Test: test_bank OK; alla 14 steg_*.json 0 konsolfel. **steg_s7a steg 15 kastade ett undantag redan före B** (letade efter `.verktyg`, som blev `.uv-verktyg`). Jag hade missat det i tidigare rapporter. Nu är det ompekat och fungerar. ?v=20261220y.
- [x] **Kopiera och GeoGebra i panelen** (Jonatan 2026-12-20). Uppgiftsvyn har en ny ruta mellan fakta och Hjälp med två rader:
  - Kopiera uppgiften (K). Raden blir "Kopiera med lösning" när lösningen är öppen, som förut.
  - Öppna i GeoGebra ↗.
  - På mobil står rutan mellan fakta och Hjälp under kortet. I kortet står bara Original-PDF kvar.
  - **GeoGebra öppnar den tomma 3D-räknaren** (geogebra.org/3d) i en ny flik. Uppgiftens ytor och kurvor fylls inte i, för det finns inga GeoGebra-kommandon i databasen. De skulle behöva skrivas för varje uppgift och kontrolleras.
  - Kopiera-texten byts nu bara i knappens text, så att tangenten K står kvar (`Delar.kopiera`). Detta stänger punkten "Öppna i GeoGebra" (ieer.txt).
  - Test: steg_uppgift, s74, s76, s7a, s77 och tentalage 0 konsolfel och 0 undantag. ?v=20261220z.

## S9 Figurer och GeoGebra (planen i AI/S9-plan.md)
- [x] Planen godkänd (Jonatan 2026-12-20). Besluten:
  - GeoGebra öppnas i ny flik;
  - GeoGebra visar bara det som står i uppgiften, aldrig svaret;
  - knappen döljs där det inte finns något att rita.
- [x] **Fas 0, prov.**
  - `geogebra.html?u=<uppgift>` (ny flik) laddar GeoGebra (`deployggb.js`, 3D- eller 2D-räknaren) och kör uppgiftens kommandon ur `geogebra/kommandon.js`. Överst står vad som är ritat och vad som inte är ritat. Utan internet, eller om laddningen tar mer än 30 s, visas i stället en rad `Execute({...})` att kopiera till geogebra.org (variant b2).
  - Knappen i uppgiftsvyn syns bara när uppgiften har kommandon. Nu gäller det 3 uppgifter: Thomas 29 maj u3 (yta, kurva, punkt i 3D), PS3a u6 (område) och Thomas 27 aug u5 (vektorfält och båge).
  - **Lärdomar om GeoGebra:**
    - `i` är den imaginära enheten och kan inte användas som räknare.
    - UnitVector och Segment fungerar inte i 2D-räknaren, så vektorer normeras för hand och sträckor ritas som Curve.
    - En olikhet ritar hela randkurvorna, så ränderna ritas för sig.
    - Utan SetAxesRatio(1, 1) blir cirklar ellipser.
    - Skriptkommandon ger false fast de lyckas, så testet kontrollerar i stället att varje definierat objekt finns.
  - Kontrollerat: alla definitioner finns och är definierade i GeoGebra. Fältets riktning är kontrollräknad i (1, 0) och (0, 1), och bågens pil går moturs.
  - GeoGebras licens tillåter icke-kommersiell användning, och sidan är en privat studiesida.
  - Jämförelsesida med GeoGebra-bilderna och de 4 figurerna bredvid PDF-sidan: scratchpad fas0/index.html.
  - **Avvikelse att stämma av:** öglan i Thomas 20 okt u6 är jämnare än originalets, som har små bucklor. Uppgiften gäller vilken ögla som helst, men formen skiljer sig.
  - Test: steg_uppgift, s76 och s7a 0 konsolfel och 0 undantag. ?v=20261221a.
- [x] Jonatan: "kör som det är nu då men man ska ju kunna använda det som vanligt, alltså om man vill göra ett plan och kolla var det korsar". Uppföljningen:
  - GeoGebras meny är påslagen (spara, exportera, inställningar). Verktyg och inmatningsfält fanns redan. Mattetangentbordet visas bara på pekskärm.
  - Provat i Thomas 29 maj u3: att lägga till planet z = 4 ger skärningskurvan med ytan (IntersectPath), och skärningen med γ ger två punkter, (2, 0, 4) och (−2, 0, 4).
  - Verktygen "Plan genom tre punkter" och "Skär två ytor" finns.
- [x] Jonatan: "det ska va precis det verktyget GeoGebra är och inte massa andra konstiga features som ledtrådar etc. det är redan fusk att öppna GeoGebra så det spelar ingen roll om den skulle råka ge svaret". Ändrat:
  - GeoGebra-fliken har ingen rad överst längre. Uppgiften står i flikens namn, till exempel "Uppgift 3, Tenta 29 maj 2026 · GeoGebra".
  - Inga egna färger eller tjocklekar.
  - Fälten `ritat` och `utelamnat` är borttagna ur kommandon.js och ersatta av en kommentar per uppgift.
  - Beslut 2 i S9-planen är ändrat: svaret spärras inte, och det finns inga ledtrådar eller deluppgiftsknappar.
  - Test: de tre provuppgifterna, där alla definitioner finns.
- [x] **Fas 0 klar.** Jonatan: "ja dom är bra, visst om du vill". Alla fyra figurerna är godkända.
  - Öglan i Thomas 20 okt u6 är omritad med originalets bucklor: punkter avlästa ur PDF-sidan och förbundna med en sluten Catmull–Rom-kurva.
  - Kontrollerat i ljust och mörkt. ?v=20261221b.
- [x] **Fas 1, inventering** (agent, avstämd av mig): `AI/S9-inventering.md`, med en post per uppgift (173 st).
  - **Figurer:** 109 figurer i 74 uppgifter, 4 ritade och 105 kvar. 55 står i uppgiften (29 2D, 24 3D, 2 nivåkurvor) och 54 i lösningen (52 skisser, 2 3D).
  - **GeoGebra:** 155 ja, 9 delvis och 9 nej (didaktikuppgiften, sju kedjeregeluppgifter med okänd f och PS1 u9). 119 behöver 3D och 45 räcker med 2D. 3 är klara och 161 kvar.
  - **Kontroller:** varje ekvation i inventeringen är citerad ur uppgiftstexten och kontrollerad med skript, och inga saknades. Siffrorna stämmer med min egen räkning ur databasen (55/54, typerna).
  - **Kvar att avgöra:** åtta principer (P1–P8) och 21 osäkra uppgifter, som står sist i filen. Frågorna till Jonatan om dem gäller punkt-uppgifter, konstanter, rena vektorfält och områden som gränserna inte avgränsar.
- **Pausat 2026-12-20** (Jonatan: "pausa, jag måste göra mitt schema"). Sidan fungerar som den är:
  - GeoGebra-knappen finns på 3 uppgifter och syns inte på de andra.
  - 4 figurer är ritade.
  - **Nästa steg:**
    1. Få Jonatans svar på fyra förslag:
       - uppgifter där bara en punkt går att rita får ingen knapp;
       - okända konstanter blir skjutreglage, även där konstanten är svaret;
       - rena vektorfält (PS4, PS5) ritas;
       - 2025-03-13 u4 och PS3a u2 ritas bara med det område som originalets figur visar.
    2. Börja med Thomas tentor (19 uppgifter), figurer och GeoGebra i samma omgång. Sedan figurerna i uppgiftstexterna, därefter resten.
  - **Uppskattning:** ca 11 omgångar kvar, ungefär 2–3 miljoner tokens.

## Schema-fliken: pluggschema (2026-12-20)

Jonatan bad om ett schema utifrån skrivbordsmappen (inlarningsmetod-intervju.md, a-mind-for-numbers-nyckelfynd.md). Hans svar: utgå inte från planen 15 dec (inget av 15.6, 16.6, 17.4 gjort), ledigt 24–26 dec och 31 dec–1 jan, 1,5 h per dag, visas på Schema-fliken.

- `js/vyer/schema.js`: 21 dec–12 jan, 18 pluggdagar, 55 uppgifter (kontrollerade: alla finns, inga dubbletter). Faser: Lär in (en typ per dag: exempel, själv, repetition 1/3/7 dagar bakåt), Blanda (4–8 jan), Provtenta (Thomas 20 okt 2026 i två delar 9–10 jan, rättning 11 jan), Vila (12 jan). Kapitelnummer kontrollerade mot bankens huvudkapitel.
- Dagen bockas av när alla dess uppgifter är markerade gjorda (Status), inget eget tillstånd. Dagens/nästa dag är öppen, passerade dagar tonas ner. Inga föreläsningar.
- `Delar.kontextFor`: ny kontext `schema:ÅÅÅÅ-MM-DD`, Nästa går bland dagens uppgifter, Tillbaka till Schema.
- CSS `.sch-*`, `?v=20261221c`.
- Antaganden att stämma av: Lagrange hoppas över (0/3); provtentan delas i två dagar för att hålla 1,5 h; 23 dec:s uppgift Thomas 29 maj u1 har huvudkapitel 14.3 (randen kan kräva Lagrange).
- Test: test_bank OK, s72/s73/uppgift 0 fel; egen körning 1280/390, ljust/mörkt, PROTO_IDAG 25 dec och 5 jan.

## Schema-fliken omgjord som Idag i gamla appen (2026-12-20)

Jonatan: listan med alla dagar var inte alls vad han ville ha; schemat ska fungera som i hans gamla tentaapp (Documents/tentor/sida, vyIdag/vySchema). Hans svar: exakt som gamla, behåll ämnesordningen men i pass, två hela tentor; första dagen i morgon (21 dec).

- js/vyer/schema.js omskriven: en dag i taget (#/schema, #/schema/ÅÅÅÅ-MM-DD) med pilar ← →, dagar kvar, Nu · Pass N med Starta, klara/kommande pass hopfällda, tentapass startar tentaläget utan att lista uppgifterna, Repetera räknas fram ur status (med hjälp efter 1 dag, själv efter 3), en repetitionsuppgift läggs i dagens sista pass och sparas per dag, Visa hela schemat (#/schema/hela) som enkel lista.
- Innehåll: 2 pass à 2 uppgifter, samma ämnesordning; tenta 1 = Thomas 27 aug 2026 (6 jan), tenta 2 = Thomas 20 okt 2026 (9 jan), dagen efter räknas tentans uppgifter om. 27 aug-uppgifterna togs bort ur tidigare dagar.
- Status.tid/markerade (för Repetera), router #/schema/<dag|hela>, menyn markerar Schema för uppgifter öppnade från schemat, Delar.kontextFor schema:<dag>.<pass> och schema:repetera. CSS kopierad från gamla appen. ?v=20261221d.
- Test: test_bank OK, s72/s73/uppgift 0 fel; egen körning 20 dec (visar 21 dec), 21 dec (Nu · Pass 1, Starta, Nästa inom passet), 6 jan (tentapass), hela, 390 ljust/mörkt.

## Städning och GitHub Pages (2026-12-20)

Jonatan: städa upp koden och förbered för GitHub Pages. Hans val: allt publikt även PDF:erna, ett skript som bygger docs/, förbered git men han pushar själv.

- Städning: 8 oanvända CSS-regler borttagna (textknapp, tertiar, platshallare, statusvalen, uv-verktyg-knapp, tid-etikett.rad0/rad1, tid-datum), inaktuella kommentarer rättade, tom favicon (data:) i index.html och geogebra.html så att ingen favicon.ico efterfrågas.
- bygg_webb.py (roten): bygger docs/ med sidan, dist-filerna i docs/data/ och de 43 originalfiler banken länkar till i docs/kallmaterial/ (46 MB); skriver om ../dist/ och ../kallmaterial/; .nojekyll; kontrollerar att inget pekar ut ur docs/ och att alla lokala filer finns. Inget i sida/, dist/, kallmaterial/ ändras.
- test/klick.js: KLICK_URL för att testa en annan adress. docs/ testad via http (py -m http.server): data, KaTeX, PDF (200 application/pdf), Schema och GeoGebra laddar, 0 konsolfel.
- git: repo i projektroten (main), .gitignore utan rotens kallmaterial/ (dubblett av docs/kallmaterial), README-avsnitt Webbversion. Första commit 49de744, 36,5 MB. Inget pushat.

## GoatCounter (2026-12-20)

- bygg_webb.py: GOATCOUNTER_KOD = "jonis4"; taggen läggs bara i docs/index.html och docs/geogebra.html. index.html räknar varje #-vy (no_onload + load/hashchange, utan ?fran=). Byggkontrollen hoppar nu över externa adresser.
- Test via http: count anropas vid start och vybyte (lokalt hoppas räkningen över: localhost), sidan laddar som förut.

## Buggsvep (2026-12-20)

- Alla 16 klicktester + test_bank: 0 undantag, 0 konsolfel. Nytt svep över 458 adresser (alla vyer, kapitel, tillfällen, schemadagar, varje uppgift med och utan fran): inga katex-fel, ingen undefined/NaN-text, inga trasiga bilder, inga råa $; enda fynden var tentaläge för seminarier, som ingen länk leder till (kanSkrivas). Mobil 390: ingen sidledes scroll.
- Fix: #/schema/<datum utanför schemat> visade dagen utan år och tomt innehåll; visar nu dagens schemadag.

## S9, omgång 1: Thomas tentor (2026-12-22)

- [x] Figurer: 17 nya i figurer/rita.py (totalt 21 av 109). Alla figurer i Thomas tre tentor är ritade. Sedda i kontaktark mot PDF-sidorna; väntar på Jonatans OK.
- [x] GeoGebra: 16 nya uppgifter i kommandon.js (totalt 19). Alla 18 Thomas-uppgifter kör utan saknade objekt och är sedda i skärmbild. M0072M (essäfråga) har ingen knapp.
- De fyra förslagen från pausen följs som de stod (punkt-uppgifter utan knapp, konstanter som reglage, rena vektorfält ritas, bara originalets område), tills Jonatan säger annat.
- **Avvikelse att stämma av:** i originalskissen till 29 maj u3 pekar n åt motsatt håll mot (-4, 0, 1) i lösningen. Figuren följer siffrorna.
- 20 okt u5: det plana fältet F ligger dolt och slås på i algebrafönstret.
- GeoGebra-lärdomar: Polygon fungerar inte i 2D-räknaren; z trycks ihop med ZoomIn följt av SetAxesRatio(1, 1, k); hjälpfunktioner i x, y ritas som ytor i 3D om de inte döljs med SetVisibleInView.
- Test: test_bank OK, steg_uppgift utan konsolfel, bygg_webb.py OK. ?v=20261222a. Inte committat.

## S9 klar (2026-12-23, AI/S9-slutforande.md)

- [x] Figurer: 109 av 109 ritade. GeoGebra: 160 uppgifter med knapp. 13 utan: M0072M (essäfråga), kedjeregel/okänd f, eller bara en punkt att rita.
- Fem agenter (A–E), avstämda: alla kontaktark sedda, sex figurer stickprovade mot PDF, alla 160 GeoGebra-uppgifter omkörda efter ihopslagningen (0 saknade objekt, skärmbilderna sedda).
- Rättat vid avstämningen: etiketter g1–g3 som originalet saknar (2026-03-12 u3); 20 okt u5:s dolda fält går nu att slå på (SetLayer/HideLayer); en etikettkrock (2024-05-28 u4).
- Svep: 173 uppgifter i 1100 och 360 px: rätt antal figurer och knappar, ingen sidledsscroll, inga konsolfel. test_bank och alla steg-test utan fel. bygg_webb.py OK. ?v=20261223a.
- Att stämma av (originalets egna avvikelser, figurerna följer siffrorna eller behåller etiketten): se AI/S9-rapporter/.
- Committat och publicerat (30f101b).

## Buggsvep (2026-12-23)

- Svep: alla cirka 880 adresser i 1200 och 360 px, alla 19 tentalägen (18 tentor och slumpad) från start till genomgång, 15 udda adresser. Obs: webbläsaren släpper bara igenom cirka 200 adressbyten per 10 s, så ett svep måste kontrollera att adressen verkligen byttes.
- Fix: text på 7–8 px i 10 breda figurer (två bilder bredvid varandra). `Delar.figurBredd` ger dem mer plats (minst 11 px text); på mobil minst 9 px och rullning inne i figuren. Höga figurer begränsas till 28rem.
- Fix: adresser med trasig %-kod (#/uppgift/%) kraschade vyn; visar nu "finns inte".
- ?v=20261223b. Committat och publicerat (30f101b).

## S10: putsning efter Mac-genomgången (2026-12-23, AI/S10-plan.md)

- [x] Smårättningar, text 13 px, en knappstil, en pil per betydelse, full bredd, Hem med dagens schema till höger (sist på mobil), ikon (ikon.svg, ikon-180.png).
- [x] Rättat på vägen: formler skars av i nederkanten (588 av 973). Ett test som mäter `.formel` missar det; det är `.katex-display` som klipper.
- Utgick: Inställningar i menyn och stöd för ökad kontrast (Jonatan).
- Test: 14 vyer i 1280 och 360 px, ljust och mörkt; bredderna 320–1700; Hem med 12 datum och med klara pass; alla steg-test och test_bank. Bara Edge på Windows, inte Safari.
- ?v=20261223c. Committat och publicerat 2026-12-23.

## S11, steg 0–2: Hem och en färg för framsteg (2026-12-23, branch s11-tydligare-hem, AI/S11-plan.md)

- [x] Hem: "21 dagar till tentan", dagens ämne och sidans enda huvudknapp överst. Passrutan har bara passen. Mobil: toppen, passen, tidslinjen, kartan. Jul och nyår grå, procenten stor i kartan.
- [x] Statusmarkörerna i framstegsfärgen (själv status-5, med hjälp status-4).
- Schema.hemRuta är ersatt av Schema.hemLage (rubrik, rad, knapp, ruta).
- Test: Hem i 12 lägen i 1280 och 390 px, bredderna 320–1700, nio vyer ljust och mörkt. Alla steg-test och test_bank före och efter: bara avsedda skillnader. Obs: sparade i steg_kalla och fokus i steg_s77 kan variera när flera tester körs samtidigt.
- ?v=20261223d. docs/ är inte byggd och inget är publicerat. **STOPP 1:** Jonatan tittar.

## S11, ny riktning efter STOPP 1: inga call to action-knappar (2026-12-23)

- [x] Alla genvägar av typen Starta, Fortsätt och Öva är borttagna. Tentaläget nås via länkar, Repetera är en lista i Schema, riktiga kontroller är neutrala knappar. Stilen .huvudhandling finns inte längre.
- [x] Hem har S10:s uppställning igen, utan knapp. Schema.hemRuta är tillbaka (hemLage borttagen).
- Testerna steg_kapitel, steg_tentan och steg_tentalage letade efter knapparna och är ändrade.
- Test: Hem och Schema i 12 lägen, bredderna 320–1700, nio vyer ljust och mörkt, alla steg-test och test_bank. Kör högst cirka 6 webbläsare samtidigt; med 8 hann sidan inte ladda i steg_s77.
- ?v=20261223e. Inte publicerat. Steg 3–5 väntar på Jonatan (AI/S11-plan.md, Ny riktning).

## S11, visuellt språk (2026-12-23)

- [x] Nya grundfärger ljust och mörkt, dämpad statusskala, streck mellan rader, platta i menyn, etiketter (`Delar.tagg`), vikt 500, figurer i gråskala. Beslut och räknad kontrast: AI/S11-plan.md, Visuellt språk.
- Rättat på vägen: Windows ritar 500 som 600 när Segoe anropas med namn; `@font-face` med `local()` ger riktig 500. Figurernas text blev axelgrå, eftersom figurfilerna sätter currentColor direkt på texten.
- Test: alla steg-test och test_bank mot förra versionen (bara avsedda skillnader), Hem och Schema i 12 lägen, bredderna 320–1700, nio vyer och alla 109 figurer ljust och mörkt. Bara Edge på Windows, inte Safari.
- ?v=20261223h. docs/ är inte byggd och inget är publicerat.

## S11, genomgång av alla vyer (2026-12-23)

- [x] Inställningar: reglagen för Tema och Studietips har samma kapsel, kant och höjd som knapparna, utan grått spår och skugga (Jonatan: de passade inte in). Jag bytte dem först mot ord, det var ett missförstånd.
- [x] Knapparna tog sidans nya grå bakgrund i tentaläget och hjälprutan. Nu är alla knappar ofyllda med kant.
- [x] Hela schemat: "1/4 gjorda" i en egen kolumn till höger. Strecken går hela bredden, även i Tentan.
- [x] Tentaläget: rutan Lämna in/Avbryt ser ut som de andra rutorna, poängen är en etikett som i uppgiftsvyn, datumet står en gång på startsidan.
- [x] Strategi: jämnt radavstånd i ingressen. Tentan på mobil: siffran i höjd med namnets första rad.
- [x] Kapitelkartan: den avkortade etiketten "Ut…" är borta. Rutor utan titel visar kapitlets namn när man håller muspekaren över dem.
- Test: alla steg-test och test_bank (bara avsedda skillnader), Hem och Schema i 12 lägen, bredderna 320–1700, alla vyer och utfällda lägen ljust och mörkt samt 390 px ljust. Bara Edge på Windows, inte Safari.
- ?v=20261223k. docs/ är inte byggd och inget är publicerat.

## S11 publicerat (2026-12-23)

- [x] Jonatan godkände. docs/ byggd och testad, branchen s11-tydligare-hem ihopslagen med main. ?v=20261223k.
