# S11: tydligare och mer levande sida (plan, 2026-12-23)

Status: **ny riktning efter STOPP 1 (2026-12-23), se nedan. Steg 0–2 och det visuella språket klara, resten väntar på Jonatan.** Branch: `s11-tydligare-hem`.

**Mål (ursprungligt):** varje vy har en sak som syns först, och framsteg ser likadant ut överallt. Uppgiftsvyns uppställning, uppgiftsbanken och originalmaterialet ändras inte.

**Designreglerna:** Jonatan 2026-12-23: tidigare designregler får brytas i den här branchen. Avstegen står samlade längst ner och förs in i `layout.md` §9 om branchen slås ihop. Tre krav ligger kvar, eftersom de gäller funktion och inte stil:
- Status syns på formen, inte bara färgen. Kontrasten är minst 4,5:1 för text och 3:1 för markörer.
- Inget i en lista avslöjar en lösning.
- `prefers-reduced-motion` stänger av all rörelse.

## Ny riktning efter STOPP 1
Jonatan: *"jag hatar alla call to action knappar … hellre en rå databas av uppgifter än en polerad duolingo-app … huvudsaken är att allt är logiskt"*. Det här gäller före resten av planen.

- [x] **Borttaget:** Starta/Fortsätt på Hem och i Schema, "Öva det här kapitlet" och "Öva uppgift N". Uppgifterna står redan i listan bredvid.
- [x] **Länkar i stället för knappar** där funktionen annars inte går att nå: "Skriv som tenta" och tentapassen i schemat.
- [x] **Repetera** är en hopfälld lista med uppgifterna i Schema. Förut en Starta-knapp som inte visade vilka de var.
- [x] **Neutrala knappar** för riktiga kontroller: Nästa uppgift, Starta tentan, Lämna in, Stäng i hjälpen. Den svarta knappen finns inte längre på sidan.
- [x] **Hem** har samma uppställning som före S11, utan knapp. Den stora rubriken "21 dagar till tentan" är borttagen. Kvar från steg 1: grå jul och nyår, tydligare procent i kartan och rätt avstavning.
- Kvar från steg 2: den blågröna framstegsfärgen.

**Förslag för resten, inte beslutat:** stryk steg 4 (miniatyrer) och 5 (rörelse), eftersom de är putsning och belöning. Av steg 3 stryks ändringen i Tentan, eftersom den tar bort siffror. Kvar blir en markör per uppgift i Uppgifter, *bredvid* "3/7 gjorda", så att man ser vilka som är gjorda.

## Visuellt språk (Jonatan 2026-12-23)
Förebild: Jonatans Pinterest-tavla "tenta app". Den gäller **bara det visuella språket**; menyn, vyerna och uppställningen är valda och ändras inte.

- [x] **Bakgrund:** kall ljusgrå med vita ytor; i mörkt läge nästan svart.
- [x] **Ytor:** tunna kanter och nästan ingen skugga. Tunna streck mellan raderna i listor.
- [x] **Menyn:** den aktuella sidan har en platta i stället för understrykning.
- [x] **Etiketter:** källa, extra kapitel och "bara svar" i listorna står i små rundade etiketter.
- [x] **Text:** medelfet (500) i menyn och för namnen i listorna.
- [x] **Färg bara för framsteg**, och dämpad. Figurerna är i gråskala: kurvan i textfärg, axlarna grå. Röda delar i figurerna är kvar, eftersom de betyder något.
- Inte taget från tavlan: glas, suddiga bakgrundsbilder, skrivmaskinstypsnitt.

Räknad kontrast (lägsta värdet på sidans ytor):

| | Ljust | Mörkt |
|---|---|---|
| Tyst text och figurernas axlar | 5,14 | 5,93 |
| Text på statusfärgerna | 5,39 | 4,99 |
| Markör, gjord med hjälp | 4,48 | 7,23 |
| Markör, gjord själv | 7,96 | 10,79 |

## Steg 0: Utgångsläge
- [x] Kör `test_bank.js` och alla `steg_*.json` och spara utskrifterna. De flesta stegen skriver ut värden utan att döma dem, så resultatet jämförs före och efter.
- [x] Skärmbilder av alla vyer med samma påhittade framsteg: 1280 och 390 px, ljust och mörkt.

