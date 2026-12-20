# Den gamla tentasidan (M0067M) – vad den gör

Genomgång av `Documents/tentor/sida` (läst, inte ändrad), 2026-12-19.

## Jonatans beslut (2026-12-19)

- **A. Två flikar** i stället för fyra: **Schema** och **Uppgifter** (huvudfliken, där alla uppgifter finns).
- **B. Uppgifter kan visas på tre sätt**, som man väljer mellan:
  - **Källa**: efter var de kommer ifrån (Thomas tentor, M0055M, seminarier, AI-tentor osv.) och vilken tenta. Det som var *Bank*.
  - **Kapitel**: efter Adams-kapitel.
  - **Tentan**: efter vilken plats på tentan de hör till.
- **C. Kapitel visas som en treemap** över alla kapitel, där rutans storlek visar hur mycket kapitlet förekommer på tentan.
  - Storleken räknas på **alla** uppgifter, men Thomas tentor väger tyngre: en uppgift från Thomas väger 3 och alla andra 1. Huvudkapitel räknas fullt, också-kapitel till hälften. Vikterna är en konstant i koden och går att ändra. (Jonatan: "thomas tentor ska ha större påverkan men alla ska räknas".)
- **D. I vyn Tentan** står Thomas och AI-tentornas uppgifter på sitt nummer (1–6). M0055M- och seminarieuppgifter placeras efter uppgiftstyp, på den plats där typen oftast står hos Thomas (som diagnoserna på den gamla sidan).
- **E. Fliken Schema** får en platshållare tills vidare.
- **F. Allt annat** (uppgiftsvyn, tentaläget, din data, rad 25–44) **behålls som förut**, anpassat till M0068M.

**Så fyller du i:** skriv i kolumnen **Beslut** för varje rad: **B** (behåll), **Ä** (ändra, och skriv hur) eller **T** (ta bort). Lägg till det som saknas längst ned. Kolumnen *M0068M* är min kommentar om vad som skiljer sig för den nya kursen. Den är inget förslag, bara ett underlag.

## Navigering och ram

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 1 | Fyra flikar överst | Idag · Kapitel · Bank · Tentan | | Ä: **två flikar**, Schema och Uppgifter (beslut A). Ä S7.2: **fem ord**, Hem · Kapitel · Tentan · Uppgifter · Schema (S7-plan beslut 1) |
| 2 | Sidfot | Hjälp · Strategi · Inställningar | | |
| 3 | Hjälpruta | Visas första gången, kort lista över hur sidan funkar | | |
| 4 | Tillbaka-länk | Går dit man kom ifrån, inte alltid ett steg upp | | |
| 5 | Tangentbord | ← → nästa/föregående uppgift, L lösning, 1/2/3 status, S spara, K kopiera, F formelblad | | |
| 6 | Tema | Ljust / mörkt / auto | Kursverktyget har sitt eget utseende (DESIGNLAG) | |
| 7 | Fungerar via `file://` | Öppna `index.html` direkt, ingen server | | |

## Idag (pluggschema)

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 8 | Dagens pass | Schemat för dagen i pass, "Nu" är det första ogjorda passet, en stor Starta-knapp | Kräver ett nytt pluggschema fram till 13 jan. Kursverktyget har redan kursens gång. | Väntar: platshållare (beslut E) |
| 9 | Bläddra mellan dagar | ← → dag för dag, "X dagar kvar" till tentan | | Väntar: platshållare (beslut E) |
| 10 | Hela schemat | Lista över alla dagar med hur många uppgifter som är gjorda | | Väntar: platshållare (beslut E) |
| 11 | Flera scheman | Byt mellan scheman (t.ex. Eriks, Gustavs) | | Väntar: platshållare (beslut E) |
| 12 | Dagens repetition | En gammal uppgift läggs automatiskt till i dagens sista pass | | Väntar: platshållare (beslut E) |
| 13 | Repetera | Uppgifter gjorda *med hjälp* (efter 1 dag) eller *själv* (efter 3 dagar) kommer tillbaka för att räknas igen | | Väntar: platshållare (beslut E) |

## Kapitel

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 14 | Lista över avsnitt | Varje bokavsnitt med en stapel: hur många av dess uppgifter som är klarade | Adams-avsnitt, samma nummer som kursverktyget. Nytt: huvudkapitel / också-kapitel. | Ä: blir vyn *Kapitel* i Uppgifter, som en treemap (beslut C) |
| 15 | Sortera "svagast först" | Avsnitten där du klarat minst kommer först | | Ä: blir vyn *Kapitel* i Uppgifter, som en treemap (beslut C) |
| 16 | Fäll ut ett avsnitt | Visar uppgifterna, och en knapp "Öva bara det här kapitlet" | | Ä: blir vyn *Kapitel* i Uppgifter, som en treemap (beslut C) |
| 17 | Bevis för sig | Bevisuppgifter visas separat ("om tid finns") och räknas inte | Inga bevisuppgifter i M0068M (en essäfråga, M0072M) | |

## Bank

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 18 | Alla tentor i en lista | Med "X/9 gjorda" och "saknar lösningar" | 24 tillfällen | Ä: blir vyn *Källa* i Uppgifter (beslut B) |
| 19 | Filter-flikar | Alla · Gamla tentor · Övningstentor · Diagnoser · Sparade | Nya kategorier: Thomas tentor · M0055M · Seminarier · AI-tentor | Ä: blir vyn *Källa* i Uppgifter (beslut B) |
| 20 | En tenta | Uppgifterna i del för godkänt / högre betyg, länkar till original-PDF | Thomas tentor: 6 × 5 p, ingen G/VG-del | Ä: nås från vyn *Källa* |
| 21 | Sparade (bokmärken) | Spara en uppgift med bokmärket, se dem under Sparade | | |

