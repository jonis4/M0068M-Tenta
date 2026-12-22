# S9, slutförande: alla figurer och alla GeoGebra-knappar (2026-12-23)

Jonatan: "kan du göra allt, gör upp en plan om du behöver för att inte slarva". Alltså inga stopp mellan omgångarna; Jonatan granskar när allt är klart. Kvar vid start: 88 figurer och 144 uppgifter utan GeoGebra (M0072M får ingen).

## Delning (fem parallella agenter, egna filer)
| Grupp | Innehåll | Figurer | Uppgifter |
|---|---|---|---|
| A | M0055M 2024 | 27 | 35 |
| B | M0055M 2025 | 27 | 35 |
| C | M0055M 2026 och AI-tentorna | 12 | 32 |
| D | Seminarier PS1, PS2, PS3a | 11 | 31 |
| E | Seminarier PS3b, PS4, PS5 | 11 | 20 |

Varje agent skriver bara i scratchpad: `frag/fig_<grupp>.py`, `frag/ggb_<grupp>.js`, `frag/rapport_<grupp>.md`. Inga ändringar i repot, ingen commit.

## Krav per figur
1. Jämförd med PDF-sidan som bild, inte bara med rekonstruktionen.
2. Exakta objekt räknas fram ur ekvationerna. Skisser utan mått ritas som skisser; inget hittas på.
3. Inget i figuren som originalet inte visar (särskilt figurer i uppgiften: inget som avslöjar svaret).
4. Avviker originalet från sina egna siffror: rita efter siffrorna och skriv det i rapporten.
5. Sedd i kontaktark: inget klippt, inga etiketter ovanpå linjer, läsbar i ljust och mörkt.

## Krav per GeoGebra-uppgift
1. Bara det som står i uppgiften. Varje ekvation jämförd tecken för tecken med uppgiftstexten.
2. Alla definitioner finns i riktig GeoGebra (0 misslyckade) och skärmbilden är sedd.
3. Pausens förslag gäller: ingen knapp när bara en punkt går att rita eller inget går att rita; okända konstanter blir skjutreglage; rena vektorfält ritas; 2025-03-13 u4 och PS3a u2 bara originalfigurens område.
4. Varje utelämnad uppgift står i rapporten med skäl.

## Avstämning (jag, efter agenterna)
1. [x] Slå ihop fragmenten i rita.py och kommandon.js; inga dubbletter.
2. [x] Räkning mot databasen: 109 figurer ritade; varje uppgift har knapp eller står med skäl.
3. [x] Alla kontaktark sedda av mig, fel rättade; stickprov mot PDF.
4. [x] Alla GeoGebra-uppgifter körda om efter ihopslagningen.
5. [x] Svep över alla uppgifter på sidan: figurer visas, inga konsolfel, smal skärm utan sidledsscroll.
6. [x] test_bank, steg-testerna, bygg_webb.py.
7. [x] PROGRESS.md. Ingen commit förrän Jonatan säger till.

Utfört 2026-12-23. Agenternas rapporter ligger i AI/S9-rapporter/.
