# PLAN – uppgiftsdatabas för tentaövningssidan (M0068M Flervariabelanalys)

Den här filen styr arbetet. Läs den i början av **varje** session, tillsammans med `PROGRESS.md`.

## Syfte

Bygga en **robust, modulär och verifierad databas** över alla uppgifter med lösningar som finns, så att en övningssida kan byggas ovanpå den. Databasen ska:

1. innehålla **varje** uppgift exakt en gång, med så mycket information som möjligt om uppgiften, lösningen och svaret
2. vara uppdelad efter **ursprung** (se Kategorier)
3. bevara annan relevant information: tentatillfällen, betygsgränser, författarbedömningar, knep, fel i originalen, motiveringen bakom de AI-genererade tentorna m.m.
4. vara **modulär**: en ny tenta eller en ny AI-tenta ska kunna läggas till utan att något befintligt ändras
5. **stämma**. Korrekthet går före allt annat, även före tid.

**Ingår inte:** att bygga själva hemsidan, att generera nya uppgifter, att skriva lösningar som saknas.

## Beslut (Jonatan, 2026-12-18)

1. **Kategorier:** "Thomas tentor" = de tre M0068M-tentorna (Strömberg). "Den andra tentan" = M0055M-serien (12 tentor 2024–2026, okänd författare).
2. **Teknik som sidan byggs i:** som de befintliga sidorna `C:\Users\jonat\Documents\tentor\sida` (M0067M-tentasidan) och `C:\Users\jonat\Desktop\M0068m\Sida\sida` (kursverktyget). Det innebär vanilla HTML/CSS/JS utan ramverk, och att sidan fungerar via `file://`. Datan läses som `window.X = {…}` ur en `.js`-fil som genereras och valideras av ett Python-`build.py`. Matte renderas med KaTeX och text skrivs i "markdown-light" (`**fet**`, `*kursiv*`, `- `-listor, `$…$`, `$$…$$`, `[Figur: …]`-rader). Se Exportformat nedan.
3. **Källmaterialet** får kopieras in i projektet. **Originalmappen ändras aldrig.**
4. **Figurer** klipps inte ut som bilder. De beskrivs i stället **så detaljerat att de går att återskapa** (se fas 4b).
5. **M0072M-alternativet** till 2026-05-29 uppg. 6 tas med som en egen post.
6. **Seminarieuppgifter som är kopior** av M0055M-uppgifter blir egna poster, och kopieringen **nämns** synligt i båda posterna.
7. **Svårighetsgrad** tas med. Den ska vara **relativ** till de andra uppgifterna och **förankrad i Thomas tentor**, inte en allmän bedömning (se fas 5).
8. **Saknad lösning** (M0055M 2026-01-13): det omräknade svaret visas, märkt som "ingen officiell lösning".
9. **Kapitel** (tillagt 2026-12-18): varje uppgift kopplas till de Adams-kapitel (avsnitt, t.ex. 15.5) den hör till. Det ska gå att se vilka uppgifter som hör till ett visst kapitel, och för varje uppgift vilket kapitel som är huvudkapitlet och vilka deluppgifter som hör till vilka kapitel. Se fas 4c.

Referensprojekten läses men **ändras aldrig** (samma regel som i kursverktygets `CLAUDE.md`).

---

## Utgångsläge (kartlagt 2026-12-18)

Källmappen är `C:\Users\jonat\Desktop\tentaanalys-M0068M`. Där finns resultatet av ett tidigare, fasindelat analysarbete (se dess `PLAN.md` och `PROGRESS.md`). Det mesta av grovjobbet är alltså redan gjort och kontrollerat:

| Vad | Var | Status |
|---|---|---|
| Original-pdf:er (20 tentor/lösningar, 12 seminarier) | `tentor/`, `Övningar/` | orörda original |
| Ordagranna .md-konverteringar, kontrollerade sida för sida mot pdf | `tentor optimerade/`, `Övningar optimerade/` | fas 1 klar, 37 konverteringsfel rättade |
| **154 uppgiftsfiler**, en per uppgift, med YAML-metadata och avsnitten Uppgift / Officiell lösning / Analys / Verifiering | `uppgifter/` | alla 154 har samma 21 metadatafält |
| 154 självständiga verifieringsskript (sympy/scipy) | `verifiering/` | 150 stämmer, 4 avviker (fel i originalen, bekräftade) |
| 3 AI-genererade övningstentor (A, B, C) à 6 uppgifter, lösningar, motivering, kontrollskript | `genererade-tentor/` | **inte** uppdelade per uppgift |
| Analyser: avvikelser, konverteringsfel, knepkatalog (39 knep), författare, bokkopplingar, inbördes likheter, frekvens, examinatorprofil, blindtest | `analys/` | klara |
| Adams kursbok som .md | `Boken.md` | används bara för referenser |

### Uppgifter som finns, per kategori

| Kategori | Källa | Tillfällen | Uppgifter |
|---|---|---|---|
| **Strömberg** (M0068M, examinator Thomas Strömberg) | riktiga tentor | 3 (2026-05-29, 2026-08-27, 2026-10-20) | 18 (6 à 5 p) |
| **M0055M** ("den andra tentan", annan okänd författare) | riktiga tentor | 12 (2024-01-09 – 2026-03-12) | 84 (7 per tenta, 3–6 p) |
| **Problemseminarium** (John Fabricius, V26) | PS1, PS2, PS3a, PS3b, PS4, PS5 | 6 | 52 (12+12+8+6+6+8) |
| **AI-genererad** (i Strömbergs stil, 2026-12-18) | tenta A, B, C | 3 | 18 (6 à 5 p) |
| **Summa** | | 24 | **172** |

Siffrorna ovan är räknade på filnamn och metadata. De ska bekräftas i fas 1, inte tas för givna.

### Kända specialfall att hantera

- **Dubbletter mellan arkiv:** varje Strömberg-tenta finns i två kopior (klassrummet och LTU-arkivet). De är redan sammanslagna till en uppgiftsfil per uppgift, med båda källorna i `fragekalla`.
- **M0072M-alternativ uppg. 6 (2026-05-29):** en didaktisk uppgift som bara finns i `tentor/2026-05-29 M0055M.pdf`. Den har **ingen** uppgiftsfil i dag. Den blir en egen post (beslut 5), med okänd författare, eftersom den bara finns i LTU-arkivets kopia.
- **M0055M 2026-01-13:** saknar lösning helt (7 uppgifter). Svaren finns bara som omräkning.
- **M0055M 2024-03-14 och tre `_svar`-tentor:** bara korta svar, inga fullständiga lösningar.
- **6 seminarieuppgifter är ordagranna kopior av M0055M-tentauppgifter** (enligt `analys/inbordes-likheter.md`).
- **4 officiella svar är fel** (AV-1, AV-15, AV-17, AV-19). Databasen måste visa rätt svar **och** att originalet är fel.
- **52 seminarieuppgifter** har `svar_officiellt: "se Officiell lösning"`, alltså inget utbrutet svar.
- **73 verkliga uppgifter (+11 AI) har deluppgifter** (a, b, c …). Svar ligger i dag per uppgift, inte per deluppgift. *(Rättat i fas 1, förhandsräkningen sa 50.)*
- **52 uppgifter har en figur i uppgiftstexten och 38 har handritade figurer i lösningen** (54 st.), ca 106 figurer totalt, som bara finns som textbeskrivningar. *(Rättat i fas 1.)*
- Fältet `svarsform` är fritext (~70 olika värden) och behöver normaliseras.

---

## Arbetsregler – gäller alltid

