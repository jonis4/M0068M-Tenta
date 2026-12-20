# INVENTERING – fas 1

Skapad 2026-12-18. Genererad av `verktyg/inventering.py` + `verktyg/inventering_tabeller.py` ur `kallmaterial/` (bitidentisk kopia av `C:\Users\jonat\Desktop\tentaanalys-M0068M`, 441 filer, se `kallmaterial/checksums.sha256`). Tabellerna är skriptgenererade. Texten runt dem är skriven för hand.

## 1. Resultat i korthet

| Kategori | Tillfällen | Uppgifter | Med deluppgifter | Med figur i uppgiften | Med figur i lösningen | Lösningstyp (antal uppgifter) |
|---|---|---|---|---|---|---|
| **Strömberg** (Thomas tentor, M0068M) | 3 | 19 | 10 | 1 | 10 | handskriven: 12, maskinskriven: 6, saknas: 1 |
| **M0055M** ("den andra tentan") | 12 | 84 | 56 | 34 | 26 | endast svar: 7, handskriven: 49, saknas: 7, svar + skisser: 21 |
| **Problemseminarium** (Fabricius) | 6 | 52 | 7 | 17 | 2 | maskinskriven: 52 |
| **AI-genererad** (tenta A, B, C) | 3 | 18 | 11 | 0 | 0 | AI-lösningsförslag: 18 |
| **Summa** | **24** | **173** | **84** | **52** | **38** | |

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

| Tillfälle | Kategori | Uppg. | Poäng per uppgift | Summa | Lösning | Frågekälla (konverterad) |
|---|---|---|---|---|---|---|
| M0068M_2026-05-29 | Strömberg | 6 | 5-5-5-5-5-5 | 30 | handskriven | `M0068M_maj_26.md` + `2026-05-29 M0055M.md` |
| M0068M_2026-08-27 | Strömberg | 6 | 5-5-5-5-5-5 | 30 | handskriven | `M0068M_tenta.md` + `M0055M.md` |
| M0068M_2026-10-20 | Strömberg | 6 | 5-5-5-5-5-5 | 30 | maskinskriven | `M0068M_tenta-1.md` + `M0055M_okt_26.md` |
| M0055M_2024-01-09 | M0055M | 7 | 3-5-4-5-3-5-5 | 30 | handskriven | `tenta240109_losn.md` |
| M0055M_2024-03-14 | M0055M | 7 | 3-4-5-5-3-5-5 | 30 | endast svar | `tenta240314_svar.md` |
| M0055M_2024-05-28 | M0055M | 7 | 4-3-3-6-5-4-5 | 30 | handskriven | `tenta240528_losn.md` |
| M0055M_2024-08-29 | M0055M | 7 | 3-4-4-4-5-5-5 | 30 | handskriven | `tenta240829_losn.md` |
| M0055M_2024-10-23 | M0055M | 7 | 3-3-5-5-4-5-5 | 30 | svar + skisser | `tenta241023_svar.md` |
| M0055M_2025-01-14 | M0055M | 7 | 3-3-4-5-5-5-5 | 30 | handskriven | `tenta250114_losn.md` |
| M0055M_2025-03-13 | M0055M | 7 | 3-3-5-4-5-5-5 | 30 | svar + skisser | `tenta250313_svar.md` |
| M0055M_2025-05-28 | M0055M | 7 | 3-4-3-5-5-5-5 | 30 | handskriven | `tenta250528_losn.md` |
| M0055M_2025-08-28 | M0055M | 7 | 3-4-3-5-5-5-5 | 30 | handskriven | `tenta250828_losn.md` |
| M0055M_2025-10-21 | M0055M | 7 | 3-4-3-5-5-5-5 | 30 | svar + skisser | `tenta251021_svar.md` |
| M0055M_2026-01-13 | M0055M | 7 | 3-3-4-5-5-5-5 | 30 | saknas | `M0055M 260113.md` |
| M0055M_2026-03-12 | M0055M | 7 | 3-3-4-5-5-5-5 | 30 | handskriven | `tenta260312_losn.md` |
| M0068M_seminarie_PS1 | Seminarium | 12 | – | – | maskinskriven | `PS1.md` |
| M0068M_seminarie_PS2 | Seminarium | 12 | – | – | maskinskriven | `PS2.md` |
| M0068M_seminarie_PS3a | Seminarium | 8 | – | – | maskinskriven | `PS3a.md` |
| M0068M_seminarie_PS3b | Seminarium | 6 | – | – | maskinskriven | `PS3b.md` |
| M0068M_seminarie_PS4 | Seminarium | 6 | – | – | maskinskriven | `PS4.md` |
| M0068M_seminarie_PS5 | Seminarium | 8 | – | – | maskinskriven | `PS5.md` |
| AI_A | AI-genererad | 6 | 5-5-5-5-5-5 | 30 | AI-lösningsförslag | `tenta_A.md` |
| AI_B | AI-genererad | 6 | 5-5-5-5-5-5 | 30 | AI-lösningsförslag | `tenta_B.md` |
| AI_C | AI-genererad | 6 | 5-5-5-5-5-5 | 30 | AI-lösningsförslag | `tenta_C.md` |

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

