# Uppgiftsdatabas – M0068M Flervariabelanalys

En verifierad databas över alla tentauppgifter, seminarieuppgifter och AI-genererade övningsuppgifter med lösningar. Den är byggd för att en tentaövningssida ska kunna läsa den, på samma sätt som M0067M-tentasidan och kursverktyget: `build.py` validerar och skriver en `.js`-fil med `window.UPPGIFTSBANK = {…}`.

Arbetet styrs av [plan.md](plan.md). Läget står i [PROGRESS.md](PROGRESS.md), och vad som finns står i [INVENTERING.md](INVENTERING.md).

## Mappar

| Mapp/fil | Innehåll | Ändras? |
|---|---|---|
| `kallmaterial/` | Bitidentisk kopia av `Desktop/tentaanalys-M0068M` (pdf:er, kontrollerade .md-konverteringar, förra projektets uppgiftsfiler och analyser). `checksums.sha256` bevisar att den är orörd. | **Aldrig** |
| `databas/` | Databasen: JSON-filer, en per sak | Se nedan |
| `databas/uppgifter/`, `tillfallen/`, `relationer/`, `dokumentation/` | **Genereras** av `verktyg/importera.py` ur `kallmaterial/` + `databas/manuellt/` | **Aldrig för hand**: skrivs över vid varje import |
| `databas/manuellt/<id>.json` | **Handarbete** (fas 4–5): titel, kort, svar, kapitel, figurrekonstruktioner, svårighetsgrad … | Ja, det är här manuellt arbete görs |
| `databas/schema/` | JSON Schema (kontraktet) | Vid behov |
| `verifiering/` | Kopior av verifieringsskripten (ett per uppgift, `ai/` för AI-tentorna) | Nej |
| `verktyg/` | Python-skript: inventering, taxonomi, import, validering | Ja |
| `dist/` | Genererat av `build.py`. Redigeras aldrig för hand. | – |

## Datamodell

```
databas/
  kategorier.json          4 kategorier: stromberg, m0055m, problemseminarium, ai-genererad
  personer.json            stromberg, fabricius, m0055m-forfattare, okand, ai
  dokument.json            alla källfiler med sha256, typ, ursprung, sidantal, kopia_av
  taxonomi/
    uppgiftstyper.json     24 kontrollerade typer
    kursplanmoment.json    kursplanens 9 moment, ordagrant
    knep.json              39 knep, ordagrant ur förra knepkatalogen
    svarsformer.json       28 grundformer + mappning från förra projektets 68 fritextvärden
    kapitel.json           Adams-avsnitt (id som i kursverktygets kurs.json)
  tillfallen/<id>.json     en tenta / ett seminarium / en AI-tenta
  uppgifter/<id>.json      en uppgift (med deluppgifter)
  relationer/              avvikelser (AV-n), konverteringsfel (KF-n), likheter
  dokumentation/           längre texter: AI-motivering, examinatorprofil, knepkatalog …
```

### Id:n

| Kategori | Uppgift | Tillfälle |
|---|---|---|
| Strömberg | `M0068M_2026-05-29_u4` | `M0068M_2026-05-29` |
| M0072M-alternativet | `M0072M_2026-05-29_u6` | `M0068M_2026-05-29` (som `alternativa_uppgifter`) |
| M0055M | `M0055M_2024-03-14_u2` | `M0055M_2024-03-14` |
| Seminarium | `M0068M_seminarie_PS4_u5` | `M0068M_seminarie_PS4` |
| AI | `AI_A_u5` | `AI_A` |

### Tre sorters fält

Varje fält i schemat har annoteringen `x-ursprung`:

- **`kalla`**: står i originalet och är kopierat **ordagrant** med skript. Det gäller t.ex. `uppgift.text_md`, `losning.text_md` och `svar[].officiellt_md`. Fel i originalet finns kvar här.
- **`harledd`**: utbrutet eller räknat ur källan, t.ex. deluppgifterna, `svar[].korrekt_md`, titlar och figurbeskrivningar.
- **`bedomning`**: en egen slutsats, t.ex. uppgiftstyper, knep, kapitel, författare (med `sakerhet`) och svårighetsgrad.