1. **Starta varje session** med att läsa `plan.md` och `PROGRESS.md`. Fortsätt exakt där `PROGRESS.md` säger.
2. **Källmappen ändras aldrig.** Allt arbete sker i `flervarre tentaapp/`. Källmaterialet kopieras in i fas 0 och kopian rörs sedan inte heller (kontrolleras med checksummor).
3. **Ordagrann text kopieras med skript, aldrig för hand.** Uppgiftstexter, lösningar och anmärkningar flyttas maskinellt, och ett kontrollskript bevisar att texten i databasen är identisk med källan.
4. **Rätta aldrig tyst.** Fel i original behålls ordagrant i originaltexten. Rätt svar läggs i ett separat fält, med hänvisning till avvikelsen (AV-nr).
5. **Håll isär fakta, härledning och bedömning.** Varje fält har en känd typ: `kalla` (står i originalet), `harledd` (räknad/utbruten ur källan, t.ex. ett svar per deluppgift) eller `bedomning` (egen slutsats, alltid med säkerhet hög/medel/låg). Detta syns i schemat.
6. **Gissa aldrig.** Oklart → `OSÄKER: <vad och varför>` i posten och en rad under *Öppna frågor* i `PROGRESS.md`.
7. **Lista allt först, en enhet i taget.** Innan en fas börjar skrivs hela checklistan (en rad per uppgift eller fil) i `PROGRESS.md`. Varje enhet görs klart och bockas av innan nästa.
8. **Sammanfatta aldrig flera uppgifter ihop.** Inga "osv", "samma som ovan".
9. **Spårbarhet.** Varje post anger sin källa (fil, sida) och vilken fil i källmappen den byggdes från.
10. **Stanna efter varje fas** med en kort fasrapport i `PROGRESS.md`, och vänta på Jonatans OK. Undantag: fas 4 kan köras utan stopp när piloten är godkänd.
11. **`PROGRESS.md` ska alltid räcka för att fortsätta**, även mitt i en fas.
12. **Matematik i LaTeX** (`$...$`, `$$...$$`) så att sidan kan rendera med KaTeX/MathJax. Kontrollera att inga styrtecken (`\t`, `\f`, `\a`) smugit in där backslash skulle stå (känt problem från förra projektet: `grep -P '[\t\f\a]'`).
13. **Filnamn och id:n utan å, ä, ö och mellanslag.** Innehållet får ha svenska tecken (UTF-8).

---

## Föreslagen arkitektur

Princip: **en fil per sak**, maskinläsbar JSON som sanningskälla, JSON Schema som kontrakt, och ett byggsteg som slår ihop allt till det format sidan vill ha. Då blir databasen versionshanterbar (git-diffbar), lätt att granska fil för fil, och oberoende av vilket ramverk sidan byggs i.

```
flervarre tentaapp/
  plan.md, PROGRESS.md, README.md
  kallmaterial/                 ← skrivskyddad kopia av källmappen + checksums.sha256
  databas/
    schema/                     ← JSON Schema för varje entitet (kontraktet)
    kategorier.json             ← strömberg, m0055m, problemseminarium, ai-genererad
    personer.json               ← Strömberg, Fabricius, okänd M0055M-författare, AI
    dokument.json               ← varje källfil (pdf/md): typ, sidor, ursprung, arkiv
    taxonomi/
      uppgiftstyper.json        ← de 24 kontrollerade typerna, med svenska visningsnamn
      kursplanmoment.json       ← kursplanens 9 moment
      knep.json                 ← knepkatalogen (39 knep) med beskrivning
      svarsformer.json          ← normaliserad lista
    tillfallen/<id>.json        ← en fil per tenta/seminarium/AI-tenta
    uppgifter/<id>.json         ← en fil per uppgift (173 st.)
    relationer/
      likheter.json             ← varianter/kopior mellan uppgifter
      avvikelser.json           ← AV-1 … (fel i original)
      konverteringsfel.json     ← KF-1 … (för spårbarhet)
    dokumentation/              ← längre texter som sidan kan visa: AI-motivering,
                                   examinatorprofil, frekvens, blindtest, knepkatalog (md + metadata)
  verifiering/                  ← kopior av verifieringsskripten + sparad utdata
  verktyg/                      ← import-, validerings-, kontroll- och byggskript (Python)
  build.py                      ← validerar och exporterar (som i de befintliga sidorna)
  dist/                         ← genererat, aldrig handredigerat: uppgiftsbank.js + uppgiftsbank.json
```

### Utkast: uppgiftspost (slutligt schema fastställs i fas 2)