## Steg 1: Hem (till stor del ersatt, se Ny riktning)
Filer: `js/vyer/hem.js`, `js/vyer/schema.js`, `style.css`.

- [x] **Toppen:** direkt på bakgrunden, utan kort. Stor rubrik (cirka 44 px, 34 px på mobil), dagens ämne och sidans enda huvudknapp. Ersätter rubriken "Hem".
- [x] **Under toppen:** tidslinjen och kartan till vänster, dagens pass till höger. Knappen flyttar från passrutan till toppen.
- [x] **Mobil:** toppen, dagens pass, tidslinjen, kartan. Knappen ska synas utan att man scrollar på 390 × 844.
- [x] **Tidslinjen:** jul och nyår blir grå med namnet kvar. "21 dagar kvar" tas bort här, datumet står kvar.
- [x] **Kartan:** procenten blir rutans största text (cirka 22 px). "Multipelintegraler" bryts mitt i ordet på mobil i dag; det rättas.
- [x] `Schema.hemRuta` delas i läget (ämne, knapp) och passlistan. Båda läser `dagLage`, så att Hem och Schema fortsätter säga samma sak.
- [x] `document.title` förblir "Hem", eftersom Tillbaka-länkarna hämtar sitt namn därifrån.

| Läge | Rubrik | Rad under | Knapp |
|---|---|---|---|
| Vanlig dag | 21 dagar till tentan | Dagens ämne | Starta / Fortsätt pass 1 |
| Tentapass | 7 dagar till tentan | Tenta 1: Thomas tenta 27 aug 2026 | Starta tentaläge |
| Passen klara, något att repetera | N dagar till tentan | Dagens pass är klara. N att repetera | Repetera |
| Passen klara, inget att repetera | N dagar till tentan | Dagens pass är klara. Nästa pass | ingen |
| Ledig dag | N dagar till tentan | Ledigt, jul. Nästa pass | ingen |
| Dagen före tentan | Tentan är i morgon | Lätt dag | ingen |
| Tentadagen | Tentan är idag | ingen | ingen |
| Efter tentan | Tentan har varit | ingen | ingen |
| Före schemats första dag | N dagar till tentan | Schemat har inte börjat än. Nästa pass | ingen |

Ändrat under bygget: rubriken säger "till tentan" i stället för "kvar", så att den går att förstå utan tidslinjen. Nästa pass står i rutan till höger, inte i toppen. På tentadagen och efter den finns ingen ruta.

## Steg 2: En färg för framsteg
Filer: `style.css` (`.markor`, `.statusval`, `.uv-val`).

- [x] ● själv: `--status-5`. ◐ med hjälp: `--status-4`. ○ ej gjord och ⊗ inte klarad förblir grå och svart.
- [x] Gäller överallt där markören finns: listorna, Schema, Hem, "Hur gick det?" och tentalägets genomgång.
- `--status-3`, som stapeln har för med hjälp, duger inte till markören: 2,26:1 mot vitt. De valda färgerna ger minst 4,66:1 i ljust och 6,06:1 i mörkt läge (räknat mot sidans tre ytor).

**STOPP 1.** Jonatan tittar på Hem och färgen i webbläsaren. Resten bygger på den här riktningen.

## Steg 3: Form i stället för text
Filer: `js/vyer/kalla.js`, `js/vyer/tentan.js`, `js/delar.js`, `style.css`.

- [ ] **Uppgifter:** en markör per uppgift, i tentans ordning, i stället för "0/7 gjorda · 3 inte klarade". Som mest 12 på en rad. Hela texten finns kvar för skärmläsare och när man håller musen över. "Bara svar" och liknande står kvar.
- [ ] **Tentan:** stapel och procent. Antalet (8/13) och procentens färgruta tas bort från raden; antalet visas när platsen är utfälld.
- [ ] Svagast först i Kapitel behåller sin färgruta. Den är radens enda färg.

## Steg 4: Miniatyrer av figurerna
Filer: `figurer/rita.py`, ny `figurer/mini.js`, `js/delar.js`, `index.html`, `bygg_webb.py`.

**Rättelse av mitt första förslag:** alla 109 figurer kan inte visas. 54 hör till lösningar och skulle avslöja dem. Kvar är 55 uppgifter: 34 M0055M, 20 seminarier och 1 av Thomas.

