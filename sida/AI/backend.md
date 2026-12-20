# Tentasidan M0068M – struktur och data

> Beskriver **hur sidan är byggd under ytan**. Layouten står i `layout.md` och designreglerna i `DESIGNLAG.md`.
>
> Status: **utkast**.

---

## 0. Grundidén

Ingen server, ingen inloggning. Tre lager som aldrig blandas (som i kursverktyget):

| Lager | Vad | Var | Vem ändrar |
|---|---|---|---|
| **Uppgiftsdata** | Uppgifter, lösningar, facit, kapitel, svårighet, tillfällen | `../dist/uppgiftsbank.js`, byggd av `../build.py` ur `../databas/` | Bara databasprojektet. Sidan läser, ändrar aldrig |
| **Användardata** | Status, bokmärken, tentaläge, inställningar | Webbläsaren (localStorage) + valfri kopia på disken | Sidan |
| **Gränssnitt** | Vyer, CSS | `sida/` | Jonatan eller Claude |

Ett fel i en uppgift rättas i databasen (`databas/manuellt/` eller fas 4-skripten), sedan `py build.py` och omladdning. Aldrig i sidan.

---

## 1. Mappstruktur

```
flervarre tentaapp/
├── build.py                 ← bygger dist/ (finns)
├── dist/uppgiftsbank.js     ← window.UPPGIFTSBANK (genererad, finns)
└── sida/
    ├── AI/                  ← underlag: DESIGNLAG.md, layout.md, backend.md, FUNKTIONER.md
    ├── PLAN.md, PROGRESS.md
    ├── index.html           ← laddar ../dist/uppgiftsbank.js med <script>
    ├── style.css            ← variabler överst, utgår från kursverktygets style.css
    ├── data/strategi.js     ← de 15 strategiblocken (kopierade ur den gamla sidans data, ordagrant)
    ├── js/
    │   ├── text.js          ← markdown-light + KaTeX (kopia av den gamla sidans, samma som databasen kontrolleras mot)
    │   ├── bank.js          ← härledningar ur uppgiftsdatan (§4)
    │   ├── status.js        ← användardata: status, bokmärken, historik, export/import
    │   ├── sparfil.js       ← kopia på disken (som förut)
    │   ├── router.js        ← hash-adresser → vy
    │   ├── delar.js         ← återkommande delar: uppgiftsrad, statusmarkering, statusknappar
    │   └── vyer/
    │       ├── kalla.js, kapitel.js, tentan.js, uppgift.js, tentalage.js, schema.js, installningar.js
    └── vendor/katex/        ← lokal kopia, samma version (0.16.11) som databasens KaTeX-kontroll
```

`text.js`, `sparfil.js` och KaTeX kopieras från den gamla sidan (läses, ändras inte där).

---

## 2. Uppgiftsdatan

`window.UPPGIFTSBANK`, se `../README.md` avsnittet Export. Det sidan använder:

| Behov | Fält |
|---|---|
| Listor per källa | `kategorier`, `tillfallen[id].uppgifter`, `alternativa_uppgifter` |
| Uppgiften | `uppgifter[id].uppgift` (`ingress_md`, `deluppgifter[]`, `avslutning_md`), `figurer[]`, `poang`, `titel`, `kort` |
| Facit | `svar[]`: `korrekt_md`, `status`, `avvikelser`, `del` |
| Lösningen | `losning` (`typ`, `rubrik`, `text_md`) |
| Kapitel | `klassificering.kapitel[]` (`id`, `roll`, `delar`), `perKapitel`, `taxonomi.kapitel` |
| Tentans plats | `nummer`, `kategori`, `klassificering.uppgiftstyper`, `taxonomi.uppgiftstyper` |
| Svårighet | `svarighet.niva` |
| Kopior, AV | `kopia`, `anmarkningar` (bara `synlig: true` visas), `avvikelser` |
| Knep | `klassificering.knep`, `taxonomi.knep` |
| Boken per kapitel | Kursverktygets `kurs.json` → `kapitel[]`: `sida`, `standard`, `pabyggnad`, `anmarkning`. `build.py` läser filen (ändrar den aldrig) och lägger fälten i `dist/kursdata.js` med källsökväg och sha256. Saknas filen stoppar bygget inte, och raden I boken visas inte |
| Så vill Thomas ha det | Ny fil `databas/dokumentation/sa-vill-thomas.md`, skriven ur Thomas lösningsförslag med hänvisningar, exporteras med övrig dokumentation |
| Liknande | `likheter` |
| PDF-länkar | `uppgift.kallor`, `losning.kallor` → `dokument[].fil` (i `../kallmaterial/`) |