```jsonc
{
  "id": "M0068M_2026-10-20_u4",
  "kategori": "stromberg",                 // stromberg | m0055m | problemseminarium | ai-genererad
  "tillfalle": "M0068M_2026-10-20",
  "nummer": 4,
  "poang": 5,                              // null för seminarier
  "titel": "Flöde genom halvsfär (Gauss)", // härledd, kort, för listvyer

  "uppgift": {
    "text_md": "…ordagrant, hela uppgiften…",          // kalla – kanonisk
    "ingress_md": "…text före a)…",                     // härledd ur text_md
    "deluppgifter": [                                   // tom lista om inga
      { "del": "a", "text_md": "…", "poang": 1 }
    ],
    "figurer": [ { "beskrivning_md": "…", "kalla": "…pdf s. 4", "bild": null } ],
    "kallor": [ { "dokument": "M0068M_tenta-1.pdf", "sidor": "1" } ]
  },

  "losning": {
    "finns": true,
    "typ": "officiell",                    // officiell | endast-svar | ai-genererad | saknas
    "form": "maskinskriven",               // handskriven | maskinskriven | typsatt-svar
    "text_md": "…ordagrant, inkl. [Anm. vid konvertering]…",
    "kallor": [ { "dokument": "…losningsforslag.pdf", "sidor": "7–8" } ]
  },

  "svar": [                                // ett per deluppgift (eller ett för hela)
    {
      "del": null,
      "officiellt_md": "Flöde $= 12\\pi$",        // kalla (som det står)
      "korrekt_md": "$12\\pi$",                    // det svar sidan visar
      "omraknat": "12*pi",                         // maskinläsbart (sympy-uttryck)
      "status": "stammer",                         // stammer | avviker | endast-omraknat | ej-verifierbar
      "avvikelse": null,                           // t.ex. "AV-1"
      "svarsform": "pi-multipel"
    }
  ],

  "verifiering": {
    "skript": "verifiering/M0068M_2026-10-20_u4.py",
    "metod_md": "Direkt ytintegral i sfäriska koordinater, utan Gauss sats.",
    "utdata": "verifiering/utdata/M0068M_2026-10-20_u4.txt",
    "kord": "2026-12-xx"
  },

  "klassificering": {
    "uppgiftstyper": ["flodesintegral", "gauss-sats"],
    "kursplanmoment": [8],
    "knep": ["sluta-ytan-gauss"]
  },

  "forfattare": {
    "uppgift":  { "person": "stromberg", "sakerhet": "hog" },
    "losning":  { "person": "fabricius", "sakerhet": "medel", "not": "trolig" }
  },

  "bok": { "adams": "16.6, 17.4", "koppling": "ingen-hittad", "not_md": "…" },
  "analys_md": "…avsnittet Analys ordagrant…",
  "relationer": { "liknar": [], "kopia_av": null, "mall_for": [] },

  "ai": null,                              // bara för ai-genererad, se nedan
  "proveniens": { "kallfil": "uppgifter/M0068M_2026-10-20_u4.md", "sha256": "…" },
  "osakert": []                            // OSÄKER-anteckningar
}
```

För **AI-genererade** uppgifter fylls `ai` med: genereringsdatum, vilken verklig mall/plats den följer (med uppgifts-id:n som belägg), om den är tentans "avvikande" uppgift, knep, motivering (ur `motivering.md`), ändringslogg (granskning 1 och 2) och kontrollskript. De ska alltid vara tydligt märkta som **inte riktiga tentauppgifter**.

Ytterligare fält som tillkommit efter besluten:

- `kapitel`: Adams-avsnitt som id:n i samma form som kursverktygets `kurs.json` (`"14.2"`, `"17.4"` …), så att kursverktyget kan visa "På tentan" per kapitel. För Thomas tentor jämförs förslaget med det som redan står under `tentor` i `kurs.json` (läses, ändras inte). Skillnader listas för Jonatan.
- `kort`: kort beskrivning i samma stil som `kurs.json` (t.ex. "Flöde genom kon (Gauss sats)").
- `svarighet`: se fas 5.
- `kopia`: `{ "av": "<id>", "not_md": "Samma uppgift som …" }`, eller omvänt `kopierad_till: [...]`.
- `figurer[].rekonstruktion`: strukturerad figurbeskrivning, se fas 4b.

### Exportformat (efter de befintliga sidorna)