- [ ] Bara figurer med `plats: "uppgift"`. Ett test stoppar allt annat.
- [ ] Egna förenklade versioner: ingen text, färre och tydligare linjer, följer temat. De stora figurerna går inte att återanvända: 9 av de 55 är över 60 kB och listan för kapitel 16.6 skulle bli 760 kB. Mål: högst 15 kB per miniatyr och 300 kB totalt.
- [ ] Cirka 56 × 44 px till höger på raden. Rader utan figur ser ut som i dag.
- [ ] Prova först på en M0055M-tenta och ett seminarium.

**STOPP 2.** Eftersom bara en tredjedel av uppgifterna har en miniatyr kan listorna bli ojämna. Då stryks steget.

## Steg 5: Respons när något blir klart
Filer: `style.css`, `js/vyer/hem.js`, `js/vyer/kapitel.js`.

- [ ] Markören i "Hur gick det?" fylls på cirka 200 ms när man väljer. Statusen sparas direkt, och nästa klick behöver inte vänta.
- [ ] När en modul eller ett kapitel har bytt färgsteg sedan man senast såg kartan tonar rutan från den gamla färgen till den nya, en gång.
- [ ] Ingen annan ny rörelse.

## Steg 6: Kontroll
- [ ] Hem i alla nio lägen i tabellen, i 1280 och 390 px.
- [ ] Alla vyer i bredderna 320–1700, ljust och mörkt: ingen sidledsrullning, inget avklippt.
- [ ] Alla tester från steg 0 på nytt. Varje skillnad ska gå att förklara med en ändring i planen.
- [ ] Tangentbord, skärmläsartext, `prefers-reduced-motion` och inga konsolfel.
- [ ] Hjälptexten stämmer med det nya utseendet. `layout.md`, `PROGRESS.md` och `?v=` uppdaterade.

**STOPP 3.** Jonatan jämför före och efter. Först efter ett eget ja: `bygg_webb.py`, merge till `main` och publicering. Fram till dess rörs inte `docs/`.

## Agenter
| Del | Vem | Varför |
|---|---|---|
| Steg 1, 2, 3 och 5 | Jag, i ordning | Allt ändrar samma `style.css` och ska se ut som en helhet. Parallellt arbete skulle ge krockar och olika stil. |
| Steg 4, miniatyrerna | En agent, parallellt med steg 3 | Avgränsat och i egna filer. Skriver i scratchpad; jag granskar alla 55 och lägger in dem. |
| Steg 6, granskning | Två nya agenter som inte sett bygget: en för utseende i alla vyer, en för kod och tillgänglighet | Ser fel som den som byggt missar. De rapporterar bara; jag kontrollerar varje fynd och rättar. |

En commit per steg, så att varje del går att ångra för sig.

## Tidigare beslut som ändras
| Tidigare | Nu | Steg |
|---|---|---|
| Rubrik 32 px i alla vyer (S8) | Större rubrik på Hem | 1 |
| Dagens pass sist på mobil (S10) | Direkt under toppen | 1 |
| Jul och nyår i dämpad röd (2026-12-20) | Grå | 1 |
| Svartvita statusmarkörer | Blågröna | 2 |
| Varm, nästan vit bakgrund; mörkgrått mörkt läge | Kall ljusgrå; nästan svart | Visuellt språk |
| Figurerna i framstegsfärgen (S8) | Gråskala | Visuellt språk |
| Två vikter, 400 och 600 | Även 500 i menyn och listornas namn | Visuellt språk |
| Understruken aktuell sida i menyn | Platta | Visuellt språk |
| Exakt en huvudhandling per vy, svart kapsel (DESIGNLAG L2, S10) | Inga call to action-knappar, en neutral knappstil | Ny riktning |
| "x/y gjorda" i Uppgifter, antal och färgad procent i Tentan | Markörer; stapel och procent | 3 |
| Ingen rörelse vid statusval (DESIGNLAG §4) | Markören fylls, kartan tonar | 5 |

## Görs inte
- Glas, gradienter, fler färger eller poängjakt av typen streaks och badges.
- Ny uppställning i uppgiftsvyn eller tentaläget.
