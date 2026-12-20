# S7-plan – tentasidan M0068M

2026-12-19 · plan, beslut 1–3 tagna (se nedan). S7.1–S7.7 klara (se PROGRESS). Beslut 10 = Uppgifter, 11 = nej (Schema förblir platshållare).

## Beslut tagna (Jonatan 2026-12-19)
1. **Vägval: (a)** prototypens struktur med en rad överst (prövad i `../prototyp-toppnav/`).
2. **Färgskalan: B**, en accentfärg i ljushetssteg. Färgen väljs i S7.5.
3. **Hem: nej och nej.** Ingen huvudhandling, tidslinjen behålls. S7.3 krymper till Schema + det som rör kortramar/minikarta (frågas i S7.3).

Beslut 4–11 och A (Jonatan 2026-12-19, "gör så som agenten rekommenderar" för 4–9, A och färgen):
- **A.** Hem utan ramar, bara luft. **Inga föreläsningar** på sidan (Jonatan: irrelevanta; Schema blir hans eget pluggschema byggt på uppgifterna).
- **4.** Bakgrund #fafaf9 / #1c1c1e, --tertiar justeras så att AA håller. **5.** 17 px och spalt cirka 34rem i uppgift, lösning, strategi; formler till 44rem. **6.** Ingen glidning mellan uppgifter. **7.** Timern i minuter.
- **8.** Temavalet kvar, Auto standard. **9.** Vikt 600 på valt läge och 12 px i treemapen loggas som avsteg.
- **10.** "Uppgifter". **11.** Nej, Schema förblir platshållare.
- **Färg (S7.5):** blågrön (exemplet i C.1, HSL 190°), stegen räknas och kontrolleras med skript.

## Sammanfattning

**Rekommendation:** behåll prototypens *struktur* (Hem, riktigt Schema, Kapitel och Tentan som egna toppval, inget Källa·Kapitel·Tentan-val), men byt sidomenyn mot **en rad med fem ord överst**. Sidomenyn sparar inga klick (uppmätt), tar 240 px på dator och 193 px på mobil, syns hela tiden medan man räknar och bryter mot DESIGNLAG §5.5.

De fem viktigaste ändringarna:
1. Ny nav: **Hem · Kapitel · Tentan · Uppgifter · Schema** i en rad, som scrollar bort i uppgiftsvyn.
2. Hem svarar på "Vad ska jag göra nu?" (DESIGNLAG L1) med en huvudhandling i stället för tre kort med ramar.
3. Tillgänglighet: fokus flyttas vid vybyte, treemapens rutor blir länkar igen, poängfältet får ett namn, två kontrastfel rättas.
4. Lugnare plugg: ingen glidning mellan uppgifter, timern i minuter, radlängd 107 → cirka 72 tecken.
5. Färgskalan: ett **beslut** för dig – röd→grön (ditt beslut) eller en accentfärg i ljushetssteg (ditt nya dokument).

**7 faser** (S7.1–S7.7), stopp för OK efter varje. 11 beslut längst ned.

---

## 0. Hur siffrorna togs fram

Allt nedan är mätt eller räknat, inte uppskattat. Skript och bilder ligger i `C:\Users\jonat\AppData\Local\Temp\claude\s\981655590748\scratchpad\s7\`:

| Vad | Hur |
|---|---|
| Skärmbilder (132 st) | `gen.js` skriver steg för båda versionerna × ljust/mörkt × 1280×900 / 390×844; körda med respektive `test/klick.js`. Mappar `sida_light_1280\` … `proto_dark_390\`. Realistisk status satt (123 av 173 uppgifter, 1 sparad). Konsol: 0 fel i alla åtta körningar |
| Klick till mål | `matt.js`: klickar på riktiga element i sidan från startvyn och räknar klicken tills adressen är framme (loggar `mlog_*.txt`) |
| Krom, kontroller, tab-ordning | `matt.js`: synliga `a/button/summary/input` i första skärmen, h1:s läge, sidfotens läge, antal tabbstopp före `#app` |
| Radlängd | `rad.json`: spaltens bredd / medelteckenbredd (canvas `measureText` med sidans typsnitt) |
| Kontrast | `kontrast.js`: WCAG 2-formeln på färgerna i `style.css` |

## 1. STEG 0 – HIG, och hur den översätts till webb

Alla sidor gick att läsa (.md-versionerna): layout, typography, color, materials, accessibility, design-principles, samt sidebars, tab-bars, dark-mode, motion, buttons. **Ingen sida misslyckades.**

Principer jag utgår från (kort citat → vad det betyder här):

| HIG | Citat | På webben, här |
|---|---|---|
| Design principles · Agency | "Stay out of the way … get them directly to the task or content at hand." | Uppgiften och matten är innehållet. Allt annat ska vara borta när man räknar. |
| Design principles · Simplicity | "Simplicity isn't minimalism … keeps the important things close by and lets the others fall away." | Samma som DESIGNLAG §1: nerskalning är medel, inte mål. |
| Layout · Visual hierarchy | "Order content by relative importance … Use progressive disclosure." | Det första man ser ska vara det man oftast gör. |
| Sidebars | "A sidebar requires a large amount of vertical and horizontal space." · "Consider using a tab bar first." · "Consider letting people hide the sidebar … to reduce distraction." | Sidomeny bara om det finns fler toppval än en rad rymmer. Här finns fem. |
| Tab bars | "Use the appropriate number of tabs … easier to navigate among fewer tabs." · "Use single words whenever possible." · "Make sure the tab bar is visible when people navigate." | Fem korta ord i en rad (webbens motsvarighet till en tab bar). |
| Color | "Avoid using the same color to mean different things." · "Avoid relying solely on color …" | Rött = fel (DESIGNLAG §4) krockar med rött = 0 % i treemapen. |
| Accessibility | "Convey information with more than color alone … red-green". WCAG AA 4,5:1 upp till 17 pt. Kontroller 44×44 pt. "Be cautious with fast-moving … peripheral motion." | Kontrastkrav, fokus, tangentbord, ingen rörelse i ögonvrån. |
| Motion | "In apps, generally avoid adding motion to UI interactions that occur frequently." | Nästa uppgift är den vanligaste handlingen på sidan. |
| Dark Mode | "Avoid offering an app-specific appearance setting." · "strive for a contrast ratio of 7:1, especially in small text." | Tema-valet i Inställningar ifrågasätts (beslut 8). |
| Materials | "Don't use Liquid Glass in the content layer." · "Use Liquid Glass effects sparingly." | Inget glas, ingen blur. Det finns ingen i dag och planen lägger inte till någon. |
| Typography | "In general, avoid light font weights." · iOS standard 17 pt, macOS 13 pt. "Minimize the number of typefaces." | Ett typsnitt, 400/600. Brödtexten 15 px ligger mellan Mac och iPhone. |