- `build.py` i projektroten validerar hela `databas/` och skriver `dist/uppgiftsbank.js` (`// Genererad av build.py. Redigera inte för hand.` + `window.UPPGIFTSBANK = {…};`). Samma mönster som `tentor/sida/build.py`: om valideringen hittar fel skrivs ingen fil och skriptet avslutas med felkod 1.
- Dessutom `dist/uppgiftsbank.json` med samma innehåll, för andra verktyg.
- Toppnivå i samma anda som M0067M-bankens (`tentor`, `uppgifter`, `typer`, `profil` …): `kategorier`, `tillfallen`, `uppgifter` (objekt nycklat på id), `taxonomi`, `avvikelser`, `likheter`, `dokumentation`, `meta` (version, byggdatum, antal per kategori), och ett färdigt index **`perKapitel`**: kapitel-id → `{huvud: [uppgifts-id], ocksa: [uppgifts-id]}`.
- Texterna ska gå att rendera med M0067M-sidans `js/text.js` (markdown-light + KaTeX). En kontroll i fas 6 kör all LaTeX genom KaTeX (Node finns: v24) och listar varje formel som inte går att rendera.

### Utkast: tillfällespost

`id`, `kategori`, `kurs`, `datum`, `namn`, examinator/jourhavande (ordagrant från försättsblad), `antal_uppgifter`, `totalpoang`, poäng per uppgift, betygsgränser, skrivtid, hjälpmedel, källdokument (alla kopior), lösningsdokument och typ, ordnad lista av uppgifts-id:n, anmärkningar (t.ex. datumfrågan 2025-08-28/20), och för AI-tentor: vilken riktig tenta den följer och syftet.

---

## Fas 0 – Förberedelse

1. Kopiera hela källmappen till `kallmaterial/`. Skapa `kallmaterial/checksums.sha256` och verifiera att kopian är bitidentisk med källan.
2. Sätt upp Python-miljön: `py` (3.14) har redan sympy 1.14, scipy och numpy. Installera `pyyaml` och `jsonschema`. Skriv ned versioner i `PROGRESS.md`.
3. Skapa `PROGRESS.md` och mappstrukturen.

**Klart när:** checksummorna stämmer och miljön kan köra ett av de befintliga verifieringsskripten.

## Fas 1 – Inventering (det du bad om först)

**Mål:** `INVENTERING.md` – en fullständig, kontrollerad lista över vilka uppgifter som faktiskt finns.

1. Räkna uppgifter **oberoende på tre sätt** och stäm av dem mot varandra:
   - uppgiftsfilerna i `uppgifter/`
   - uppgiftsrubrikerna i de konverterade tentorna/seminarierna (`tentor optimerade/`, `Övningar optimerade/`)
   - antalen i den tidigare `INVENTERING.md` / `_INDEX.md`
   - för AI-tentorna: rubrikerna i `tenta_X.md`, `losning_X.md` och tabellerna i `motivering.md`

   Varje skillnad förklaras eller blir en öppen fråga.
2. En tabell med **en rad per uppgift** (172 rader): id, kategori, tillfälle, nr, poäng, deluppgifter (antal och bokstäver), figur ja/nej, lösning (officiell/endast svar/saknas/AI), lösningens form, verifieringsstatus, avvikelse, källfiler.
3. Sammanställning per kategori och per tillfälle, plus listan över specialfall ovan, bekräftad eller rättad.
4. Uppgifter som finns i källorna men saknar uppgiftsfil (t.ex. M0072M-alternativet) listas separat.

**STOPP.** Jonatan godkänner inventeringen innan schemat låses. Fel här fortplantar sig i allt annat.

## Fas 2 – Schema och taxonomi

1. Skriv JSON Schema för alla entiteter (uppgift, tillfälle, dokument, kategori, person, knep, uppgiftstyp, moment, svarsform, avvikelse, likhet).
2. Bygg taxonomifilerna ur befintligt material: 24 uppgiftstyper, 9 kursplanmoment, 39 knep (`analys/knepkatalog.md`), och en normaliserad lista över svarsformer med en mappning från alla ~70 fritextvärden (mappningen sparas, så att inget tappas).
3. Skriv **en exempelpost per kategori för hand** (fyra uppgifter: en Strömberg med deluppgifter och fel i originalet – M0068M_2026-05-29_u4, en M0055M med bara svar, en seminarieuppgift, en AI-uppgift) och validera dem mot schemat.
4. Skriv `README.md` om datamodellen: fälten, vad som är `kalla`/`harledd`/`bedomning`, och hur man lägger till en ny tenta.

