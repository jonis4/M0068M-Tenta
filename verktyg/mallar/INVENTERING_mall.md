# INVENTERING – fas 1

Skapad 2026-12-18. Genererad av `verktyg/inventering.py` + `verktyg/inventering_tabeller.py` ur `kallmaterial/` (bitidentisk kopia av `C:\Users\jonat\Desktop\tentaanalys-M0068M`, 441 filer, se `kallmaterial/checksums.sha256`). Tabellerna är skriptgenererade. Texten runt dem är skriven för hand.

## 1. Resultat i korthet

{{SAMMANFATTNING}}

Tabellen räknas fram ur tabellen i avsnitt 5 av `verktyg/inventering_tabeller.py`. Ingen siffra är inskriven för hand. M0072M-alternativet räknas under Strömberg.

**Alla oberoende räkningar stämmer överens.** Inga uppgifter saknas och inga är dubblerade.

## 2. Hur räkningen gjordes

| Räkning | Källa | Resultat |
|---|---|---|
| **A** | Uppgiftsfilerna `uppgifter/*.md` (frontmatter + avsnitt) | 154 filer, 21 tillfällen. Id = filnamn i alla 154. Alla har avsnitten Uppgift, Officiell lösning, Analys och Verifiering. |
| **B** | Uppgiftsrubrikerna i de konverterade tentorna och seminarierna (`tentor optimerade/`, `Övningar optimerade/`), bara uppgiftsdelen. För Strömbergs tentor båda kopiorna (klassrummet och LTU-arkivet). | Samma uppgiftsnummer som A i alla 24 källfiler. Poäng i rubrikerna = poäng i A. |
| **C** | Poängsekvenserna i `_INDEX.md` (M0055M) | Stämmer med A för alla 12 M0055M-tentor. |
| **D** | AI-tentorna: rubriker i `tenta_X.md`, rubriker i `losning_X.md`, rader i motiveringens tabeller och snabbsvarstabellerna | 3 × 6 uppgifter i alla fyra källor. Varje tenta summerar till 30 p. |
| **Ordagrant** | Finns uppgiftstexten i uppgiftsfilen ordagrant (efter blankstegsnormalisering) i den konverterade källfilen? | 154/154 i huvudkopian. I LTU-kopian skiljer bara aug u6 (stavfelet AV-6, se 4.3). |
| **Delpoäng** | Delpoäng i uppgiftstexten "(N p)" jämförda med uppgiftens poäng och med delpoängen i frontmattern | Stämmer för alla 73 uppgifter med deluppgifter. |
| **Kopior** | Textlikhet mellan alla 172 uppgifter parvis (difflib), utan figurbeskrivningar och anmärkningar. Alla par ≥ 0,75 lästa för hand. | 6 kopior (4.1). Övriga höga likheter är samma formuleringsmall med en annan funktion. |
| **AI-kontroll** | `genererade-tentor/verifiering/kontroll_A/B/C.py` körda | "Alla stämmer" för alla tre. Källkopian kontrollerad orörd efteråt. |

## 3. Tillfällen

{{TILLFALLEN}}

Betygsgränser: Strömberg (aug och okt enligt försättsbladet) 14–19 → 3, 20–24 → 4, 25–30 → 5. Maj har inget försättsblad i materialet. M0055M: 7 uppgifter, 30 p, digitala tentor. AI-tentorna använder Strömbergs försättsblad.

## 4. Specialfall – kontrollerade

### 4.1 Kopior (seminarium ← M0055M-tenta)

Bekräftade med textlikhet (utan figurbeskrivningar) och genom att läsa texterna. Alla går från M0055M-tentor till Fabricius seminarier. Inga kopior finns mellan Strömbergs tentor och någon annan källa.