Översättningen app → webb: *sidebar/tab bar* = huvudnaven; *Dynamic Type* = `rem` (DESIGNLAG L12); *system colors* = färgrollerna i `style.css`; *Reduce Motion/Transparency* = `prefers-reduced-motion` / `prefers-reduced-transparency`. Där HIG och DESIGNLAG säger olika saker gäller DESIGNLAG tills du beslutat (DESIGNLAG §0.3).

---

## DEL A – Vägval

### A.1 Mätt jämförelse

**Klick från startvyn till målet** (dator och mobil gav samma antal):

| Mål | sida/ (start: Källa) | Prototyp (start: Hem) |
|---|---|---|
| Öva ett kapitel (Kapitel → ruta → Öva det här kapitlet) | 3 | 3 |
| Hitta kapitel 15.5 | 2 | 2 |
| Starta en slumpad tenta (Tentan → Slumpa → Starta) | 3 | 3 |
| Starta tentan 27 aug | 3 | **4** (Alla uppgifter först) |
| Se schemat | 1 (platshållare) | 1 (riktigt) – och Hem visar nästa föreläsning med 0 klick |
| Inställningar | 1, men sidfoten ligger 1803 px ner på Källa (scroll) | 1, utan scroll |
| Återbesök, hitta kapitel | **1** (sida/ öppnar på senast valda sätt) | 2 (öppnar alltid på Hem) |

Ingen av dem har en väg till "fortsätt där jag var" eller "öva nästa" direkt från startvyn. **Båda bryter mot L1** ("Startvyn svarar på 'Vad ska jag göra nu?' direkt … utan scroll och utan klick").

**Krom och komplexitet:**

| | sida/ | Prototyp |
|---|---|---|
| Krom före innehållet, dator | 70 px rad överst | 240 px kolumn = 18,8 % av 1280 px bredd |
| Krom före innehållet, mobil 390 | 70 px | **193 px** (23 % av 844 px höjd, menyn bryts i 3 rader) |
| h1:s läge (dator / mobil) | 111 / 111 px | 42 / 234 px |
| Tabbstopp före innehållet, varje sida | 2 | 7 |
| Synliga kontroller i uppgiftsvyn, första skärmen | 7 | 13 |
| Kontroller utanför innehållet i uppgiftsvyn efter 1500 px scroll | 0 | 7 (hela sidomenyn) |
| Valnivåer ovanför första raden i Källa | 4 (nav, Källa·Kapitel·Tentan, källflikar, filter) | 3 (meny, källflikar, filter) |
| Synliga kontroller, Källa / Kapitel / Tentan | 52 / 33 / 16 | 57 / 38 / 18 |

**Fokus vid plugg (calm tech):** dokumentet säger "Gränssnittet ska ligga i periferin medan man pluggar". I sida/ scrollar naven bort när man läser uppgiften; i prototypen står sju menyval kvar i ögonvrån hela tiden (`sidomeny.css` rad 9: `position: sticky; height: 100vh`). HIG Sidebars föreslår själv att man ska kunna dölja den "to reduce distraction".

### A.2 Vad prototypen gör bättre
- Kapitel och Tentan är egna toppval: ett valsteg mindre, och URL:en och rubriken säger vad man ser (`h1` "Kapitel" i stället för "Uppgifter").
- Schemat är riktigt (ur kurs.json), inte en platshållare. sida/:s Schema-flik bryter i dag mot §2-prövningen: "Vad händer om den tas bort? Inget."
- Hem samlar tid kvar och nästa föreläsning.

### A.3 Vad prototypen gör sämre
- **Sidomeny är förbjuden** i DESIGNLAG §5.5 ("Inga hamburgermenyer och inga sidomenyer. Några få ord i en rad räcker.") och §8. Väljer du den krävs ett loggat avsteg (§10).
- Den kostar yta och tabbstopp (tabellen ovan) utan att spara ett enda klick.
- På mobil blir den tre rader menyknappar ovanför varje sida.
- Hem har kortramar (`sidomeny.css` rad 46, 73–78: `border` + `border-radius`), vilket DESIGNLAG §4 förbjuder ("Inga kortramar"), och ingen huvudhandling.
- Inställningar finns två gånger (sidomenyn och sidfoten).

### A.4 Rekommendation: struktur från prototypen, form från sida/

```
Hem    Kapitel    Tentan    Uppgifter    Schema          ← en rad, 15 px, scrollar bort
───────────────────────────────────────────────
HEM        Vad ska jag göra nu? (en huvudhandling, nästa föreläsning, dagar kvar)
KAPITEL    Vilka kapitel väger mest, och hur står jag till? (treemap, som i dag)
TENTAN     Hur står jag till på varje plats? (som i dag, Slumpa en tenta)
UPPGIFTER  Vilka tentor och seminarier finns, och hur långt har jag kommit? (dagens Källa)
SCHEMA     När är nästa föreläsning, och vad tar den upp? (prototypens lista)

Sidfoten:  Hjälp · Strategi · Inställningar · Sparad 14:32
```