## Tentan (uppgifterna efter plats)

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 22 | Tentans platser | Plats 1–9 med vilka typer som brukar stå där, alla bankens uppgifter sorterade efter plats | Plats 1–6 hos Thomas. M0055M har 7 platser med annan ordning. | Ä: blir vyn *Tentan* i Uppgifter (beslut B) |
| 23 | Stapel per plats | Sitter / själv / med hjälp i tre färger, plus "säkerhet" i procent | | Ä: blir vyn *Tentan* i Uppgifter (beslut B) |
| 24 | "Öva uppgift N" | Gå igenom alla uppgifter för en plats | | Ä: blir vyn *Tentan* i Uppgifter (beslut B) |

## En uppgift

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 25 | Uppgiften med matte | Text och formler (KaTeX), poäng, typ, avsnitt | Nytt: titel, svårighetsgrad 1–5, deluppgifter med egna poäng | B (beslut F) |
| 26 | Figurer | En rad "[Figur: …]" och en länk "Se figuren i PDF:en" | Databasen har detaljerade figurbeskrivningar, som går att rita upp igen senare | B (beslut F) |
| 27 | Lösningen dold | "Visa lösningsförslag", visas först vid klick | Nytt: facit per deluppgift; varning när originalets svar är fel (AV) | B (beslut F) |
| 28 | "Så vill examinatorn ha det" | Metodmall för uppgiftstypen, ur examinatorprofilen | Det finns en examinatorprofil och en knepkatalog för M0068M | B (beslut F) |
| 29 | Hur gick det? | Tre knappar: Gjord med hjälp · Gjord själv · Sitter. Klicka igen för att ta bort. | | B (beslut F) |
| 30 | Nästa uppgift | Stor knapp, eller "Sista uppgiften, tillbaka" | | B (beslut F) |
| 31 | Formelblad | Fälls ut under uppgiften | Thomas tentor: inga hjälpmedel enligt AI-tentornas försättsblad. Finns ett formelblad? | B (beslut F) |
| 32 | Kopiera för AI | Kopierar uppgiften (och lösningen om den är öppen) i LaTeX, med kurs och källa | | B (beslut F) |
| 33 | PDF-länk | Uppgiften i original-PDF:en | | B (beslut F) |
| 34 | Studietips | Korta rader ur *A Mind for Numbers* på vissa ställen, alla under Strategi | | B (beslut F) |

## Tentaläge

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 35 | Skriv som tenta | Startsida med tentans form, sedan helskärm | Skrivtid och betygsgränser finns för AI-tentorna, inte för de riktiga i databasen än | B (beslut F) |
| 36 | Timer | Räknar ned skrivtiden, går att dölja, överlever omladdning | | B (beslut F) |
| 37 | Under tentan | Bara uppgifterna och siffror 1–9, ingen navigering, inga lösningar | | B (beslut F) |
| 38 | Lämna in / Avbryt | Med en fråga först | | B (beslut F) |
| 39 | Genomgång | Efter inlämning: lösningen och statusknapparna, uppgift för uppgift | Nytt möjligt: räkna poäng mot betygsgränserna | B (beslut F) |

## Din data

| # | Funktion | Vad den gör | M0068M | Beslut |
|---|---|---|---|---|
| 40 | Sparas automatiskt | Status och bokmärken i webbläsaren, med historik per uppgift | | B (beslut F) |
| 41 | Kopia på disken | Skrivs automatiskt till en fil du väljer (Edge/Chrome) | Kursverktyget har en egen sparfil. Ska de dela? | B (beslut F) |
| 42 | Flytta till annan dator | Ladda ner / Läs in en JSON-fil | | B (beslut F) |
| 43 | Rensa / Ångra | Rensa all data, med ångra | | B (beslut F) |
| 44 | Flera flikar | Statusen hålls i takt mellan öppna flikar | | B (beslut F) |

## Saker databasen klarar som den gamla sidan inte hade

Skriv **J** (ja, vill ha), **N** (nej) eller **?** (vet inte).

| # | Möjlighet | Beslut |
|---|---|---|
| 45 | Filtrera på ursprung: Thomas · M0055M · seminarier · AI-tentor | J (ingår i Källa, beslut B) |
| 46 | Filtrera och sortera på svårighetsgrad 1–5 | J |
| 47 | Filtrera på uppgiftstyp (t.ex. Gauss sats, Greens sats, Lagrange) | J |
| 48 | Visa liknande uppgifter ("samma mall som …") och kopior mellan seminarier och M0055M | J |
| 49 | Länk från kursverktygets kapitel till uppgifterna här, och tillbaka | J, som: var i boken kapitlet står och rekommenderade uppgifter (ur kursverktygets kurs.json) |
| 50 | Visa vilka knep en uppgift kräver, ur knepkatalogen | J (ersätter "Så vill examinatorn ha det") |
| 51 | Slumpa en tenta i Thomas stil (en uppgift per plats 1–6) | J (layout.md §6) |
| 52 | Tydlig märkning av AI-uppgifter som *inte* riktiga tentauppgifter | J (databasen kräver det) |

## Det här saknas, eller vill jag ändra

(Skriv fritt här.)

-
