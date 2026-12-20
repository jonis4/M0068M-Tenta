# S9: Figurer och GeoGebra på alla uppgifter (plan, 2026-12-20)

Jonatan 2026-12-20: "nu är det 2 saker som måste göras på alla uppgifter, rita alla grafer samt göra att dom går att öppna direkt i GeoGebra (om det går). gör upp en plan"

Två spår som inte beror av varandra: **A Figurerna** (det som finns i originalen ritas om) och **B GeoGebra** (det uppgiften beskriver öppnas färdigt i GeoGebra). Båda följer samma regler: originalmaterialet ändras aldrig, inget gissas och allt kontrolleras mot källan innan Jonatan ser det.

**Beslut (Jonatan 2026-12-20, "geogebra ska öppnas i ny flik. låter bra. ja"):**
1. GeoGebra öppnas i en **ny flik**, inte i en ruta ovanpå uppgiften. Eftersom geogebra.org inte kan ta emot innehåll i länken provas två varianter i fas 0:
   - **b1:** en egen sida (`sida/geogebra.html?u=<uppgift>`) i en ny flik, med GeoGebra i helskärm och objekten färdiga;
   - **b2:** geogebra.org/3d i en ny flik, där kommandoraden kopieras så att man klistrar in den.
2. ~~GeoGebra visar bara det som står i uppgiften, aldrig svaret.~~ **Ändrat:** GeoGebra är vanliga GeoGebra med det som står i uppgiften inritat, och inget annat. Det finns inga ledtrådar, inga knappar för deluppgifter och ingen rad överst, och svaret spärras inte (Jonatan: "det ska va precis det verktyget GeoGebra är och inte massa andra konstiga features som ledtrådar etc. det är redan fusk att öppna GeoGebra så det spelar ingen roll om den skulle råka ge svaret på något"). Varianten b1 gäller, med menyn påslagen ("man ska kunna använda det som vanligt").
3. Knappen syns inte på uppgifter där det inte finns något att rita.

Planen i övrigt godkänd ("låter bra").

---

## Läget i dag

| | Antal |
|---|---|
| Uppgifter | 173 (Thomas 19, M0055M 84, seminarier 52, AI-tentor 18) |
| Uppgifter med figur i originalet | 74 |
| Figurer | 109: 55 i uppgiften, 54 i lösningen |
| Figurtyper (databasens rekonstruktion) | 52 skisser, 29 2D, 26 3D, 2 nivåkurvor |
| Ritade nu (`figurer/rita.py`) | 4, väntar på Jonatans OK sedan S8 |
| Objektens exakthet i rekonstruktionen | 139 exakta ur texten, 70 exakta i figuren, **93 ungefärliga** |
| GeoGebra | Knappen öppnar en tom 3D-räknare |