**Menyordning och varför:** Hem först (startvyn). Kapitel och Tentan är de två dagliga vägarna in i övningen och står närmast. Uppgifter (per källa) används när man vill räkna en viss tenta. Schema används några gånger i veckan och står sist (L5: placering följer frekvens). Inställningar och Strategi används några gånger per termin och ligger i sidfoten (L5), inte i menyn.

**Namnet "Uppgifter"** i stället för "Alla uppgifter"/"Källa": HIG Tab bars "Use single words whenever possible", och fem ord måste rymmas på 320 px (prövas i S7.2).

**Kostnad** (filer i sida/, uppmätt i prototypen):
- Kopieras in: `kurs.js` (46 rader), `hem.js` (107, skrivs om), `schema.js` (42).
- Ändras: `index.html` (naven), `router.js` (`#/` → Hem, 3 rader i `tolka`), `vyer/uppgifter.js` (segmentet bort), `hjalp.js` (texten), `style.css` (Hem och Schema utan kortramar), `AI/layout.md` §1.
- Tester: bara `steg_tentalage.json` läser `.huvudnav` (2 ställen); övriga steg går direkt på adresser och påverkas inte.
- Beslut A och E (FUNKTIONER.md) ändras och loggas i PROGRESS.

**Risker:** (1) Fem ord på 320 px kan bli trångt – prövas först, och faller det bryts raden i två (inte i en meny). (2) Återbesök landar på Hem i stället för på senaste sättet (+1 klick till Kapitel); motvikten är att Hem ger nästa uppgift direkt. (3) "Uppgifter" och "uppgift" är nära varandra; alternativet är "Tentor" men det krockar med "Tentan".

**Om du ändå vill ha sidomenyn** (beslut 1): logga avsteget, visa den bara från 64rem bredd, använd raden ovan på mobil, och dölj den i uppgiftsvyn och tentaläget så att plugget får hela ytan (HIG Sidebars: "let people hide the sidebar … to reduce distraction"). Ta bort ikonerna och Inställningar ur menyn.

**Rakt ut om dina val:** sidomenyn känns som en app, men den ger inga kortare vägar här – den ger fler saker att titta på medan du räknar. Det som gjorde prototypen bra är strukturen, inte kolumnen.

---

## DEL B – Sida för sida

Varje punkt: **TA BORT / FÖRENKLA / FÖRTYDLIGA**, källa, motivering. *Förstagångsbesökare* (F) och *mitt i plugget* (P) anges där det skiljer.