**STOPP.** Jonatan godkänner schemat och exempelposterna.

## Fas 3 – Automatisk import

> **Genomfört 2026-12-18** som ett skript, `verktyg/importera.py`, i stället för tre. Handarbete i fas 4–5 görs i `databas/manuellt/<id>.json`, som importen lägger ovanpå, så att en omimport aldrig tappar manuellt arbete (se README.md).

1. `verktyg/importera_uppgifter.py`: läser de 154 uppgiftsfilerna (YAML + de fyra avsnitten) och skriver en JSON-post per uppgift. All text kopieras maskinellt. Fält som kräver manuellt arbete (deluppgifter, svar per del, titel) lämnas tomma och markeras `att_gora`.
2. `verktyg/importera_ai.py`: delar `tenta_X.md` och `losning_X.md` per uppgift, kopplar raderna i `motivering.md` (mall, belägg, knep, svar, avvikande) och snabbsvarstabellen, och skapar 18 poster.
3. `verktyg/importera_ovrigt.py`: tillfällen, dokument, personer, avvikelser, konverteringsfel, likheter, bokkopplingar, dokumentationstexter.
4. `verktyg/kontrollera_ordagrant.py`: bevisar att varje textfält i databasen är **identiskt** med källfilen (byte för byte efter definierad normalisering av radslut), och att uppgiftstexten i uppgiftsfilen återfinns i motsvarande konverterade tenta.
5. Validera allt mot schemat.

**Klart när:** 173 poster finns (172 + M0072M), alla validerar, ordagrant-kontrollen går igenom utan undantag.

## Fas 4 – Manuell berikning, en uppgift i taget

Det här är den största fasen. Pilot först: de 6 uppgifterna i M0068M 2026-05-29 och 7 i M0055M 2026-03-12. **STOPP** efter piloten, sedan resten utan stopp.

För varje uppgift:

1. **Dela upp i deluppgifter** med text och poäng. Uppdelningen görs med skript där mönstret är entydigt, annars för hand. Kontroll: ingress + alla deluppgifter = hela `text_md` (ingen text tappas eller dubbleras), och deluppgifternas poäng summerar till uppgiftens poäng.
2. **Bryt ut svaret per deluppgift**: `officiellt_md` ordagrant ur lösningen, `korrekt_md` (= det officiella om verifieringen stämmer, annars det omräknade med AV-hänvisning), och `omraknat` som maskinläsbart uttryck.
3. **Seminarierna (52):** svaret står bara inuti lösningstexten – bryt ut det och ange var i lösningen det står.
4. **Figurer:** flytta figurbeskrivningarna till `figurer[]` med källa och sida (detaljeringen görs i 4b).
5. **Titel och `kort`:** kort beskrivande titel (märkt som härledd).
6. **Kapitel:** se 4c.
7. **Normalisera** `svarsform` och kontrollera att typer, knep och moment finns i taxonomin.
8. **Kopior:** fyll `kopia`/`kopierad_till` och en synlig mening om kopieringen i båda posterna.
9. Bocka av i `PROGRESS.md`.

### 4b. Figurer som går att återskapa

Varje figur (i uppgiften **och** handritade figurer i lösningen) beskrivs på nytt, **direkt mot pdf-sidan som bild** (150 dpi, detaljer 250 dpi), inte bara utifrån den befintliga textbeskrivningen. Två lager:

1. `beskrivning_md`: den löpande beskrivningen som sidan visar i `[Figur: …]`-raden.
2. `rekonstruktion`: strukturerade fält, så att figuren kan ritas upp igen (t.ex. som SVG senare):
   - `typ`: `2d` | `3d` | `foto` | `nivakurvor` | `skiss`
   - `koordinatsystem`: axlar, axelnamn, skalstreck och siffror som syns, ungefärliga intervall, för 3D vilken vy (vilken axel pekar mot betraktaren)
   - `objekt[]`: varje kurva, yta, område, punkt, vektor och pil, med **exakt** ekvation eller koordinater när de står i figuren eller i uppgiftstexten, annars ungefärliga och märkta `ungefarlig`
   - `stil`: skuggning, streckat/heldraget, färger (bara om de finns i originalet), pilspetsar och **orientering**
   - `etiketter[]`: all text i figuren, ordagrant, med placering
   - `syns_i_figuren` och `harlett` hålls isär: det som bara följer av texten eller räkningen märks som härlett (känd felkälla: KF-4, en påhittad orientering)
   - `osakert`: det som inte går att avgöra från bilden