**Visningsregeln:** visa `<fält>_visning_md` om det finns, annars `<fält>_md` (`Bank.visa`). Uppgiftstexten visas som hel `text_md`: deluppgifternas `text_visning_md` gäller deluppgiften visad för sig, och i hela texten står fetstilen redan rätt (upptäckt i S1, där en rättelse i hela texten gav lösa `**`).

---

## 3. Användardatan

Som den gamla sidans `status.js`, med egen nyckel:

```json
{
  "version": 1,
  "uppgifter": { "M0068M_2026-05-29_u4": { "status": "sjalv", "tid": "…", "historik": [ … ] } },
  "sparade":   { "AI_A_u3": "2026-12-20T10:00:00Z" }
}
```

- Nyckel `m0068m.tentasida.status.v1`. Tentaläge, inställningar och tema har egna nycklar med samma prefix. Kursverktyget (`m0068m.v1`) berörs inte.
- **Allt kopplas till uppgifts-id** ur databasen (`M0068M_2026-05-29_u4`). Id:n är stabila (databasens regel). Status för ett id som inte längre finns ligger kvar men visas inte.
- Inget härlett sparas: staplar, treemapens färg och "klarade" räknas fram varje gång.
- `try/catch` runt all lagring, läs in innan du skriver (flera flikar), export/import med kontroll, rensa med ångra, kopia på disken: som förut.

---

## 4. Härledningar (i `js/bank.js`, inte i datan)

| Härledning | Hur |
|---|---|
| Kapitlets vikt (treemap) | Σ ursprungsvikt × rollvikt. Konstanter: `VIKT_KATEGORI = { stromberg: 3, annars: 1 }`, `VIKT_ROLL = { huvud: 1, ocksa: 0.5 }` |
| Treemapens rutor | Squarified treemap i två nivåer: först modulerna (m1, m2 …) efter summerad vikt, sedan kapitlen inuti varje modul. Egen kod, inget bibliotek. Beräknas om vid ändrad fönsterbredd |
| Plats på tentan | Thomas och AI: `nummer`. Övriga: uppgiftstypens vanligaste plats hos Thomas, annars hos M0055M och AI (layout.md §4) |
| Platsens namn | De vanligaste typerna på platsen |
| Klarad | status `sjalv` |
| Kapitlets andel (treemapens färg) | Σ poäng / (3 × antal uppgifter i kapitlet, huvud och också). Poäng: ej gjord 0, med hjälp 1, själv 3. Konstant `POANG_STATUS`, den enda skalan på sidan. Färgen interpoleras röd → grön (layout.md §3.1) |
| Andel per plats | Samma `POANG_STATUS` som treemapen, över alla uppgifter på platsen |

Samma härledningar används i alla vyer (DESIGNLAG L9).

---

## 5. Tekniska ramar

- Vanilla HTML, CSS och JS. Inga ramverk, ingen bundler.
- Fungerar via `file://`: dubbelklicka på `sida/index.html`.
- Hash-routing: `#/uppgifter/kalla`, `#/uppgifter/kalla/M0068M_2026-05-29`, `#/uppgifter/kapitel/15.5`, `#/uppgifter/tentan/4`, `#/uppgift/<id>?fran=…`, `#/tentalage/…`, `#/schema`, `#/installningar`, `#/strategi`.
- `?v=<datum>` på CSS och JS, byts vid varje ändring.
- **Publicering** (om det blir aktuellt): `build.py` får då också kopiera `uppgiftsbank.js` in i `sida/data/`, eftersom en publicerad sida inte når `../dist/`. PDF-länkarna pekar in i `kallmaterial/` och fungerar bara lokalt.

---

## 6. Kontroll

- Sidan öppnas och klickas igenom i webbläsaren efter varje fas (DESIGNLAG §9). "Det kompilerar" räcker inte.
- Ett litet Node-test (som fas 7:s `test_bank.js`) kör härledningarna i `bank.js` mot den riktiga datan: varje uppgift får exakt en plats, treemapens vikter summerar rätt, varje kapitel i `perKapitel` har en ruta eller står på raden "Inga uppgifter".
- Ingen konsolfel, all matte renderar (databasen är redan KaTeX-kontrollerad).