### En uppgift

Fullständig definition i [databas/schema/uppgift.schema.json](databas/schema/uppgift.schema.json). De viktigaste delarna:

| Fält | Innehåll |
|---|---|
| `uppgift.text_md` | Hela uppgiften ordagrant. Kanonisk. |
| `uppgift.ingress_md`, `deluppgifter[]`, `avslutning_md` | Samma text uppdelad. `ingress + "\n" + (markor + text)… [+ "\n" + avslutning]` ger exakt `text_md` (valideras). |
| `figurer[]` | Varje figur i uppgift och lösning. `ankare` = figurraden ordagrant, `rekonstruktion` = strukturerad beskrivning som går att rita om (fas 4b). `ankare: null` = figuren finns i pdf:en men saknas i konverteringen (PS1 u1, u2, u5); den har då källsida och färdig beskrivning, och sidan visar den efter texten. |
| `losning` | `typ` (officiell / endast-svar / svar-och-skisser / ai-genererad / saknas), `form`, `text_md` ordagrant. |
| `svar[]` | Ett per deluppgift (eller ett med `del: null`). Se nedan. |
| `verifiering` | Skript och metod för den självständiga omräkningen. |
| `klassificering` | `uppgiftstyper`, `kursplanmoment`, `knep` och `kapitel` (se Kapitel nedan). För Thomas uppgifter också `kapitel_kursverktyget`, ordagrant ur kursverktygets `kurs.json`. |
| `kopia` | Satt på båda sidor om uppgiften är en kopia. Nämns synligt i `anmarkningar` (beslut 6). |
| `svarighet` | Relativ nivå 1–5 förankrad i Thomas tentauppgifter, med namngivna jämförelseuppgifter (fas 5). |
| `ai` | Bara för AI-uppgifter: vilka verkliga uppgifter motiveringen hänvisar till (`belagg`), om den är tentans "avvikande" uppgift, motivering och ändringslogg ordagrant. |
| `anmarkningar` | Det sidan ska kunna visa (`synlig: true`) eller som bara är internt. |
| `proveniens` | Källfilerna med sha256. |
| `att_gora` | Fält som inte är klara. Måste vara tom innan export. |

### Kapitel

Varje uppgift hör till ett eller flera Adams-avsnitt (beslut 9):

```json
"kapitel": [
  { "id": "15.5", "roll": "huvud", "delar": [],    "motivering": "Volym och massa som trippelintegraler …" },
  { "id": "15.6", "roll": "ocksa", "delar": [],    "motivering": "Cylindriska koordinater …" },
  { "id": "15.7", "roll": "ocksa", "delar": ["b"], "motivering": "Massa ur densitet …" }
]
```

- **Exakt ett huvudkapitel** per uppgift. Undantaget är M0072M-essäfrågan, som inte hör till något kapitel.
- **`delar`**: vilka deluppgifter kapitlet gäller. En tom lista betyder hela uppgiften. Varje deluppgift måste täckas.
- **Id:n som i kursverktyget.** Kapitel-id:n är desamma som i kursverktygets `kurs.json`, så sidorna kan kopplas ihop. Exporten får ett färdigt index `perKapitel`.
- **Skillnader mot kursverktyget:** där kapitlen skiljer sig från `kapitel_kursverktyget` listas skillnaden i `KAPITEL_JAMFORELSE.md`.
- **Praxis (beslut 2026-12-19):** huvudkapitlet är metoden i lösningen, också när kurs.json säger annat. Ett också-kapitel kräver att metoden syns i källan. z innerst och sedan polärt i en trippelintegral ger 15.6, och ett 2D-variabelbyte med jacobian ger 15.4. En plan parameterkurva ger 8.2. Symmetriargument ger inget eget kapitel.

### Svaren