**GeoGebra, det tekniska:** geogebra.org har ingen dokumenterad länk som öppnar räknaren med innehåll ifyllt (`?command=` hittas inte i dokumentationen). Det som fungerar enligt GeoGebras egen dokumentation är att **bädda in GeoGebra i sidan** (`deployggb.js`, `appName: "3d"`), och när den har laddat köra uppgiftens kommandon med `evalCommand` ([Apps Embedding](https://wiki.geogebra.org/en/Reference:GeoGebra_Apps_Embedding), [App Parameters](https://wiki.geogebra.org/en/Reference:GeoGebra_App_Parameters), [Apps API](https://wiki.geogebra.org/en/Reference:GeoGebra_Apps_API)). Det kräver internet, men fungerar via `file://`. Reservvägen: kopiera en rad `Execute({...})` och klistra in den i geogebra.org/3d.

---

## Fas 0: Prov och beslut (stopp)

1. **GeoGebra-prov** på 3 uppgifter: en yta med kurva (Thomas 29 maj u3), ett 2D-område (polära koordinater) och ett vektorfält med en kurva (kurvintegral). Två varianter:
   - **a. Inbäddad:** GeoGebra öppnas i en ruta ovanpå uppgiften, med objekten färdiga. Ytan kan roteras, och det finns en knapp för helskärm.
   - **b. Ny flik:** geogebra.org/3d öppnas, och kommandoraden kopieras så att man klistrar in den.

   Kontrolleras: laddtid, mobil, mörkt tema, vad som händer utan internet, och att varje kommando ger `true`.
2. **Figurerna:** de 4 ritade figurerna visas igen bredvid PDF-utsnittet, för OK på stilen.
3. **Jonatans beslut:**
   - **a eller b.** Rekommendation: a, med b som reserv utan internet.
   - **Visar GeoGebra bara det som står i uppgiften?** Rekommendation: ja. GeoGebra ritar det som är givet (ytor, kurvor, områden, fält) men aldrig svaret, till exempel inga kritiska punkter och ingen normalvektor som efterfrågas, eftersom det skulle avslöja lösningen.
   - **Uppgifter där inget går att rita** (rent räknande, till exempel vissa i kedjeregeln och Taylor): knappen syns inte. Rekommendation: ja.
   - **Lösningens figurer (54 st):** ritas och visas bara när lösningen är öppen, som nu.

## Fas 1: Inventering (agent, jag stämmer av)

En rad per uppgift (alla 173) i `AI/S9-inventering.md`:
- **figurer:** id, plats, typ, och vad som är exakt eller ungefärligt;
- **GeoGebra:** ja, delvis eller nej, vilka objekt (ekvationer ur uppgiftstexten), och 2D eller 3D;
- **risker:** ungefärliga figurer där originalet bara är en skiss utan mått. Dessa ritas som skiss och märks, inget hittas på.

Klart när: alla 173 rader finns, och varje "ja" har sina ekvationer citerade ur texten. Rapport till Jonatan med antalen.

## Fas 2: Rita figurerna (i omgångar, stopp efter varje)

- **Omgångarna:** sex, ungefär 15–20 figurer var: Thomas, M0055M 2024, M0055M 2025, M0055M 2026, seminarier och AI-tentor.
- **Agenterna** skriver en funktion per figur i `figurer/rita.py` ur rekonstruktionen, med samma stil som de 4 första.
- **Jag kontrollerar varje figur** mot PDF-sidan:
  - Mått och ekvationer stämmer; exakta objekt räknas fram, inte ritas på känn.
  - Etiketterna stämmer.
  - Figuren avslöjar inget som originalet inte visar.
  - Den följer ljust och mörkt tema.
- **Jämförelsesida per omgång:** originalutsnittet och den nya figuren sida vid sida. Jonatan säger OK eller rättar innan nästa omgång.
- **Test per omgång:** svep över alla uppgifter. Inga trasiga figurer, alla figurer har en skärmläsartext (beskrivningen), och ingen sidledsscroll på 320 px.

Klart när: 109 av 109 figurer är ritade och godkända. Textbeskrivningen finns kvar för skärmläsare.

## Fas 3: GeoGebra-kommandon (i omgångar per uppgiftstyp, stopp efter varje)

- **En ny fil** `sida/geogebra/kommandon.js` med en lista kommandon per uppgift. Databasen ändras inte.
- **Omgångar per typ**, där likadana uppgifter får samma uppställning:
  1. ytor och kurvor;
  2. områden (dubbel- och trippelintegraler, polära, cylindriska och sfäriska koordinater);
  3. vektorfält och kurvor (kurvintegral, Greens sats, konservativa fält);
  4. ytor med normal (flöde, Gauss, Stokes);
  5. funktioner och nivåkurvor (gradient, extremvärden, Lagrange).
- **Automatisk kontroll** för varje uppgift:
  - Alla kommandon ger `true` i en inbäddad GeoGebra i testverktyget.
  - En skärmbild tas.
  - Ekvationerna jämförs tecken för tecken med uppgiftstexten.
  - Där det går görs en numerisk kontroll. Ett exempel: att kurvan ligger på ytan i Thomas 29 maj u3 räknas fram i punkter, utan att det visas.
- **Jag kontrollerar** att det ritade är exakt det som står i uppgiften, varken mer eller mindre. Jämförelsesida per omgång: uppgiftstexten bredvid GeoGebra-bilden. Jonatan säger OK.

Klart när: varje uppgift som är "ja" eller "delvis" i inventeringen har godkända kommandon. Knappen syns bara där kommandon finns.

## Fas 4: Inbyggt och avslutat

- **Uppgiftsvyn:**
  - Knappen öppnar GeoGebra med uppgiftens objekt (variant a eller b enligt beslutet i fas 0).
  - Utan internet: ett tydligt meddelande och reserven.
  - Knappen finns inte i tentaläget, eftersom det inte har några verktyg.
- **Test:** test_bank och alla steg_*.json. Ett nytt steg-test som öppnar GeoGebra på några uppgifter och kontrollerar att objekten finns.
- **Loggning:**
  - PROGRESS.md (S9);
  - layout.md §5 (figurer, GeoGebra) och §9 om något avviker;
  - DESIGNLAG, om en ruta ovanpå uppgiften kräver ett avsteg.

---

## Ordning och omfattning

- **Fas 0 först**, eftersom besluten där styr allt annat (liten, en omgång).
- **Fas 1 sedan**, eftersom den ger listan för båda spåren.
- **Fas 2 och 3 kan gå parallellt** med agenter: A i rita.py, B i kommandon.js, och de rör inte samma filer. Varje omgång väntar på Jonatans OK.
- **Ungefärligt** 6 omgångar figurer och 5 omgångar GeoGebra, alltså cirka 11 avstämningar.

## Risker

- **93 ungefärliga objekt:** skisser utan mått ritas som skisser, aldrig med påhittade mått. Osäkra figurer flaggas i jämförelsesidan.
- **GeoGebra kräver internet** och laddar några MB första gången. Om det inte går: reserven, alltså att kopiera kommandoraden.
- **GeoGebras villkor:** jag har inte läst GeoGebras licens för inbäddning. Den kontrolleras i fas 0 innan något byggs in.
- **Fel objekt:** en felskriven ekvation ger en bild som ser rimlig ut men är fel. Varje ekvation jämförs därför med uppgiftstexten, tecken för tecken.
