# Plan – tentasidan M0068M

Underlag: `AI/DESIGNLAG.md` (gäller alltid), `AI/layout.md`, `AI/backend.md`, `AI/FUNKTIONER.md` (Jonatans beslut A–F).

**Regler för bygget**
- En fas i taget. Efter varje fas: öppna sidan i webbläsaren, klicka igenom, bocka i `PROGRESS.md`, **stopp för Jonatans OK**.
- Uppgiftsdatan ändras aldrig från sidan. Ett fel i en uppgift rättas i databasen och byggs om med `py build.py`.
- Den gamla tentasidan (`Documents/tentor/sida`) och kursverktyget (`Desktop/M0068m/Sida`) läses men ändras aldrig. Filer som återanvänds kopieras.
- Inga skenfunktioner (DESIGNLAG L6): det som saknar underlag syns inte.

| Fas | Innehåll | Klart när |
|---|---|---|
| **S0 Grund** | `build.py` skriver också `dist/kursdata.js` ur kursverktygets kurs.json. `index.html`, `style.css` (utgår från kursverktygets), KaTeX, `text.js`, `router.js`, `bank.js` med härledningarna, nav Uppgifter · Schema, sidfot, Schema-platshållare | Sidan öppnas via `file://`, naven fungerar, Node-testet av `bank.js` går igenom (backend.md §6) |
| **S1 Uppgiftsvyn** | Först: `sa-vill-thomas.md` ur Thomas lösningsförslag, med hänvisningar, **stopp för Jonatans granskning**. Sedan en uppgift: huvud, text, deluppgifter, figurbeskrivningar, lösning, facit per del, AV-rad, kopia-rad, liknande, knep, Så vill Thomas ha det, statusknappar (med hjälp / själv), bokmärke, kopiera, tangentbord. `status.js` | Fem utvalda uppgifter ser rätt ut (en Thomas med AV, en M0055M utan lösning, en med figur, en AI, en kopia) |
| **S2 Källa** | Filter svårighet och uppgiftstyp (gäller alla vyer), översikt med källfilter, tillfällesvy, Sparade, Nästa och Föregående inom tillfället | Alla 24 tillfällen listas, siffrorna stämmer mot datan |
| **S3 Kapitel** | Treemap (egen squarified-kod), färg efter andel klarade, utfällt kapitel med huvud, också och I boken, sortering svagast först | Rutornas yta stämmer mot vikterna, 320 px-bredd fungerar |
| **S4 Tentan** | Sex platser, placeringsregeln, staplar, andel per plats, utfälld plats | Varje uppgift har exakt en plats (eller står under "Utanför") |
| **S5 Tentaläge** | Fokusläge, Slumpa en tenta, timer, Lämna in / Avbryt, genomgång | En hel tenta går att skriva och gå igenom, timern överlever omladdning |
| **S6 Data och resten** | Inställningar, export/import, kopia på disken, rensa med ångra, hjälpruta, Strategi | Export → rensa → import ger samma status |
| **S7 Genomgång** ✓ | Ny plan i `AI/S7-plan.md` (S7.1–S7.7): navigering med fem ord och Hem, tillgänglighet, lugnare plugg, blågrön skala, text, DESIGNLAG §9-checklistan på alla vyer | Klar 2026-12-20 (PROGRESS S7.7) |

Öppna frågor (layout.md §8): kursverktygets Tentan-modul efter S7.