| `status` | Betyder | `korrekt_md` (det sidan visar som facit) |
|---|---|---|
| `stammer` | Det officiella svaret stämmer med den självständiga omräkningen | samma som det officiella |
| `avviker` | Det officiella svaret är **fel** (anges med AV-nummer) | det omräknade svaret |
| `endast-omraknat` | Officiellt svar saknas (M0055M 2026-01-13) | det omräknade, märkt "ingen officiell lösning" |
| `ej-verifierbar` | Essä, bevis, "rita" | beskrivning |

`officiellt_md` måste stå **ordagrant** i lösningstexten (valideras). `maskinlasbart` är ett sympy-uttryck som används för att jämföra svaret automatiskt med verifieringsskriptens utdata.

## Två lager: genererat och manuellt

`py verktyg/importera.py` bygger varje post i två steg:

1. **Ur källorna.** Text, poäng, deluppgifter, figurrader, lösningar, metadata ur förra analysen, kopior, likheter, AV-anmärkningar, kursverktygets kapitel och `kort` för Thomas uppgifter.
2. **Ovanpå det** läggs `databas/manuellt/<id>.json` om filen finns. Bara vissa fält är tillåtna där: `titel`, `kort`, `svar`, `klassificering`, `figurer` (per figur-id), `svarighet`, `bok`, `verifiering`, `anmarkningar`, `osakert`, `relationer`, och delpoäng i `uppgift`. Text kan aldrig ändras manuellt.

`att_gora` räknas fram av importen ur vad som fortfarande saknas, och valideringen räknar om det. Importen kan alltså köras om när som helst utan att handarbete går förlorat.

## Export

```
py build.py            # kör kontrollerna, bygger dist/uppgiftsbank.js och .json (ungefär 15 s)
py build.py --snabb    # utan jamfor6.py, för utveckling
```

Bygget skriver inga filer om någon kontroll fallerar (`validera.py`, `fas6/struktur.py`, `avvikelser.py`, `utdrag.py`, `sammanstall.py`, `jamfor6.py`) eller om KaTeX inte kan visa all text i exporten.

`dist/uppgiftsbank.js` innehåller `window.UPPGIFTSBANK = {…}` och fungerar via `file://`. `dist/uppgiftsbank.json` har samma innehåll. Toppnivå:

| Nyckel | Innehåll |
|---|---|
| `meta` | namn, byggdatum, antal per kategori, listan över visningsrättelser |
| `kategorier`, `personer` | i visningsordning |
| `tillfallen` | objekt nycklat på id (`uppgifter`, `alternativa_uppgifter`, betygsgränser …) |
| `uppgifter` | objekt nycklat på id, ordnat efter kategori, tillfälle och nummer. Samma fält som `databas/uppgifter/` |
| `taxonomi` | `kapitel`, `uppgiftstyper`, `kursplanmoment`, `knep`, `svarsformer` |
| `perKapitel` | kapitel-id → `{huvud: [id], ocksa: [id]}`, alla kapitel med (även tomma) |
| `avvikelser`, `konverteringsfel`, `likheter`, `dokument` | relationerna och källförteckningen |
| `dokumentation` | de längre analystexterna; `text_markdown` är fullständig Markdown (tabeller), inte markdown-light |

**Visa text:** alla `*_md`-fält är markdown-light för `text.js`. Om ett fält har en granne `*_visning_md` ska sidan visa den i stället. Det gäller 9 fält där originalet inte går att visa rätt (fetstil som börjar i deluppgiftsmarkören, ett gammalt backslash-fel). Originalfältet är orört. Facit är `svar[].korrekt_md`; `status: avviker` betyder att originalets svar är fel, och då finns en synlig anmärkning med AV-nummer.

## Kontroller

```
py verktyg/validera.py            # full kontroll (inför export)
py verktyg/validera.py --delvis   # under uppbyggnad: saknade referenser = varningar
py verktyg/importera.py           # bygg om databasen ur kallmaterial/ + databas/manuellt/
py verktyg/test_validera.py       # mutationstest: 27 avsiktliga fel ska alla fångas
py verktyg/fas6/rapport.py        # kör allt och skriver KONTROLLRAPPORT.md (några minuter)
```