| Seminarieuppgift | Original | Likhet | Hur lika |
|---|---|---|---|
| PS2 u2 | M0055M 2025-03-13 u2 | 1,00 | ordagrann (bara formatering: *ordning två* kursivt) |
| PS2 u4 | M0055M 2025-01-14 u3 | 1,00 | ordagrann |
| PS4 u5 | M0055M 2025-05-28 u6 | 0,92 | ordagrann; seminariet har "(se figur nedan)" och rubriken har kvar "(5 p)" |
| PS3b u5 | M0055M 2025-01-14 u5 | 0,84 | ordagrann utom en tillagd *Tips:*-rad |
| PS2 u3 | M0055M 2026-01-13 u2 | 0,78 | samma funktion $4xy - 2y^2 - x^4$; seminariet har ett tips om Hessianen |
| PS3a u2 | M0055M 2025-03-13 u4 | (läst) | samma område $\frac{4}{x+1} \le y \le 7 - 2x$ och samma fråga, omformulerad |

Resultatet stämmer med `analys/inbordes-likheter.md` avsnitt 1. Enligt beslut 6 blir båda egna poster, och kopieringen nämns i båda.

Obs: funktionen $\ln(x+y) + x^2 - y$ förekommer i **två** M0055M-tentor (2025-01-14 u3: kritiska punkter, 2025-03-13 u2: taylorpolynom). Det är olika frågor, alltså inga kopior.

**Höga likheter som inte är kopior:** flera par över 0,85 är samma mall med olika funktioner, t.ex. "Bestäm och klassificera samtliga kritiska punkter till $f(x,y) = \ldots$" (M0055M 2024-08-29 u2, 2024-01-09 u3, 2026-01-13 u2, 2025-01-14 u3). AI-uppgifterna har likhet 0,90–0,95 med Thomas uppgifter (t.ex. AI B6 ~ aug u6, AI A2 ~ okt u2). Det är avsiktligt: de följer hans mallar ordagrant men har nya funktioner, fält och områden (kontrollerat för de mest lika paren).

### 4.2 Fel i originalen (AV-1 – AV-23)

Alla 23 rader i `analys/avvikelser.md` har kopplats till uppgifter:

- **20** nämns redan i rätt uppgiftsfil.
- **3 nämns inte i uppgiftsfilen** och läggs till i databasen:
  - AV-6 → `M0068M_2026-08-27_u6` (stavfelet "rotionsparaboloid" i LTU-kopian)
  - AV-13 → `M0068M_seminarie_PS2_u3` och `_u10` (stavfel i lösningen)
- **AV-14** gäller fotnoter och referenser i PS4- och PS5-sammanfattningarna, alltså dokumentet och inte en uppgift. Den kopplas till dokumentet.
- **4 påverkar svaret** och har `verifiering: avviker`: AV-1 (maj u4b, $262\pi/5 \to 162\pi/5$), AV-15 (PS1 u12), AV-17 (PS2 u10), AV-19 (PS3a u8, $14/3 \to 49/6$). Inga andra uppgifter avviker.

### 4.3 Strömbergs två arkivkopior

Uppgiftsdelarna i klassrums- och LTU-kopiorna har jämförts rad för rad (utan figurbeskrivningar):

- **maj:** identiska.
- **aug:** en skillnad, "rotionsparaboloid" (LTU) / "rotationsparaboloid" (klassrummet) i u6a = AV-6.
- **okt:** identiska.

### 4.4 M0072M-alternativet till 2026-05-29 uppgift 6 (ny post)

Kontrollerat mot pdf:en (`tentor/2026-05-29 M0055M.pdf` s. 2, renderad som bild). Ordagrant:

> Om din kurskod är M0072M skall du istället lösa följande didaktiska uppgift för lärarutbildning:
>
> *Vilka svårigheter möter gymnasie- och universitetsstudenter när de konstruerar motiveringar och argument som involverar tredimensionella figurer och deras egenskaper?*

- Föreslaget id: `M0072M_2026-05-29_u6`. Den hör till tillfället M0068M 2026-05-29 som ett alternativ till u6 och räknas inte i tentans 30 p.
- Ingen lösning. Den kan inte verifieras (essäfråga). Författaren är okänd: den finns bara i LTU-arkivets kopia.
- **OSÄKER: poäng.** Tentasystemet anger "Totalpoäng: 10" för alla sex uppgifter, medan uppgifts-pdf:en anger 5 p per uppgift. M0072M-uppgiften har bara systemets "10".