### B.1 Huvudnav (`index.html` rad 17–22, `style.css` rad 123–135)
- **FÖRTYDLIGA** – Naven är den svagaste texten på sidan: 13 px i `--tertiar` (#767676, 4,54:1). Den viktigaste navigeringen ska inte se ut som en fotnot. Källa: HIG Layout "Order content by relative importance"; DESIGNLAG §4 tertiär roll = "statusrad, datum, legend". Gör den 15 px i `--tyst`, vald i `--text`.
- **TA BORT** – Schema-länken pekar på en platshållare (sida/). Källa: DESIGNLAG §2.2 och L6. (Försvinner om prototypens schema tas in.)
- **FÖRTYDLIGA** – Ingen "Hoppa till innehållet"-länk. Källa: HIG Accessibility "Let people use the keyboard alone to navigate". Med sidomenyn 7 tabbstopp före innehållet på varje sida.

### B.2 Hem (bara prototypen i dag; `prototyp-sidomeny/js/hem.js`, `sidomeny.css` rad 44–99)
- **FÖRTYDLIGA** – Ingen huvudhandling, så Hem svarar inte på "Vad ska jag göra nu?". Källa: DESIGNLAG L1, L2. *Förslag (ny sammansättning av befintlig logik, inte en ny funktion i datan):* en kapsel "Öva 16.5 Surfaces and Flux →" som tar första kapitlet i **Svagast först** (`kapitel.js` `lista()`) och startar som Öva det här kapitlet (`Bank.forstAttOva`). Beslut 3.
- **TA BORT** – Kortens ramar (`.hem-kort`, `.hem-tid`: `border` + `border-radius`) och "Öppna →" (hela kortet är redan en länk). Källa: DESIGNLAG §4 "Inga kortramar … gruppera med avstånd".
- **FÖRENKLA** – Tidslinjen: efter sista föreläsningen (17 dec) är den nästan bara historia, och på mobil kortas modulnamnen ("Partiella d…", `proto_light_390\hem.png`). Ersätt med en rad: "25 dagar kvar till tentan, ons 13 jan · nästa: fre 8 jan, Föreläsning 28, E231". Källa: DESIGNLAG §8 "Kalendervy när en lista räcker"; dokumentets forskningsrad om visuell komplexitet (Baughan, Reinecke m.fl.).
- **FÖRTYDLIGA** – Minikartans smala gröna remsa (modulen "Utanför") har bara `title` (`hem.js` rad 58). Källa: DESIGNLAG L4 "Inget som bara syns vid hover", §8 "Tooltips som enda förklaring". Ta bort rutor som är för små för text, eller låt kartan helt bort från Hem (Kapitel är ett klick bort).

### B.3 Kapitel (`vyer/kapitel.js`)
- **FÖRTYDLIGA** – Rutorna är `<a role="listitem">` (rad 37). Rollen skriver över länken, så en skärmläsare säger inte att de går att öppna. Källa: HIG Accessibility "Describe your app's interface … for VoiceOver"; DESIGNLAG L12 "Rätt semantik". Lägg `role="listitem"` på en omslutande `span`, eller ta bort listrollerna.
- **FÖRTYDLIGA** – Fokusringen (`style.css` rad 343, `--text` innanför rutan) har 2,03–2,62:1 mot de tre grönaste stegen i ljust tema (räknat). Krav 3:1 för grafik. Källa: HIG Accessibility "Strive to meet color contrast minimum standards"; DESIGNLAG L12 "fokus syns alltid". Dubbel ring (vit `box-shadow` innanför mörk `outline`).
- **FÖRENKLA** – Utfällt kapitels metarad säger andelen två gånger: "9 % av tentans vikt · 26 uppgifter · 40 % klart · 19 av 26 gjorda (6 själv, 13 med hjälp)" (rad 90). Behåll vikt och "19 av 26 gjorda (6 själv, 13 med hjälp)"; procenten står redan i rutan. Källa: HIG Design principles "Be concise".
- **FÖRTYDLIGA** – Kapitelnamnen är på engelska ("Triple Integrals") i ett svenskt gränssnitt. De kommer ur kursverktygets kurs.json, som sidan inte får ändra. Källa: DESIGNLAG §6 "Svenska", L9 "samma ord". Notering, ingen åtgärd utan ditt beslut.
- **FÖRENKLA** (sida/) – Tre valrader ovanför kartan (nav, Källa·Kapitel·Tentan, Karta·Svagast först). Med rekommenderad struktur blir det två.
- P: Bra som den är när man väl är i ett kapitel: Öva det här kapitlet är enda kapseln (L2).

### B.4 Tentan (`vyer/tentan.js`)
- **FÖRENKLA** – Tre rader förklaring överst vid varje besök (rad 78–80). Källa: DESIGNLAG §6 "Säg vad något är, förklara inte gränssnittet"; HIG Layout progressive disclosure. Korta till en rad ("Varje uppgift på sin plats hos Thomas.") och lägg resten i Hjälp.
- **FÖRTYDLIGA** – Vald rad (`.prad.vald`, `style.css` rad 380) och hovrad har `--tertiar` på `--yta`: 4,09:1 (räknat), under AA. Gäller också `.krad.vald` (rad 358) och `.trad:hover`/`.urad:hover` (rad 286). Källa: HIG Accessibility 4,5:1; DESIGNLAG L12. Mörka `--tertiar` till #707070 eller använd `--tyst` på ytan.
- **FÖRENKLA** – Plats 3 utfälld är 40 rader + 21 hopfällda (`sida_dark_1280\tentan-3.png`). Grupperna finns redan; ingen åtgärd, men "Öva uppgift 3" är rätt huvudväg (L2).
- I rekommenderad struktur: Slumpa en tenta kan bli vyns kapsel när ingen plats är utfälld (L2: en huvudhandling per vy), och textlänk när en plats är öppen (som i dag).

### B.5 Uppgifter (dagens Källa; `vyer/kalla.js`)
- **TA BORT** (sida/) – `h1` "Uppgifter" upprepar navens ord; i rekommenderad struktur heter sidan det den visar. Källa: HIG Design principles "Be concise".
- **FÖRENKLA** – AI-tentornas fulla namn "Övningstenta A – Flervariabelanalys (M0068M)" i översikten; `Delar.tillfalleKort` finns redan. Märkningen "inte en riktig tenta" behålls (databasen kräver den).
- **FÖRENKLA** – Ett tillfälles beskrivning, t.ex. "Uppgifterna finns både i klassrummets fil och i LTU-arkivets kopia (identiska)" (rad 74), är databasens anteckning, inte något studenten behöver. Källa: DESIGNLAG §2.1. *Förslag:* visa bara beskrivningen för seminarier, där den säger innehållet.
- **FÖRTYDLIGA** (F) – Sidfoten med Inställningar ligger 1803 px ner (dator) och 2187 px (mobil). Ingen åtgärd: L5 säger att sällan använt ska ligga där.

### B.6 En uppgift (`vyer/uppgift.js`) – den viktigaste vyn
- **FÖRENKLA** – Radlängden är **107 tecken** (704 px spalt, 15 px text). Dokumentet: 60–75 tecken; DESIGNLAG §4 sätter bara "högst cirka 44rem". Förslag: brödtext 17 px och textspalt 34rem ≈ 73 tecken, medan display-formler får gå till 44rem (DESIGNLAG L7 "låt breda formler gå bredare än textspalten"). Beslut 5. Källa: dokumentets typografirad; HIG Typography iOS standard 17 pt.
- **FÖRENKLA** – Källan står två gånger: kontextraden "← Tillbaka · Tenta 27 aug 2026" och metaraden "Tenta 27 aug 2026 · 5 p · …" (rad 11, 133). När man kom från tillfället räcker kontextraden. Källa: HIG "Be concise".
- **TA BORT** (prototypen) – Sidomenyn i uppgiftsvyn (A.1: 13 i stället för 7 kontroller, 7 kvar efter scroll). Källa: dokumentets riktlinje "Gränssnittet nästan försvinner medan man pluggar"; HIG Agency "Stay out of the way".
- **FÖRTYDLIGA** (mobil) – Breda formler scrollas i sidled utan att det syns att de fortsätter (`sida_light_390\tl-genomgang.png`: "2 + 2x" klipps). Beslut från S5 behålls (scroll, inte klipp), men lägg en diskret skuggkant i scrollriktningen. Källa: HIG Layout "Differentiate controls from content"; DESIGNLAG L7.
- **FÖRENKLA** – Glidningen mellan uppgifter (Nästa, ← →): `router.js` rad 80–94 animerar varje byte. Källa: HIG Motion "avoid adding motion to UI interactions that occur frequently"; DESIGNLAG §4 "Ingen rörelse på frekventa interaktioner". Behåll glidningen bara när man går in i eller ut ur en uppgift. Beslut 6.
- P: Lösningen dold, statusknappar, en kapsel (Nästa) – stämmer med L2, L3.

### B.7 Tentaläget (`vyer/tentalage.js`)
- **FÖRTYDLIGA** – Poängfältet saknar namn: `<input id="tl-poang">` har bara `aria-describedby` (rad 149). En skärmläsare säger "redigera text, av 5 p". Lägg `aria-labelledby="poang-rubrik"`. Källa: HIG Accessibility (VoiceOver); DESIGNLAG L12 "Etiketter syns alltid".
- **FÖRENKLA** – Timern byter siffra varje sekund (rad 47, 248) i ögonvrån i fem timmar. Visa "Kvar 4 h 59 min" och uppdatera per minut. Källa: dokumentets riktlinje "Inget rör sig om inte användaren själv har startat det"; HIG Accessibility "reducing automatic and repetitive animations, including … peripheral motion"; DESIGNLAG §8 "Stor nedräkningsklocka". Beslut 7.
- **FÖRTYDLIGA** – Genomgångens huvudrad bryts: "Avsluta genomgången" hamnar ensam på en egen rad (dator och mobil, `tl-genomgang.png`), och raden (50rem) är bredare än uppgiften (44rem) så att Nästa och Avsluta inte linjerar. Källa: HIG Layout "Align elements to make them easier to scan". Kortare resultattext ("0 av 30 p · 0 av 6 ifyllda") och samma bredd som innehållet.
- P: Fokusläget fungerar som det ska: ingen nav, ingen sidfot, inga lösningar (DESIGNLAG §5.2). Gäller båda spåren.

### B.8 Schema
- sida/: **TA BORT** platshållaren eller ersätt med prototypens lista (beslut 11).
- Prototypen (`js/schema.js`): **FÖRENKLA** – Listan börjar vecka 45 och nästa föreläsning står längst ned (1600 px ner på dator). Visa från innevarande vecka; tidigare veckor hopfällda (`<details>`). Källa: DESIGNLAG L1 (vyns fråga), L8.
- Prototypen: **FÖRTYDLIGA** – "Nästa" är en mörk kapsel (`sidomeny.css` rad 111), samma utseende som en huvudhandling men den går inte att klicka. Källa: DESIGNLAG §4 "Huvudhandling: en mörk kapsel … Bara en per vy"; HIG Color "Avoid using the same color to mean different things". Ersätt med fet rad (finns redan) och ordet "nästa" i tyst text.

### B.9 Inställningar (`vyer/installningar.js`)
- **FÖRTYDLIGA** – "← Tillbaka" utan namn (rad 75, samma i `strategi.js` rad 13). Källa: DESIGNLAG L9. Visa vart man kommer.
- **FÖRENKLA** – Raden "123 av 173 uppgifter har status (…)" är 15 px tyst medan alla andra förklaringar är 13 px. Källa: HIG Typography "maintain the relative hierarchy". Samma storlek som `.inst-hjalp`.
- **Tema-valet:** HIG Dark Mode säger "Avoid offering an app-specific appearance setting"; DESIGNLAG §4 kräver att man kan välja manuellt; dokumentet säger "Följ systemets ljust/mörkt". Beslut 8.
- Prototypen: **TA BORT** Inställningar ur sidomenyn (finns i sidfoten). Källa: DESIGNLAG L5.

### B.10 Strategi (`vyer/strategi.js`)
- **FÖRENKLA** – 109 tecken per rad, 4174 px lång sida. Samma spaltändring som B.6.
- *Förslag (ny funktion, inte begärd):* en rad med de 15 rubrikerna överst som länkar till blocken. Källa: HIG Layout progressive disclosure. Görs bara om du vill.

### B.11 Hjälprutan (`hjalp.js` rad 11–19)
- **FÖRTYDLIGA** – Texten beskriver Källa · Kapitel · Tentan. Skrivs om efter strukturbeslutet (L9 samma ord).
- Modal är tillåten här (DESIGNLAG §8: "En kort hjälpruta första gången räcker"). Fokus läggs på Kom igång, Esc stänger – rätt.

### B.12 Sidfoten (`delar.js` rad 224–239)
- **TA BORT** – "Uppgiftsbanken byggd 2026-12-19" (rad 238). Kräver ingen handling. Källa: DESIGNLAG L5 "Där syns bara sådant som kräver handling just nu". Flytta till Inställningar › Din data.
- Behåll "Sparad i webbläsaren 14:32" (L6 "Verktyget bevisar att det har sparat").

### B.13 Tvärs över vyerna: tillgänglighet
- **FÖRTYDLIGA** – Vid vybyte flyttas inte fokus (`router.js` `rendera`, rad 51–69). Den klickade länken försvinner och fokus hamnar på `body`; en skärmläsare säger inget om den nya sidan. Flytta fokus till `#app` (har redan `tabindex="-1"`, `style.css` rad 98) när vyn byts, men inte när något fälls ut på plats (DESIGNLAG §5.8). Källa: HIG Accessibility "Full Keyboard Access", VoiceOver; DESIGNLAG L12.
- Konsol: 0 fel i alla 8 bildkörningar och 4 mätkörningar. Ingen sidledsscroll på 390 px (scrollWidth = 390 i alla vyer).

---

## DEL C – Tvärgående

### C.1 Färgsystemet – BESLUT för dig (beslut 2)

**Läget i dag:** `--status-1..5` går röd → brun → oliv → mörkgrön → grön (`style.css` rad 23–27). Beslutat av dig 2026-12-19; layout.md §3.1 loggar att rött här är ett undantag från DESIGNLAG.

Uppmätt:
- Alla steg klarar vit text: 5,06–8,59:1 (ljust), 4,81–6,33:1 (mörkt). Kommentaren i `style.css` stämmer.
- Stegen skiljer sig nästan bara i **kulör**, knappt i ljushet: relativ luminans 0,157 → 0,072 (ljust) och 0,168 → 0,116 (mörkt). Kontrasten mellan 0 % och 100 % är **1,70:1 (ljust) och 1,31:1 (mörkt)**. För den som inte skiljer rött från grönt (ungefär 8 % av män, enligt dokumentet) ser hela kartan nästan lika ut. Procenten i rutan räddar L12, men färgen gör inget jobb för dem.
- En ny profil gör hela kartan röd: det första en förstagångsbesökare ser är "fel/varning" över hela skärmen.

| | A. Behåll röd → grön | B. En accentfärg i ljushetssteg (dokumentet) | C. Kulör kvar, ljushet spridd |
|---|---|---|---|
| För | Ditt beslut; röd = svag läses snabbt; redan byggt och testat | "Mer är mer" läses direkt; fungerar utan färgseende; rött blir fritt för fel (DESIGNLAG §4, HIG Color "same color … different things"); lugnare första intryck | Behåller röd–grön-intuitionen men stegen skiljs också i ljushet |
| Emot | 1,31–1,70:1 mellan ändarna; rött betyder två saker; en ny profil är helt röd | Svagt läge syns mindre "larmande" (kan vara en nackdel om du vill bli väckt); text i rutan måste växla mörk/vit vid steg 4 | Rött betyder fortfarande två saker; mest jobb att trimma |

Exempel på B (blågrön, HSL 190°, räknat – **bara ett exempel**, färgen väljer du):
- Ljust tema #e7edef → #b3d4db → #6bb8c7 → #298fa3 → #116374. Mörk text klarar steg 1–4 (14,72 / 11,07 / 7,71 / 4,60:1), vit text steg 5 (6,86:1).
- Mörkt tema #2b383b → #32565d → #327785 → #35a0b6 → #4ec2da. Ljus text steg 1–2, mörk text steg 4–5. **Steg 3 klarar ingen av dem (4,17 / 3,54:1) och måste justeras** – därför ska färgerna valideras med skript i S7.5, inte väljas på känn.
- Steg 1 mot bakgrunden är bara 1,13:1; rutan syns ändå tack vare 2 px mellanrum, men 0 % blir mycket ljust. Det är meningen enligt dokumentet ("ljus och blek").
- Staplarna i Tentan: själv = mörkaste steget, med hjälp = mittsteget, inte klarad = `--tyst` grå (⊗ finns kvar i listorna som form).

**Mitt förslag:** B, eftersom ditt nya dokument och HIG Color pekar dit och siffrorna ovan visar att dagens skala knappt bär information utan färgseende. Men det är ditt beslut från i morse som ändras, så jag bygger inget innan du sagt till.

### C.2 Bakgrund (beslut 4)
I dag ren vit #ffffff och #161616. Dokumentet: "Inte ren vit på ren svart … Bruten vit och djupt grå är lugnare."

Förslag (räknat):
- Ljust #fafaf9: `--text` 16,66:1, `--tyst` 5,10:1, men `--tertiar` #767676 sjunker till **4,35:1 (under AA)** → justeras till #707070 (4,74:1).
- Mörkt #1c1c1e (HIG Color, iOS "Gray (6)" mörkt: R-28 G-28 B-30): `--text` 13,89:1, `--tyst` 6,99:1, `--tertiar` 5,26:1.
- `--yta`, `--yta-grupp`, `--kontroll` flyttas lika mycket så att skillnaderna står kvar.
- HIG Dark Mode vill ha 7:1 för liten text med egna färger; `--tyst` mörkt klarar det (6,99 → justera till 7), ljust gör det inte (5,10). DESIGNLAG kräver AA (4,5:1). Jag föreslår AA som krav, 7:1 där det går utan att hierarkin försvinner.

### C.3 Typografi och radlängd
- Uppmätt: uppgiftstexten 107 tecken/rad, strategin 109 (dator, 704 px / 6,6 px per tecken); på mobil cirka 54 (358 px spalt). Dokumentet: 60–75. Förslag i B.6 (beslut 5).
- Storlekar som faktiskt används (räknat i Kapitel-vyn): 12, 13, 15, 20, 32 px. DESIGNLAG §4: "13 (liten), 15 (bas), 32 (sidrubrik)". 12 px (`--storlek-minst`, 43 ställen i treemapen) och 20 px (`h2` i utfällt kapitel, hjälpen) är tysta avsteg. Förslag: logga 12 px som avsteg för treemapens rutor (de är små), gör 20 px till 15 px fet eller logga det. Källa: DESIGNLAG §0.3 "Avsteg … aldrig tysta".
- Vikt 600 används också på valda flikar, valt segment, valt statusval, `tm-nr`, `strategi-titel`, `tl-namn` (uppmätt). DESIGNLAG §4: "Vikt 600 används bara för sidrubriken (h1) och modulrubriker." Valt läge behöver synas utan färg (L12), så det är rimligt – men loggas (beslut 9).
- Inga tunna vikter (HIG Typography "avoid light font weights"): uppfyllt, 400 är lägst.

### C.4 Rörelse
| Vad | I dag | Förslag | Källa |
|---|---|---|---|
| Vybyte lista ↔ uppgift | glider 180 ms, 1,5rem | behåll (visar var man kom ifrån) | DESIGNLAG §4 Rörelse |
| Uppgift → uppgift (Nästa, ← →) | glider varje gång | ingen rörelse | HIG Motion "frequently"; DESIGNLAG §4 |
| Utfällning (kapitel, plats, details) | ingen; `--utfallning: 200ms` (rad 58) används inte | **TA BORT** variabeln; låt utfällningen vara direkt | DESIGNLAG §2.2 |
| Scroll till utfällt kapitel | `smooth`, `auto` vid reducerad rörelse | behåll | |
| Timer | varje sekund | varje minut | B.7 |
| `prefers-reduced-motion` | stänger av allt (rad 506–509) | behåll | HIG Accessibility |
| `prefers-reduced-transparency` | inget genomskinligt finns (bara hjälpens mörka bakgrund, ingen blur) | inget att göra; lägg inte till glas | HIG Materials; DESIGNLAG §4 |

### C.5 DESIGNLAG-krav som måste hållas genom S7
L1 (en fråga per vy), L2 (en kapsel per vy), L3 (lösning dold, tentaläget skyddat), L4 (44 px klickytor, inget bara på hover), L6 (inga platshållare), L8 (fäll ut under raden), L9 (samma ord), L12 (AA, fokus, tangentbord), §5.2 fokusläge, §5.4 URL:en speglar var man är, §5.8 rita bara om det som ändrats, §9 checklistan. Avsteg som planen kräver eller hittat, och som ska loggas: sidomeny (om beslut 1 = sidomeny), 12 px, vikt 600 på valt läge, ev. brödtext 17 px.

---

## DEL D – Plan

### D.1 Alla ändringar, rangordnade efter effekt / insats

| # | Ändring | Effekt | Insats | Fas |
|---|---|---|---|---|
| 1 | Fokus till `#app` vid vybyte | Hög (skärmläsare, tangentbord) | Liten (`router.js`, ~5 rader) | S7.1 |
| 2 | Treemapens `role="listitem"` på länken | Hög | Liten (`kapitel.js` rad 37) | S7.1 |
| 3 | Poängfältets namn | Medel | Liten (`tentalage.js` rad 149) | S7.1 |
| 4 | `--tertiar` på `--yta` 4,09 → ≥4,5 | Medel | Liten (`style.css`) | S7.1 |
| 5 | Dubbel fokusring i treemapen | Medel | Liten (`style.css` rad 343) | S7.1 |
| 6 | Hoppa till innehållet | Medel | Liten (`index.html`, `style.css`) | S7.1 |
| 7 | Tillbaka med namn (Inställningar, Strategi) | Låg | Liten | S7.1 |
| 8 | Nav: fem ord i en rad, Schema riktigt, segmentet bort | Hög | Medel (6 filer) | S7.2 |
| 9 | Naven 15 px, `--tyst` | Medel | Liten | S7.2 |
| 10 | Hem: huvudhandling, nästa föreläsning, dagar kvar, inga kortramar | Hög | Medel (`hem.js` ny version) | S7.3 |
| 11 | Schema från innevarande vecka, "Nästa" utan kapsel | Medel | Liten | S7.3 |
| 12 | Ingen glidning mellan uppgifter | Medel | Liten (`router.js`) | S7.4 |
| 13 | Timer i minuter | Medel | Liten (`tentalage.js`) | S7.4 |
| 14 | Textspalt 34rem, 17 px, formler till 44rem | Hög (läsning i timmar) | Medel (`style.css`, prövas mot 173 uppgifter) | S7.4 |
| 15 | Scrollkant på breda formler (mobil) | Låg | Liten | S7.4 |
| 16 | Färgskalan (beslut 2) | Hög om B | Medel (`style.css`, `kapitel.js`/`tentan.js` textfärg per steg, legend) | S7.5 |
| 17 | Bakgrund bruten vit / djupt grå | Medel | Liten (`style.css` variabler) | S7.5 |
| 18 | Tentan: förklaringen till en rad | Medel | Liten | S7.6 |
| 19 | Kapitel: metaraden utan dubbel procent | Låg | Liten | S7.6 |
| 20 | Uppgift: källan en gång | Låg | Liten | S7.6 |
| 21 | AI-tentornas korta namn i översikten | Låg | Liten | S7.6 |
| 22 | Tillfällets databasanteckning bort (förslag) | Låg | Liten | S7.6 |
| 23 | Sidfoten utan byggdatum | Låg | Liten | S7.6 |
| 24 | Genomgångens huvudrad | Låg | Liten | S7.6 |
| 25 | Hjälptexten efter ny struktur | Medel | Liten | S7.6 |
| 26 | Typskalan och vikt 600 loggade | Låg | Liten (dokument) | S7.7 |
| 27 | `--utfallning` bort | Låg | Liten | S7.7 |
| 28 | DESIGNLAG §9 på alla vyer (från PROGRESS S7) | Hög | Medel | S7.7 |

S7.1 kommer först för att den är oberoende av alla beslut, liten och rättar verkliga fel.

### D.2 Faserna

Gemensamt för varje fas: `?v=` byts i `index.html`, ny `test/steg_s7_N.json`, hela regressionen (`test_bank.js`, alla `steg_*.json`, `konsol.ps1`) körs, skärmbilder i båda temana på 1280 och 390 px (320 px i S7.2 och S7.7), en rad i PROGRESS, **stopp för ditt OK**.

**S7.1 Tillgänglighet och kontrast** (oberoende av besluten)
- Innehåll: #1–#7.
- Filer: `js/router.js`, `index.html`, `style.css`, `js/vyer/kapitel.js`, `js/vyer/tentalage.js`, `js/vyer/installningar.js`, `js/vyer/strategi.js`.
- Test: efter vybyte är `document.activeElement === #app`, men inte efter utfällning; Tab från adressfältet når "Hoppa till innehållet" först och sedan innehållet; rutorna saknar `role` på `<a>`; poängfältet har namn (`aria-labelledby`); `kontrast.js` kopieras till `test/` och körs mot `style.css` (alla textpar ≥4,5:1, fokusring ≥3:1 mot alla fem steg); tangentbord: hela flödet Källa → uppgift → status → Nästa utan mus.
- Stopp.

**S7.2 Navigationen** (efter beslut 1, 11)
- Innehåll: #8, #9. Nav Hem · Kapitel · Tentan · Uppgifter · Schema; `#/` och `#/hem` → Hem (tillfälligt prototypens Hem, ombyggt i S7.3); `#/uppgifter` utan sätt → Uppgifter (källa); segmentet och `h1` "Uppgifter" bort; `kurs.js` och `schema.js` in; layout.md §1 och FUNKTIONER beslut A/E uppdaterade; beslutet loggat.
- Filer: `index.html`, `js/router.js`, `js/vyer/uppgifter.js`, nya `js/kurs.js`, `js/vyer/hem.js`, `js/vyer/schema.js`, `style.css`, `AI/layout.md`, `PROGRESS.md`.
- Test: `matt.js`-vägarna igen (samma eller färre klick än i A.1); naven en rad på 390 och 320 px utan sidledsscroll (`scrollWidth`); `aria-current` rätt i alla vyer, också uppgift (följer `fran`); tentaläget döljer naven (`steg_tentalage.json` uppdaterad); gamla adresser `#/uppgifter/kapitel/15.5` fungerar.
- Stopp.

**S7.3 Hem och Schema** (efter beslut 3)
- Innehåll: #10, #11. Hem: en kapsel (om beslut 3 = ja), en rad med dagar kvar och nästa föreläsning, eventuellt minikartan utan ramar; inga kortramar. Schema från innevarande vecka, äldre hopfällda.
- Filer: `js/vyer/hem.js`, `js/vyer/schema.js`, `style.css`.
- Test: Hem med `PROTO_IDAG`-motsvarighet före kursstart, mitt i, efter sista föreläsningen, tentadagen och efter tentan (L11: "inga negativa dagar"); ny profil (inget gjort) och allt gjort själv (L11); kapseln leder till samma uppgift som Svagast först → Öva det här kapitlet; skärmläsartext för minikartan.
- Stopp.

**S7.4 Lugnare plugg** (efter beslut 5, 6, 7)
- Innehåll: #12–#15.
- Filer: `js/router.js`, `js/vyer/tentalage.js`, `style.css`.
- Test: Nästa/← → startar ingen `startViewTransition` (räkna anrop), lista → uppgift gör det; timern ändras en gång per minut (läs texten två gånger med 2 s mellanrum: samma); radlängd mätt igen (mål 65–75); svep över alla 173 uppgifter med lösningen öppen: 0 KaTeX-fel, ingen formel bredare än 44rem utan scroll, ingen sidledsscroll på 320 px.
- Stopp.

**S7.5 Färg och bakgrund** (efter beslut 2, 4)
- Innehåll: #16, #17. Nya värden för `--bg`, `--yta*`, `--tertiar`, `--status-*` (och `--status-text` per steg om B).
- Filer: `style.css`, `js/vyer/kapitel.js` (textfärg per steg), `js/vyer/tentan.js` (stapel, legend), `layout.md` §3.1.
- Test: `test/kontrast.js` för alla par i båda temana (text ≥4,5, grafik ≥3, fokus ≥3); bilder av Kapitel och Tentan med ny profil, halvvägs och allt klart; en bild i gråskala (CSS `filter: grayscale(1)`) som visar att stegen skiljs utan färg.
- Stopp.

**S7.6 Text och innehåll**
- Innehåll: #18–#25.
- Filer: `js/vyer/tentan.js`, `kapitel.js`, `uppgift.js`, `kalla.js`, `tentalage.js`, `js/delar.js`, `js/hjalp.js`, `installningar.js`.
- Test: textkontroller i steg-filen (de nya raderna står där de ska); regression `steg_kalla`, `steg_kapitel`, `steg_tentan` (de läser texter).
- Stopp.

**S7.7 DESIGNLAG §9 på alla vyer** (det som stod för S7 i PROGRESS)
- Innehåll: #26–#28. Checklistan i §9 bockad för Hem, Kapitel (+utfällt), Tentan (+utfälld plats), Uppgifter, ett tillfälle, Sparade, en uppgift med lösning, tentalägets start, pågående tenta, genomgång, Schema, Strategi, Inställningar, Hjälp, sidfot: 320 px utan sidledsscroll, tangentbord, fokus synligt, båda temana, 0 konsolfel, all matte renderar, kanttillstånden i L11. Avstegen loggade i PROGRESS (beslut).
- Filer: `PLAN.md` (S7 → klar), `PROGRESS.md`, `AI/layout.md`, ev. `test/steg_s7_7.json`.
- Test: `konsol.ps1` på alla adresser; svep över 173 uppgifter, 24 tillfällen, 26 kapitel, 7 platser (som S7a).
- Stopp.

Gäller du "där vi var" i stället (beslut 1): S7.2 krymper till #9 och att ta bort Schema-fliken eller fylla den; S7.3 utgår; resten är samma. Gäller sidomenyn: S7.2 får dessutom brytpunkt 64rem, dold meny i uppgiftsvyn och tentaläget, rad på mobil, och avsteget loggas.

---

## Beslut Jonatan behöver ta

1. **Vägval.** (a) Prototypens struktur med en rad överst, (b) sidomenyn (avsteg från DESIGNLAG §5.5), (c) där vi var. *Förslag: (a).*
2. **Färgskalan.** (A) röd → grön som i dag, (B) en accentfärg i ljushetssteg, (C) kulör kvar men ljusheten spridd. Om B: vilken färg? *Förslag: B; färgen väljer du, jag räknar fram stegen.*
3. **Hem:s huvudhandling** "Öva [svagaste kapitlet] →" (förslag, byggd av Svagast först + Öva det här kapitlet), och tidslinjen ersatt av en rad. *Förslag: ja och ja.*
4. **Bakgrund** #fafaf9 / #1c1c1e (och `--tertiar` #707070). *Förslag: ja.*
5. **Läsytan:** brödtext 17 px och spalt 34rem i uppgift, lösning och strategi; formler till 44rem. Ändrar DESIGNLAG §4 (15 px). *Förslag: ja.*
6. **Ingen glidning** mellan uppgifter (Nästa, ← →). *Förslag: ja.*
7. **Timern** i minuter. *Förslag: ja.*
8. **Tema-valet** i Inställningar: HIG avråder, DESIGNLAG kräver. *Förslag: behåll, med Auto som standard.*
9. **Vikt 600 på valt läge och 12 px i treemapen**: logga som avsteg eller ändra koden. *Förslag: logga.*
10. **Namnet** på källvyn: "Uppgifter" (förslag), "Alla uppgifter" eller "Källa".
11. **Schema:** prototypens riktiga lista ersätter platshållaren (ändrar beslut E). *Förslag: ja, från innevarande vecka.*