`validera.py` kontrollerar, utöver JSON Schema:

- att text i uppgift, lösning, analys och verifiering är **ordagrann** mot förra projektets uppgiftsfil, **och** att uppgifts- och lösningstexten finns ordagrant i den kontrollerade konverteringen av originalet
- att deluppgifterna sätts ihop till uppgiftstexten
- att delpoängen summerar till uppgiftens poäng, och uppgifterna till tentans
- att varje officiellt svar står ordagrant i lösningen
- att `avviker` alltid har AV-nummer
- att varje figurrad har en figurpost, och att en figur utan figurrad (`ankare: null`) har källsida och beskrivning
- att varje uppgift har exakt ett huvudkapitel, att varje deluppgift har kapitel och att Thomas uppgifter har `kapitel_kursverktyget`
- att alla id:n (taxonomi, dokument, personer, tillfällen, relationer) finns
- att kopior är markerade åt båda håll och syns
- att AI-motiveringen är ordagrann
- att verifieringsskripten finns och att källfilernas sha256 stämmer
- att inga styrtecken förekommer (t.ex. `\f` i stället för backslash i `\frac`)

## Kända egenheter i källorna

- **Frontmattern i `kallmaterial/uppgifter/*.md` är inte giltig YAML.** `"$\nabla f$"` skulle med en vanlig YAML-läsare bli radbrytning + "abla". Läs den bara med `verktyg/kalla.py: frontmatter()`.
- **Fem analysavsnitt** (förra projektets bedömningstext) har artefakten `\"`. Den ersätts med `"` vid import och loggas.
- **Fältet `poang`** i förra projektets filer har tre format (`5`, `5 (2, 3)`, `5 (a: 2, b: 3)`).

## Lägga till en ny tenta

1. Lägg pdf:en och en kontrollerad .md-konvertering i en ny källmapp, aldrig i `kallmaterial/`. Lägg till dem i `dokument.json`.
2. Skapa `databas/tillfallen/<id>.json` och en `databas/uppgifter/<id>.json` per uppgift. Texten klipps ut med `verktyg/kalla.py`.
3. Skriv ett verifieringsskript per uppgift i `verifiering/`.
4. Kör `py verktyg/validera.py` och sedan `py build.py`.

## Webbversion (GitHub Pages)

Sidan i `sida/` hämtar data från `../dist/` och originalfilerna från `../kallmaterial/`. Det fungerar lokalt men inte på GitHub Pages, som bara serverar en mapp. `bygg_webb.py` bygger därför en självbärande kopia i `docs/`:

```
py build.py        # bara om databasen ändrats
py bygg_webb.py    # bygger docs/ och kontrollerar att inga sökvägar pekar ut ur mappen
```

- `docs/` genereras. Redigera aldrig där, utan i `sida/`, och kör skriptet igen.
- Följer med: sidan, `dist/`-filerna (i `docs/data/`) och originalfilerna som banken länkar till (i `docs/kallmaterial/`). Följer inte med: AI-anteckningar, tester, PROGRESS och ritskript.
- Rotmappen `kallmaterial/` är undantagen i `.gitignore`, eftersom filerna sidan behöver redan ligger i `docs/`.
- På GitHub: Settings → Pages → Build and deployment → Source: *Deploy from a branch*, Branch: `main`, mapp `/docs`.
- Framsteg sparas i webbläsaren per adress. Det du markerat lokalt (`file://`) syns inte på github.io: flytta det med Inställningar → Ladda ner / Läs in.
- GoatCounter (jonis4.goatcounter.com) läggs in i docs/ av bygg_webb.py (`GOATCOUNTER_KOD`). Varje vy räknas som en egen sida (`#/schema`, `#/uppgift/<id>`); den lokala sidan räknas aldrig.