### 4.5 Lösningar och svar

- **Saknas helt:** M0055M 2026-01-13 (7 uppgifter). Frontmattern säger `svar_officiellt: "saknas"` men `verifiering: stammer`, vilket är missvisande eftersom det inte finns något att jämföra med. I databasen blir statusen `endast-omraknat` och svaret visas märkt "ingen officiell lösning" (beslut 8).
- **Bara korta svar:** M0055M 2024-03-14 (7 uppgifter).
- **Svar och lösningsskisser (maskinskrivna):** M0055M 2024-10-23, 2025-03-13 och 2025-10-21 (21 uppgifter).
- **Seminarierna (52):** `svar_officiellt` är "se Officiell lösning". Svaren måste brytas ut ur lösningstexten i fas 4.

### 4.6 Övriga fynd

- **Frontmattern i uppgiftsfilerna är inte giltig YAML.** LaTeX inom dubbla citattecken, t.ex. `"$\nabla f$"`, skulle med en vanlig YAML-läsare tyst bli radbrytning + "abla". Importen använder därför en bokstavlig parser (`verktyg/inventering.py`, `frontmatter_och_kropp`) som inte tolkar escape-tecken. Formatet är enhetligt i alla 154 filer: en `nyckel: värde` per rad, inga kommentarer och inga citattecken inuti värden.
- **Fältet `poang` har tre format:** heltal (`5`), med delpoäng (`5 (2, 3)`) och med bokstäver (`5 (a: 2, b: 3)`, bara 2026-03-12). Seminarierna har `– (seminarieuppgift)`. Alla tolkas, och delpoängen stämmer med texten.
- **M0055M 2026-03-12 u6** har deluppgifterna a, b, b. Det är originalets numreringsfel (AV-4). Lösningen använder (c). Databasen ska ha a, b, c med en anmärkning.
- **Datumet 2025-08-28** (öppen fråga sedan förra projektet): klassrummet listar 2025-08-20, men filnamnet och lösningens sidhuvud säger 2025-08-28. Id:t behålls som 2025-08-28 med en anmärkning.
- **Rättelser av siffrorna i `plan.md`:** **73** uppgifter har deluppgifter (planen sa 50). **52** uppgifter har en figur i uppgiftstexten, och **38** uppgifter har handritade figurer i lösningen (54 figurer). Planens "53" var en grov räkning av figurmarkörer. Alltså finns ungefär **106 figurer** att beskriva i fas 4b, plus de som finns i M0055M-svarens skisser.
- **AI-tentorna har inga figurer.**

## 5. Alla uppgifter (en rad per uppgift)

Kolumner:
- **P**: poäng
- **Deluppgifter (poäng)**: bokstäver med delpoäng, enligt uppgiftstexten
- **Fig. uppg./lösn.**: antal figurer i uppgiften respektive lösningen
- **Lösning**: typ av officiell lösning
- **Verifiering**: enligt uppgiftsfilen (förra projektets fas 3), för AI enligt kontrollskriptet
- **AV**: fel i originalet
- **Kopia**: se 4.1

{{UPPGIFTER}}

## 6. Öppna frågor till Jonatan

1. **M0072M-uppgiften:** ok med id:t `M0072M_2026-05-29_u6`, och att den ligger under tillfället 2026-05-29 som "alternativ uppgift 6" med poäng `OSÄKER` (systemet säger 10, pdf:en 5 för de andra uppgifterna)?
2. **Svårighetsgrad för M0072M-uppgiften:** det är en essäfråga om didaktik, inte en matteuppgift, så den går inte att jämföra med Thomas uppgifter. Förslaget är att lämna svårighetsgraden tom med en motivering.
3. **AI-uppgifternas id:** förslaget är `AI_A_u1` … `AI_C_u6`. Ett annat namnschema?