3. Kontroll: en andra, separat jämförelse mot bilden fält för fält. Figurer där orientering, gränser eller skärningar avgör svaret markeras `kritisk` och kontrolleras två gånger.

Antal enligt fas 1: 52 figurer i uppgiftstexter och 54 handritade figurer i lösningar (38 uppgifter).

### 4c. Kapitel (beslut 9)

Varje uppgift får `klassificering.kapitel`: en lista med `{id, roll, delar, motivering}`.

- **`id`** är ett Adams-avsnitt i `taxonomi/kapitel.json`. Det har samma id:n som kursverktygets `kurs.json`. Avsnitt som inte finns i kursverktyget, t.ex. 15.7, får `i_kursverktyget: false`.
- **`roll`**: **exakt ett `huvud`** per uppgift (det avsnitt vars metod är kärnan i uppgiften) och noll eller flera `ocksa` (avsnitt vars metod faktiskt måste användas). Förkunskaper som envariabelintegration räknas inte.
- **`delar`**: vilka deluppgifter kapitlet gäller. En tom lista betyder hela uppgiften. Varje deluppgift ska täckas av minst ett kapitel.
- **`motivering`**: en mening om vad i uppgiften eller lösningen som hör till avsnittet.

**Hur kapitlen bestäms**, per uppgift:
1. Utgå från vad lösningen faktiskt gör (officiell lösning och verifieringsskript).
2. Stäm av mot avsnittets innehåll i `Boken.md` (rubriker och exempel, aldrig hela filen).
3. Jämför med förra analysens `adams`-fält och `analys/bokkopplingar.md`.
4. För Thomas uppgifter: jämför med `tentor[].uppgifter[].kapitel` i kursverktygets `kurs.json`. Det värdet sparas ordagrant i `kapitel_kursverktyget` (läses, ändras aldrig).
5. Varje skillnad mot `kurs.json` listas i `KAPITEL_JAMFORELSE.md`. Jonatan avgör, och beslutet loggas. `kurs.json` ändras inte av det här projektet.

**Kontroll:**
- exakt ett huvudkapitel per uppgift, med undantag för M0072M-essäfrågan, som inte hör till något Adams-kapitel
- alla id:n finns
- varje deluppgift är täckt
- en genererad tabell kapitel × kategori (antal uppgifter), så att fördelningen kan granskas. Ett kapitel som saknar uppgifter, eller ett med misstänkt många, granskas.

## Fas 5 – Relativ svårighetsgrad

En **bedömning**, märkt så, men gjord så att den går att granska och upprepa. Den ska ange var en uppgift ligger **jämfört med Thomas tentauppgifter**, inte hur svår den är i allmänhet.

1. **Kriterier** som bedöms per uppgift (0–2 vardera), med en kort motivering:
   - antal moment eller steg som måste kedjas
   - räknemängd (algebra, integrationssteg, fall)
   - insikt som krävs (knep, val av metod, att sluta ytan eller kurvan, symmetri)
   - fällor (orientering, glömd rand, fel parametervärde, singulär punkt)
   - ovanlighet jämfört med kursens standarduppgifter
   - för deluppgifter: svårigheten per del
2. **Ankare:** de 18 uppgifterna från Thomas tentor bedöms först och **rangordnas inbördes**. De bildar skalan: nivå 1–5, där 3 = en typisk Strömberg-uppgift.
   **STOPP:** Jonatan granskar ankarrangordningen innan resten bedöms. Han har själv känsla för vilka som var svåra.