| # | Id | Kat. | Nr | P | Deluppgifter (poäng) | Fig. uppg./lösn. | Lösning | Verifiering | AV | Kopia |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | M0068M_2026-05-29_u1 | Strömberg | 1 | 5 | – | 0/3 | handskriven | stammer | AV-2 | – |
| 2 | M0068M_2026-05-29_u2 | Strömberg | 2 | 5 | a (2), b (3) | 0/0 | handskriven | stammer | AV-3 | – |
| 3 | M0068M_2026-05-29_u3 | Strömberg | 3 | 5 | a (1), b (3), c (1) | 0/1 | handskriven | stammer | – | – |
| 4 | M0068M_2026-05-29_u4 | Strömberg | 4 | 5 | a (3), b (2) | 0/2 | handskriven | avviker | AV-1 | – |
| 5 | M0068M_2026-05-29_u5 | Strömberg | 5 | 5 | – | 0/1 | handskriven | stammer | – | – |
| 6 | M0068M_2026-05-29_u6 | Strömberg | 6 | 5 | – | 0/2 | handskriven | stammer | – | – |
| 7 | M0072M_2026-05-29_u6 *(ny post)* | Strömberg (tillfälle) | 6 (alt.) | OSÄKER | – | 0/0 | saknas | ej-verifierbar (essäfråga) | – | – |
| 8 | M0068M_2026-08-27_u1 | Strömberg | 1 | 5 | – | 0/0 | handskriven | stammer | – | – |
| 9 | M0068M_2026-08-27_u2 | Strömberg | 2 | 5 | – | 0/2 | handskriven | stammer | – | – |
| 10 | M0068M_2026-08-27_u3 | Strömberg | 3 | 5 | a (3), b (2) | 0/2 | handskriven | stammer | – | – |
| 11 | M0068M_2026-08-27_u4 | Strömberg | 4 | 5 | a (2), b (2), c (1) | 0/1 | handskriven | stammer | – | – |
| 12 | M0068M_2026-08-27_u5 | Strömberg | 5 | 5 | a (1), b (4) | 0/1 | handskriven | stammer | – | – |
| 13 | M0068M_2026-08-27_u6 | Strömberg | 6 | 5 | a (1), b (2), c (2) | 0/2 | handskriven | stammer | AV-6 | – |
| 14 | M0068M_2026-10-20_u1 | Strömberg | 1 | 5 | – | 0/0 | maskinskriven | stammer | – | – |
| 15 | M0068M_2026-10-20_u2 | Strömberg | 2 | 5 | a (2), b (3) | 0/0 | maskinskriven | stammer | – | – |
| 16 | M0068M_2026-10-20_u3 | Strömberg | 3 | 5 | a, b | 0/0 | maskinskriven | stammer | – | – |
| 17 | M0068M_2026-10-20_u4 | Strömberg | 4 | 5 | – | 0/0 | maskinskriven | stammer | – | – |
| 18 | M0068M_2026-10-20_u5 | Strömberg | 5 | 5 | a, b, c | 0/0 | maskinskriven | stammer | – | – |
| 19 | M0068M_2026-10-20_u6 | Strömberg | 6 | 5 | – | 1/0 | maskinskriven | stammer | – | – |
| 20 | M0055M_2024-01-09_u1 | M0055M | 1 | 3 | a (1), b (1), c (1) | 0/0 | handskriven | stammer | – | – |
| 21 | M0055M_2024-01-09_u2 | M0055M | 2 | 5 | a (2), b (3) | 1/1 | handskriven | stammer | – | – |
| 22 | M0055M_2024-01-09_u3 | M0055M | 3 | 4 | – | 0/0 | handskriven | stammer | – | – |
| 23 | M0055M_2024-01-09_u4 | M0055M | 4 | 5 | – | 1/2 | handskriven | stammer | – | – |
| 24 | M0055M_2024-01-09_u5 | M0055M | 5 | 3 | a (1), b (2) | 1/3 | handskriven | stammer | – | – |
| 25 | M0055M_2024-01-09_u6 | M0055M | 6 | 5 | a, b | 1/1 | handskriven | stammer | – | – |
| 26 | M0055M_2024-01-09_u7 | M0055M | 7 | 5 | a (1), b (4) | 0/2 | handskriven | stammer | – | – |
| 27 | M0055M_2024-03-14_u1 | M0055M | 1 | 3 | – | 0/0 | endast svar | stammer | – | – |
| 28 | M0055M_2024-03-14_u2 | M0055M | 2 | 4 | – | 0/0 | endast svar | stammer | – | – |
| 29 | M0055M_2024-03-14_u3 | M0055M | 3 | 5 | – | 0/0 | endast svar | stammer | – | – |
| 30 | M0055M_2024-03-14_u4 | M0055M | 4 | 5 | a (1), b (1), c (3) | 0/0 | endast svar | stammer | – | – |
| 31 | M0055M_2024-03-14_u5 | M0055M | 5 | 3 | – | 1/0 | endast svar | stammer | – | – |
| 32 | M0055M_2024-03-14_u6 | M0055M | 6 | 5 | – | 1/0 | endast svar | stammer | – | – |
| 33 | M0055M_2024-03-14_u7 | M0055M | 7 | 5 | a (2), b (3) | 1/0 | endast svar | stammer | – | – |
| 34 | M0055M_2024-05-28_u1 | M0055M | 1 | 4 | a, b, c | 0/0 | handskriven | stammer | – | – |
| 35 | M0055M_2024-05-28_u2 | M0055M | 2 | 3 | a, b | 0/1 | handskriven | stammer | – | – |
| 36 | M0055M_2024-05-28_u3 | M0055M | 3 | 3 | – | 0/0 | handskriven | stammer | – | – |
| 37 | M0055M_2024-05-28_u4 | M0055M | 4 | 6 | a (4), b (2) | 1/2 | handskriven | stammer | – | – |
| 38 | M0055M_2024-05-28_u5 | M0055M | 5 | 5 | a (2), b (3) | 1/0 | handskriven | stammer | – | – |
| 39 | M0055M_2024-05-28_u6 | M0055M | 6 | 4 | a, b | 0/0 | handskriven | stammer | – | – |
| 40 | M0055M_2024-05-28_u7 | M0055M | 7 | 5 | a, b, c | 1/1 | handskriven | stammer | – | – |
| 41 | M0055M_2024-08-29_u1 | M0055M | 1 | 3 | a, b | 0/0 | handskriven | stammer | – | – |
| 42 | M0055M_2024-08-29_u2 | M0055M | 2 | 4 | – | 0/0 | handskriven | stammer | – | – |
| 43 | M0055M_2024-08-29_u3 | M0055M | 3 | 4 | – | 0/0 | handskriven | stammer | – | – |
| 44 | M0055M_2024-08-29_u4 | M0055M | 4 | 4 | – | 0/0 | handskriven | stammer | – | – |
| 45 | M0055M_2024-08-29_u5 | M0055M | 5 | 5 | – | 0/1 | handskriven | stammer | – | – |
| 46 | M0055M_2024-08-29_u6 | M0055M | 6 | 5 | – | 1/1 | handskriven | stammer | – | – |
| 47 | M0055M_2024-08-29_u7 | M0055M | 7 | 5 | a (1), b (2), c (2) | 1/1 | handskriven | stammer | – | – |
| 48 | M0055M_2024-10-23_u1 | M0055M | 1 | 3 | a (2), b (1) | 0/0 | svar + skisser | stammer | – | – |
| 49 | M0055M_2024-10-23_u2 | M0055M | 2 | 3 | a (1), b (1), c (1) | 0/0 | svar + skisser | stammer | – | – |
| 50 | M0055M_2024-10-23_u3 | M0055M | 3 | 5 | a (2), b (3) | 1/0 | svar + skisser | stammer | – | – |
| 51 | M0055M_2024-10-23_u4 | M0055M | 4 | 5 | a (2), b (3) | 0/0 | svar + skisser | stammer | – | – |
| 52 | M0055M_2024-10-23_u5 | M0055M | 5 | 4 | a (1), b (1), c (2) | 0/0 | svar + skisser | stammer | – | – |
| 53 | M0055M_2024-10-23_u6 | M0055M | 6 | 5 | – | 0/0 | svar + skisser | stammer | AV-7 | – |
| 54 | M0055M_2024-10-23_u7 | M0055M | 7 | 5 | a, b | 1/0 | svar + skisser | stammer | – | – |
| 55 | M0055M_2025-01-14_u1 | M0055M | 1 | 3 | a, b, c | 0/1 | handskriven | stammer | – | – |
| 56 | M0055M_2025-01-14_u2 | M0055M | 2 | 3 | a (1), b (2) | 0/0 | handskriven | stammer | – | – |
| 57 | M0055M_2025-01-14_u3 | M0055M | 3 | 4 | – | 0/0 | handskriven | stammer | AV-8 | kopierad till M0068M_seminarie_PS2_u4 |
| 58 | M0055M_2025-01-14_u4 | M0055M | 4 | 5 | – | 1/1 | handskriven | stammer | – | – |
| 59 | M0055M_2025-01-14_u5 | M0055M | 5 | 5 | a, b | 1/1 | handskriven | stammer | AV-9 | kopierad till M0068M_seminarie_PS3b_u5 |
| 60 | M0055M_2025-01-14_u6 | M0055M | 6 | 5 | a, b, c | 0/0 | handskriven | stammer | – | – |
| 61 | M0055M_2025-01-14_u7 | M0055M | 7 | 5 | a, b | 1/2 | handskriven | stammer | AV-10 | – |
| 62 | M0055M_2025-03-13_u1 | M0055M | 1 | 3 | a, b | 0/0 | svar + skisser | stammer | – | – |
| 63 | M0055M_2025-03-13_u2 | M0055M | 2 | 3 | – | 0/0 | svar + skisser | stammer | – | kopierad till M0068M_seminarie_PS2_u2 |
| 64 | M0055M_2025-03-13_u3 | M0055M | 3 | 5 | – | 0/0 | svar + skisser | stammer | – | – |
| 65 | M0055M_2025-03-13_u4 | M0055M | 4 | 4 | a, b | 1/0 | svar + skisser | stammer | – | kopierad till M0068M_seminarie_PS3a_u2 |
| 66 | M0055M_2025-03-13_u5 | M0055M | 5 | 5 | a, b | 1/0 | svar + skisser | stammer | AV-11 | – |
| 67 | M0055M_2025-03-13_u6 | M0055M | 6 | 5 | – | 1/0 | svar + skisser | stammer | – | – |
| 68 | M0055M_2025-03-13_u7 | M0055M | 7 | 5 | a, b, c | 0/0 | svar + skisser | stammer | – | – |
| 69 | M0055M_2025-05-28_u1 | M0055M | 1 | 3 | a, b | 0/0 | handskriven | stammer | – | – |
| 70 | M0055M_2025-05-28_u2 | M0055M | 2 | 4 | – | 0/0 | handskriven | stammer | – | – |
| 71 | M0055M_2025-05-28_u3 | M0055M | 3 | 3 | – | 0/0 | handskriven | stammer | – | – |
| 72 | M0055M_2025-05-28_u4 | M0055M | 4 | 5 | a (4), b (1) | 1/1 | handskriven | stammer | – | – |
| 73 | M0055M_2025-05-28_u5 | M0055M | 5 | 5 | a, b, c | 1/2 | handskriven | stammer | – | – |
| 74 | M0055M_2025-05-28_u6 | M0055M | 6 | 5 | a, b | 1/0 | handskriven | stammer | – | kopierad till M0068M_seminarie_PS4_u5 |
| 75 | M0055M_2025-05-28_u7 | M0055M | 7 | 5 | a (1), b (4) | 1/1 | handskriven | stammer | – | – |
| 76 | M0055M_2025-08-28_u1 | M0055M | 1 | 3 | a (1), b (2) | 0/0 | handskriven | stammer | – | – |
| 77 | M0055M_2025-08-28_u2 | M0055M | 2 | 4 | – | 0/2 | handskriven | stammer | – | – |
| 78 | M0055M_2025-08-28_u3 | M0055M | 3 | 3 | a (1), b (2) | 0/0 | handskriven | stammer | – | – |
| 79 | M0055M_2025-08-28_u4 | M0055M | 4 | 5 | a (2), b (3) | 0/1 | handskriven | stammer | – | – |
| 80 | M0055M_2025-08-28_u5 | M0055M | 5 | 5 | a (3), b (2) | 0/0 | handskriven | stammer | – | – |
| 81 | M0055M_2025-08-28_u6 | M0055M | 6 | 5 | – | 0/1 | handskriven | stammer | – | – |
| 82 | M0055M_2025-08-28_u7 | M0055M | 7 | 5 | a (1), b (4) | 1/1 | handskriven | stammer | AV-12 | – |
| 83 | M0055M_2025-10-21_u1 | M0055M | 1 | 3 | a, b | 0/0 | svar + skisser | stammer | – | – |
| 84 | M0055M_2025-10-21_u2 | M0055M | 2 | 4 | – | 0/0 | svar + skisser | stammer | – | – |
| 85 | M0055M_2025-10-21_u3 | M0055M | 3 | 3 | – | 0/0 | svar + skisser | stammer | – | – |
| 86 | M0055M_2025-10-21_u4 | M0055M | 4 | 5 | a, b | 0/0 | svar + skisser | stammer | – | – |
| 87 | M0055M_2025-10-21_u5 | M0055M | 5 | 5 | a (2), b (3) | 0/0 | svar + skisser | stammer | – | – |
| 88 | M0055M_2025-10-21_u6 | M0055M | 6 | 5 | a, b | 1/0 | svar + skisser | stammer | – | – |
| 89 | M0055M_2025-10-21_u7 | M0055M | 7 | 5 | a, b | 1/0 | svar + skisser | stammer | – | – |
| 90 | M0055M_2026-01-13_u1 | M0055M | 1 | 3 | a, b | 0/0 | saknas | stammer | – | – |
| 91 | M0055M_2026-01-13_u2 | M0055M | 2 | 3 | – | 0/0 | saknas | stammer | – | kopierad till M0068M_seminarie_PS2_u3 |
| 92 | M0055M_2026-01-13_u3 | M0055M | 3 | 4 | – | 0/0 | saknas | stammer | – | – |
| 93 | M0055M_2026-01-13_u4 | M0055M | 4 | 5 | a (2), b (3) | 1/0 | saknas | stammer | – | – |
| 94 | M0055M_2026-01-13_u5 | M0055M | 5 | 5 | a (3), b (2) | 1/0 | saknas | stammer | – | – |
| 95 | M0055M_2026-01-13_u6 | M0055M | 6 | 5 | a, b | 1/0 | saknas | stammer | – | – |
| 96 | M0055M_2026-01-13_u7 | M0055M | 7 | 5 | a (1), b (4) | 1/0 | saknas | stammer | – | – |
| 97 | M0055M_2026-03-12_u1 | M0055M | 1 | 3 | a, b | 0/0 | handskriven | stammer | AV-5 | – |
| 98 | M0055M_2026-03-12_u2 | M0055M | 2 | 3 | a, b | 0/0 | handskriven | stammer | – | – |
| 99 | M0055M_2026-03-12_u3 | M0055M | 3 | 4 | – | 1/2 | handskriven | stammer | – | – |
| 100 | M0055M_2026-03-12_u4 | M0055M | 4 | 5 | a (2), b (3) | 0/1 | handskriven | stammer | – | – |
| 101 | M0055M_2026-03-12_u5 | M0055M | 5 | 5 | a, b | 0/0 | handskriven | stammer | – | – |
| 102 | M0055M_2026-03-12_u6 | M0055M | 6 | 5 | a (1), b (2), b (2) | 1/1 | handskriven | stammer | AV-4 | – |
| 103 | M0055M_2026-03-12_u7 | M0055M | 7 | 5 | a (2), b (3) | 1/1 | handskriven | stammer | – | – |
| 104 | M0068M_seminarie_PS1_u1 | Seminarium | 1 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 105 | M0068M_seminarie_PS1_u2 | Seminarium | 2 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 106 | M0068M_seminarie_PS1_u3 | Seminarium | 3 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 107 | M0068M_seminarie_PS1_u4 | Seminarium | 4 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 108 | M0068M_seminarie_PS1_u5 | Seminarium | 5 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 109 | M0068M_seminarie_PS1_u6 | Seminarium | 6 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 110 | M0068M_seminarie_PS1_u7 | Seminarium | 7 | – | a, b, c | 0/0 | maskinskriven | stammer | – | – |
| 111 | M0068M_seminarie_PS1_u8 | Seminarium | 8 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 112 | M0068M_seminarie_PS1_u9 | Seminarium | 9 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 113 | M0068M_seminarie_PS1_u10 | Seminarium | 10 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 114 | M0068M_seminarie_PS1_u11 | Seminarium | 11 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 115 | M0068M_seminarie_PS1_u12 | Seminarium | 12 | – | – | 0/0 | maskinskriven | avviker | AV-15 | – |
| 116 | M0068M_seminarie_PS2_u1 | Seminarium | 1 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 117 | M0068M_seminarie_PS2_u2 | Seminarium | 2 | – | – | 0/0 | maskinskriven | stammer | – | kopia av M0055M_2025-03-13_u2 |
| 118 | M0068M_seminarie_PS2_u3 | Seminarium | 3 | – | – | 0/0 | maskinskriven | stammer | AV-13 | kopia av M0055M_2026-01-13_u2 |
| 119 | M0068M_seminarie_PS2_u4 | Seminarium | 4 | – | – | 0/0 | maskinskriven | stammer | – | kopia av M0055M_2025-01-14_u3 |
| 120 | M0068M_seminarie_PS2_u5 | Seminarium | 5 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 121 | M0068M_seminarie_PS2_u6 | Seminarium | 6 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 122 | M0068M_seminarie_PS2_u7 | Seminarium | 7 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 123 | M0068M_seminarie_PS2_u8 | Seminarium | 8 | – | – | 0/0 | maskinskriven | stammer | AV-16 | – |
| 124 | M0068M_seminarie_PS2_u9 | Seminarium | 9 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 125 | M0068M_seminarie_PS2_u10 | Seminarium | 10 | – | – | 0/0 | maskinskriven | avviker | AV-13, AV-17 | – |
| 126 | M0068M_seminarie_PS2_u11 | Seminarium | 11 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 127 | M0068M_seminarie_PS2_u12 | Seminarium | 12 | – | – | 0/0 | maskinskriven | stammer | AV-18 | – |
| 128 | M0068M_seminarie_PS3a_u1 | Seminarium | 1 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 129 | M0068M_seminarie_PS3a_u2 | Seminarium | 2 | – | – | 1/0 | maskinskriven | stammer | – | kopia av M0055M_2025-03-13_u4 |
| 130 | M0068M_seminarie_PS3a_u3 | Seminarium | 3 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 131 | M0068M_seminarie_PS3a_u4 | Seminarium | 4 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 132 | M0068M_seminarie_PS3a_u5 | Seminarium | 5 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 133 | M0068M_seminarie_PS3a_u6 | Seminarium | 6 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 134 | M0068M_seminarie_PS3a_u7 | Seminarium | 7 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 135 | M0068M_seminarie_PS3a_u8 | Seminarium | 8 | – | – | 1/0 | maskinskriven | avviker | AV-19 | – |
| 136 | M0068M_seminarie_PS3b_u1 | Seminarium | 1 | – | – | 0/1 | maskinskriven | stammer | – | – |
| 137 | M0068M_seminarie_PS3b_u2 | Seminarium | 2 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 138 | M0068M_seminarie_PS3b_u3 | Seminarium | 3 | – | – | 1/1 | maskinskriven | stammer | AV-20 | – |
| 139 | M0068M_seminarie_PS3b_u4 | Seminarium | 4 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 140 | M0068M_seminarie_PS3b_u5 | Seminarium | 5 | – | a, b | 1/0 | maskinskriven | stammer | AV-21 | kopia av M0055M_2025-01-14_u5 |
| 141 | M0068M_seminarie_PS3b_u6 | Seminarium | 6 | – | – | 1/0 | maskinskriven | stammer | AV-22 | – |
| 142 | M0068M_seminarie_PS4_u1 | Seminarium | 1 | – | a, b, c, d, e | 0/0 | maskinskriven | stammer | – | – |
| 143 | M0068M_seminarie_PS4_u2 | Seminarium | 2 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 144 | M0068M_seminarie_PS4_u3 | Seminarium | 3 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 145 | M0068M_seminarie_PS4_u4 | Seminarium | 4 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 146 | M0068M_seminarie_PS4_u5 | Seminarium | 5 | – | a, b | 1/0 | maskinskriven | stammer | – | kopia av M0055M_2025-05-28_u6 |
| 147 | M0068M_seminarie_PS4_u6 | Seminarium | 6 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 148 | M0068M_seminarie_PS5_u1 | Seminarium | 1 | – | a, b, c | 0/0 | maskinskriven | stammer | – | – |
| 149 | M0068M_seminarie_PS5_u2 | Seminarium | 2 | – | a, b | 0/0 | maskinskriven | stammer | – | – |
| 150 | M0068M_seminarie_PS5_u3 | Seminarium | 3 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 151 | M0068M_seminarie_PS5_u4 | Seminarium | 4 | – | a, b, c | 1/0 | maskinskriven | stammer | – | – |
| 152 | M0068M_seminarie_PS5_u5 | Seminarium | 5 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 153 | M0068M_seminarie_PS5_u6 | Seminarium | 6 | – | – | 0/0 | maskinskriven | stammer | – | – |
| 154 | M0068M_seminarie_PS5_u7 | Seminarium | 7 | – | – | 1/0 | maskinskriven | stammer | – | – |
| 155 | M0068M_seminarie_PS5_u8 | Seminarium | 8 | – | – | 0/0 | maskinskriven | stammer | AV-23 | – |
| 156 | AI_A_u1 | AI | 1 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 157 | AI_A_u2 | AI | 2 | 5 | a (2), b (3) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 158 | AI_A_u3 | AI | 3 | 5 | a (3), b (2) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 159 | AI_A_u4 | AI | 4 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 160 | AI_A_u5 | AI | 5 | 5 | a (1), b (2), c (2) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 161 | AI_A_u6 | AI | 6 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_A.py`) | – | – |
| 162 | AI_B_u1 | AI | 1 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 163 | AI_B_u2 | AI | 2 | 5 | a (2), b (2), c (1) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 164 | AI_B_u3 | AI | 3 | 5 | a (1), b (4) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 165 | AI_B_u4 | AI | 4 | 5 | a (3), b (2) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 166 | AI_B_u5 | AI | 5 | 5 | a (1), b (4) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 167 | AI_B_u6 | AI | 6 | 5 | a (1), b (2), c (2) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_B.py`) | – | – |
| 168 | AI_C_u1 | AI | 1 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |
| 169 | AI_C_u2 | AI | 2 | 5 | a (2), b (2), c (1) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |
| 170 | AI_C_u3 | AI | 3 | 5 | a (3), b (2) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |
| 171 | AI_C_u4 | AI | 4 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |
| 172 | AI_C_u5 | AI | 5 | 5 | – | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |
| 173 | AI_C_u6 | AI | 6 | 5 | a (1), b (4) | 0/0 | AI-lösningsförslag | stämmer (`kontroll_C.py`) | – | – |

## 6. Öppna frågor till Jonatan

1. **M0072M-uppgiften:** ok med id:t `M0072M_2026-05-29_u6`, och att den ligger under tillfället 2026-05-29 som "alternativ uppgift 6" med poäng `OSÄKER` (systemet säger 10, pdf:en 5 för de andra uppgifterna)?
2. **Svårighetsgrad för M0072M-uppgiften:** det är en essäfråga om didaktik, inte en matteuppgift, så den går inte att jämföra med Thomas uppgifter. Förslaget är att lämna svårighetsgraden tom med en motivering.
3. **AI-uppgifternas id:** förslaget är `AI_A_u1` … `AI_C_u6`. Ett annat namnschema?