3. **Övriga uppgifter** (M0055M, seminarier, AI, M0072M) jämförs med **namngivna ankare**, helst av samma uppgiftstyp: "lättare än M0068M_2026-08-27_u2, ungefär som M0068M_2026-05-29_u1".
4. **Fält:** `svarighet = { niva (1–5), percentil_mot_stromberg, jamfort_med: [ankar-id], kriterier: {…}, motivering_md, sakerhet, bedomd_av, datum }`. Seminarieuppgifter utan poäng bedöms likadant. Poängen i en tenta används som en signal bland andra, inte som facit.
5. **Konsistenskontroll:** uppgifter med samma mall (se `analys/inbordes-likheter.md`) ska ha rimligt lika nivåer, och fördelningen per kategori redovisas, t.ex. "AI-tentorna ligger i snitt på 3,2 mot Strömbergs 3,0". Avvikelser motiveras eller rättas.

## Fas 6 – Korrekthetskontroll (det viktigaste)

Flera **oberoende** kontroller, så att ett enskilt fel inte kan slinka igenom:

1. **Strukturkontroller (automatiska):** schemavalidering, unika id:n, att alla referenser (tillfälle, knep, typ, avvikelse, dokument, likhet) pekar på något som finns, poängsummor (deluppgifter → uppgift → tenta = 30 för Strömberg/AI), att varje tillfälle har exakt sina uppgifter, inga tomma `att_gora`-fält kvar, inga styrtecken.
2. **Ordagrant-kontrollen** från fas 3 körs igen på den berikade databasen (inklusive att deluppgifterna sätts ihop till originaltexten).
3. **Kör om alla 154 verifieringsskript + 3 AI-kontrollskript** i den nya miljön och spara utdata. Jämför **automatiskt** skriptens resultat med `svar[].omraknat` (numeriskt med sympy där det går). Varje skillnad utreds.
4. **Avvikelsekontroll:** de 4 kända felen (AV-1, AV-15, AV-17, AV-19) ska ha `status: avviker`, rätt `korrekt_md` och hänvisning. Inga andra uppgifter får ha `korrekt_md` ≠ officiellt utan förklaring.
5. **Visuell stickprovskontroll mot pdf:** rendera pdf-sidorna och jämför med databasposten (uppgift, poäng, svar):
   - **alla** 18 Strömberg-uppgifter och **alla** 18 AI-uppgifter (mot deras .md/.pdf)
   - alla uppgifter med avvikelse, figur med orientering, eller handskriven lösning med `[Anm. vid konvertering]`
   - ett slumpmässigt urval (minst 20 %) av resterande M0055M- och seminarieuppgifter.
   Hittas ett systematiskt fel i urvalet utökas kontrollen till hela den kategorin.
6. **Andra granskning** av utbrutna svar per deluppgift: läs om varje `korrekt_md` mot lösningstexten i en separat genomgång, utan att titta på den första genomgångens anteckningar.
7. **KaTeX-kontroll:** all LaTeX i databasen renderas med KaTeX (samma version som i `tentor/sida/vendor/katex`) via Node. Varje formel som inte går att rendera rättas i *visningen* eller listas. Originaltexten ändras inte.
8. **Figurkontroll:** de figurer som markerats `kritisk` jämförs en tredje gång mot pdf:en.
9. **Kapitelkontroll:** varje uppgifts kapitel läses om mot lösningen i en separat genomgång. Skillnaderna mot `kurs.json` ska vara avgjorda av Jonatan.
10. Resultatet skrivs i `KONTROLLRAPPORT.md`: vad som kontrollerats, hur, antal fel funna och rättade, och vad som återstår.

**STOPP.**

## Fas 7 – Export och dokumentation

1. `build.py`: validerar och skriver `dist/uppgiftsbank.js` och `dist/uppgiftsbank.json` (se Exportformat). Bygget avbryts om någon kontroll i fas 6 fallerar.
2. Färdigställ `README.md`: datamodell, hur man lägger till en tenta/AI-tenta, hur man kör kontrollerna.
3. Ett minimalt testskript (i scratchpad, inte i projektet) som laddar `uppgiftsbank.js` i Node och gör några typiska frågor: alla Gauss-uppgifter, en slumpad tenta, uppgifter till kapitel 15.5, och uppgifter av svårighet 4–5. Det visar att datamodellen är användbar innan hemsidan byggs.

---

## Öppna frågor

Frågorna 1–8 från första versionen är besvarade (se Beslut). Nya frågor förs i `PROGRESS.md`.
