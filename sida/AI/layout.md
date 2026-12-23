# Tentasidan M0068M – layout och navigering

> Beskriver **vilka vyer som finns och vad som visas var**. **Hur** saker ser ut och beter sig styrs av `DESIGNLAG.md` (kopierad oförändrad från kursverktyget), som alltid gäller. Säger de emot varandra: fråga Jonatan.
>
> Underlag: Jonatans beslut A–F i `FUNKTIONER.md` (2026-12-19). Det som inte nämns där fungerar **som på den gamla tentasidan** (`Documents/tentor/sida`), anpassat till M0068M.
>
> Status: **utkast**. Det som är markerat *(öppet)* är inte bestämt.

---

## 0. Grundidén

**En sida för att öva på alla uppgifter som finns till M0068M-tentan: Thomas tentor, M0055M-tentorna, seminarierna och AI-tentorna.** Man väljer hur man vill se uppgifterna, räknar en, tittar på facit och markerar hur det gick.

Innehållet kommer från uppgiftsdatabasen (`../dist/uppgiftsbank.js`). Sidan läser den och ändrar den aldrig.

**Skal och ark (riktning c, Jonatan 2026-12-20 "ser bra ut, genomför"):** samma skal överallt: naven och sidfoten på bakgrunden, sidan 72rem. Varje vy utom uppgiftsvyn och tentaläget står på ett ark (`main` med ram, rundning och svag skugga, `--ark-yta` #f3f3f2 / mörkt #343437 för rutor i arket). h1 är 32 px på alla vyer (26 px under 40rem) med ett hårstreck under. Uppgiftsvyn och tentaläget har kortet och panelen (§5, §6) i stället för arket. På mobil går arket kant i kant. **S10 (Jonatan 2026-12-23):** arket använder hela skalets bredd i alla vyer utan högerkolumn; Hem har arket och en högerkolumn med dagens schema.

---

## 1. Informationsarkitektur

Ändrad i S7.2 (2026-12-19, AI/S7-plan.md beslut 1 och 10): prototypens struktur med en rad överst, inte sidomeny.
Före S7.2 var det två ord (Uppgifter, Schema) och valet Källa · Kapitel · Tentan överst i Uppgifter.

```
┌──────────────────────────────────────────────────────┐
│  Hem   Kapitel   Tentan   Uppgifter   Schema          │   ← huvudnav, scrollar bort, döljs i tentaläget
└──────────────────────────────────────────────────────┘

  HEM        → startvy (#/ och #/hem). Tidslinje (från Repetition, dagen efter modul 5, till tentan: en linje där dagar som varit fylls i, helger diskret mörkare, jul och nyår i dämpad röd med namnet under, ett glapp före varje måndag, Idag, Tenta; Jonatan 2026-12-20, andra varvet. Inga föreläsningar, S7.3) och förenklad treemap per modul, med "Modul N" överst i varje block (Jonatan 2026-12-20). "Idag" står till höger om strecket, efter 70 % till vänster, de sista 14 % bara ett kort streck; på tentadagen inget (S7.7).
               Ingen huvudhandling (beslut 3, 2026-12-19).
  KAPITEL    → #/uppgifter/kapitel   (treemapen, §3)
  TENTAN     → #/uppgifter/tentan    (platserna, §4)
  UPPGIFTER  → #/uppgifter/kalla     (per källa, §2)
  SCHEMA     → platshållare (beslut E står kvar, beslut 11 = nej 2026-12-19). Tänkt som pluggschema, inte föreläsningar.

  Strategi · Inställningar · Hjälp → från sidfoten
```

| Vy | Frågan den besvarar (DESIGNLAG L1) |
|---|---|
| Hem | *Hur långt är det kvar, vad kommer härnäst, och hur står jag till per modul?* |
| Kapitel | *Vilka kapitel är viktigast på tentan, och hur står jag till i dem?* |
| Tentan | *Hur står jag till på varje plats på tentan?* |
| Uppgifter | *Vilka tentor och seminarier finns, och hur långt har jag kommit i var och en?* |
| Schema | Som Idag i gamla tentaappen: en dag i taget med pilar, Nu · Pass med Starta, Repetera automatiskt, Visa hela schemat (js/vyer/schema.js) |

Adresserna `#/uppgifter/<sätt>` är kvar så att gamla länkar fungerar; `#/uppgifter` går till Uppgifter (källa). Ordet i raden som lyser följer var man kom ifrån, också inne i en uppgift (`fran=kapitel:…` → Kapitel, `plats:…` → Tentan, annars Uppgifter). Det sparade valet "visning" används inte längre.

---

## 2. Uppgifter · Källa (det som var Bank)

### 2.1 Översikten
Filter som textflikar överst: **Alla · Thomas · M0055M · Seminarier · AI-tentor · Sparade**.

En rad per tillfälle (tenta, seminarium eller AI-tenta), grupperade per kategori i kategorins ordning:

```
Thomas tentor
  ○ 29 maj 2026                             2/6 gjorda   →
  ○ 27 aug 2026                             0/6 gjorda   →
M0055M
  ○ 9 jan 2024                              0/7 gjorda   →
  …
  ○ 13 jan 2026          ingen lösning · 0/7 gjorda      →
Seminarier
  ○ PS1 · Kurvor, nivåytor, gradient …      0/12 gjorda  →
AI-tentor
  ○ Övningstenta A           inte en riktig tenta · 0/6  →
```

- **AI-tentorna märks alltid** "inte en riktig tenta" (databasen kräver det).
- Raden visar lösningens slag när den inte är fullständig, ur `losning_typ`: "bara svar", "svar och skisser" eller "ingen lösning".
- **Sparade** listar bokmärkta uppgifter, senast sparad först (som förut).

### 2.2 Ett tillfälle
Som `vyTenta` på den gamla sidan: rubrik, typ och poäng, länkar till original-PDF:erna och uppgifterna i ordning, en rad var med status, nummer, titel och kapitel.

- Huvudhandling: **Skriv som tenta** (tentor och AI-tentor). Seminarier har ingen huvudhandling i den här vyn, och listan är huvudsaken där.
- M0072M-alternativet visas under 29 maj 2026 som "Alternativ uppgift 6 (M0072M)".
- Nästa och Föregående i en uppgift går inom tillfället.

---

## 3. Uppgifter · Kapitel (treemap, beslut C)

### 3.1 Treemapen
En treemap med en ruta per Adams-kapitel. **Rutans yta visar hur mycket kapitlet förekommer på tentan.**

**Vikt** per kapitel = summan över alla uppgifter som har kapitlet, av *ursprungsvikt × rollvikt*:

| | Vikt |
|---|---|
| Uppgift från Thomas tentor | 3 |
| Alla andra uppgifter (M0055M, seminarier, AI) | 1 |
| Kapitlet är uppgiftens huvudkapitel | × 1 |
| Kapitlet är ett också-kapitel | × 0,5 |

Vikterna är konstanter i koden (backend.md §4). Med dagens data får 26 av 32 kapitel en ruta. De största är 13.7, 15.5 och 15.2.

Varje ruta visar:
- kapitelnummer och kapitlets namn (namnet förkortas eller döljs om rutan är liten, men det står alltid i rutans tillgängliga namn)
- kapitlets andel i procent (se Färg nedan)

Rutorna grupperas per kursmodul (m1, m2 …), så att kapitel som hör ihop ligger bredvid varandra (beslut 2026-12-19). Modulen är en egen ruta med kapitlen inuti, och modulens namn står som tyst etikett.

**Färg = hur långt du kommit i kapitlet** (beslut 2026-12-19). Varje uppgift i kapitlet (huvud och också) ger poäng efter sin status:

| Status | Poäng |
|---|---|
| Ej gjord | 0 |
| Inte klarad (tillagd 2026-12-19) | 0 |
| Gjord med hjälp | 1 |
| Gjord själv | 3 |

Kapitlets andel = summan / (3 × antal uppgifter). Rutan går från **ljus och blek** (0 %) till **mörk och mättad blågrön** (100 %) i fem steg (ändrat i S7.5, beslut 2 = B, 2026-12-19; före det röd → grön). Mörkast blir den bara när alla kapitlets uppgifter är gjorda utan hjälp. Ljusheten skiljer stegen åt, så skalan fungerar också utan färgseende, och rött betyder bara fel. Andelen står också som siffra i rutan ("40 %"), så att färgen aldrig bär informationen ensam (DESIGNLAG §4). Rutans tillgängliga namn säger "3 själv, 2 med hjälp av 14".

*Undantag från DESIGNLAG:* där är rött reserverat för fel och destruktiva handlingar. Treemapen är det enda stället där rött betyder status, på Jonatans beslut.

Kapitel utan uppgifter (13.1, 13.2, 15.1, 15.3, 16.1, 16.3) visas inte i treemapen. De listas på en tyst rad under den: "Inga uppgifter: 13.1, 13.2 …".

### 3.2 Ett kapitel
Klick på en ruta fäller ut kapitlet **under treemapen** (DESIGNLAG L8), och URL:en blir `#/uppgifter/kapitel/15.5`:

- Rubrik: "15.5 Triple Integrals" och kapitlets vikt i klartext ("på 9 % av tentans vikt").
- **I boken** (beslut 2026-12-19, FUNKTIONER rad 49): "Adams s. 762 · Rekommenderade uppgifter 4, 5, 6, 7 · Påbyggnad 11", och kursverktygets anmärkning om den finns ("Obs! Endast ordning två"). Uppgifterna hämtas ur kursverktygets `kurs.json` (backend.md §2), så att de alltid är desamma som i kursverktyget.
- **Huvudkapitel här**: uppgifterna där kapitlet är huvudkapitel.
- **Ingår delvis (N)**: uppgifterna där kapitlet är ett också-kapitel. Är hopfällt, så att det syns att de inte är huvudsaken; samma mönster som "Kan också komma här" i Tentan. Öppet om kapitlet inte är huvudkapitel för någon uppgift, och det man valde sparas (Jonatan 2026-12-20; hette "Används också i" och stod alltid utfällt).
- En rad per uppgift: status, källa och nummer, titel och svårighet.
- Huvudhandling: **Öva det här kapitlet**. Startar i ordning A (beslut 2026-12-19): första inte klarade, annars första ej gjorda, annars första med hjälp.
- Sortering *(som förut)*: Ordning · Svagast först (svagast först sorterar listan i Kapitel-vyn som en lista i stället för treemap).

### 3.3 Filter (beslut 2026-12-19, FUNKTIONER rad 46–48)
Gäller alla tre sätten att visa (Källa, Kapitel, Tentan) och sparas:
- **Svårighet** 1–5 (filtrera) och ordning efter svårighet i listor: Som i källan · Lättast först · Svårast först (byggt i S7a; Nästa följer listans ordning grupp för grupp).
- **Uppgiftstyp** (t.ex. Gauss sats, Greens sats, Lagrange), ur databasens taxonomi.
- **Filter och ordning** öppnar en ruta ovanpå listan, med arkets yta, ram och skugga. Den stängs med Klar, Esc eller ett klick utanför, och står kvar öppen medan man väljer i den (Jonatan 2026-12-20: "borde va en overlay"; gäller överallt där filtret finns). Förut fälldes rutan ut i listan, och det öppna läget sparades.
- Ett aktivt filter syns som en rad överst ("Visar: svårighet 3–5 · Gauss sats  ✕"), så att man aldrig undrar varför uppgifter saknas. Treemapens vikter räknas på alla uppgifter, filtret påverkar bara listorna.

**Liknande uppgifter** (rad 48) visas i uppgiftsvyn (§5).

Så fungerar filtret i Källa (byggt i S2): utan filter visas tillfällena med "x/y gjorda"; med filter visas i stället de uppgifter som passar, under sitt tillfälle. Ett tillfälle och Sparade visar bara de uppgifter som passar, med raden "Visar 2 av 6 uppgifter. Rensa filter". Nästa/Föregående i en uppgift hoppar över uppgifter som inte passar.

---

## 4. Uppgifter · Tentan (beslut D)

Som `vyTentan` på den gamla sidan, men med **sex platser** (Thomas tentor: 6 uppgifter à 5 p, ingen uppdelning i godkänt och högre betyg).

- **Placering:** Thomas och AI-tentornas uppgifter står på sitt nummer. M0055M- och seminarieuppgifter placeras efter uppgiftstyp, på den plats där typen oftast står i Thomas tentor (vid lika: lägst nummer). En typ som aldrig förekommer hos Thomas placeras på den plats där den oftast står på AI-tentorna. *(Ändrat i S4: utkastet sa "M0055M och AI-tentorna", men M0055M har sju uppgifter i en annan ordning, så dess nummer säger inget om Thomas platser. Koden har hela tiden räknat bara AI-tentorna.)* Får en typ ändå ingen plats listas uppgiften under "Utanför Thomas upplägg" (i dag 6 uppgifter, varav en kopia som inte visas).
- **Platsens namn (S4):** de uppgiftstyper som stått på platsen i minst två av Thomas tre tentor, flest först (Thomas 3, AI 1), högst två. Finns ingen sådan typ heter platsen "Varierar" (i dag plats 4). Den utfällda platsen visar Thomas tre uppgifter där ("Hos Thomas"), så att man ser vad som faktiskt stått på platsen.
- **Platsen i två delar (beslut 2026-12-19):** överst Thomas egna uppgifter, AI-tentorna och de uppgifter vars typ stått på platsen i minst två av Thomas tentor. Hopfällt under **Kan också komma här**: typen har stått där bara en gång, platsen kommer bara från AI-tentorna, eller en alternativ uppgift (M0072M). Ordagranna kopior (sex seminarieuppgifter är kopior av M0055M) visas inte; originalet får raden "också PS2 uppg. 4". I dag: plats 1 13/3, 2 25/0, 3 40/21, 4 6/7, 5 25/0, 6 20/2.
- **Placeringen räknar inte** alternativa uppgifter eller typen "annat" (rättat i S4: M0072M-uppgiftens "annat" drog PS5 u1 och u3 till plats 6; de står nu under Utanför).
- **Stapel per plats:** själv / med hjälp / ej gjord, och platsens andel i procent med samma poäng som treemapen (0 / 1 / 3). **Bara den översta delen räknas**, inte Kan också komma här (beslut 2026-12-19).
- Fäll ut en plats: listan med uppgifter (Thomas först, sedan AI, M0055M och seminarier) och huvudhandlingen **Öva uppgift N**.

---

## 5. En uppgift

Samma vy oavsett varifrån man kom (DESIGNLAG L9). Som förut, med tillägg för det databasen har:

**Uppställning (S8, B Arbetsyta, Jonatan 2026-12-20; prototypen ligger kvar i `prototyp-uppgiftsvy/`):** två spalter, sidan 72rem bred. Till vänster ett kort: Tillbaka ("‹ Tenta 29 maj 2026", dit man kommer), rubriken "Uppgift 3" med poängen, uppgiften (18 px, spalt 40rem), Kopiera uppgiften · Original-PDF och Visa lösningsförslag som utfällning i kortets fot. Till höger en panel som följer med vid scroll (aldrig högre än fönstret): *Hur gick det?* med ‹ 3 av 7 › och Nästa, fakta (källa, tillfälle, kapitel, svårighet, poäng) och *Hjälp* (Tips, Knep, Så vill Thomas ha det, Liknande; bara en del utfälld åt gången). Under 60rem en spalt: Hur gick det? blir en kompakt rad i kortet direkt efter lösningen, och fakta och Hjälp hamnar under kortet. Tabellen nedan beskriver innehållet; där den säger något annat om placering gäller stycket här.

| Del | Innehåll |
|---|---|
| Tillbaka | Ovanför rubriken: "‹" och dit man kommer ("15.5 Triple Integrals", "Tenta 29 maj 2026", "Övningstenta A") |
| Huvud | "Uppgift 4" och poängen, bokmärke. Källa, tillfälle, kapitel (huvudkapitlet först), **svårighet 1–5** (chili) och poäng står i panelens fakta |
| AI-märkning | AI-uppgifter: en tyst rad "AI-genererad övningsuppgift, inte en riktig tentauppgift" |
| Uppgiften | Ingress och deluppgifter med poäng. Figurer: databasens beskrivning (beskrivning_md), tyst och hopfälld till en rad, och länk till PDF:en |
| Verktygsrad | Kopiera uppgiften · PDF. Ingen formelbladsknapp: tentan tillåter inga hjälpmedel (se §8) |
| Lösning (dold) | **Visa lösningsförslag**. Facit per deluppgift (`korrekt_md`) överst, sedan hela lösningen. Saknas lösningen: "Ingen officiell lösning" och det omräknade svaret (beslut 8 i databasen). |
| Fel i originalet | Om ett svar har `status: avviker`: en synlig rad i lösningen, t.ex. "Originalets svar är fel (AV-1): …". Visas bara när lösningen är öppen. |
| Liknande | Hopfällt: uppgifter med samma mall ur databasens `likheter`, med länk. Visas bara om det finns några |
| Kopia | Om uppgiften är en kopia: en tyst rad "Samma uppgift som M0055M 2025-05-28 uppg. 6" med länk |
| Knep (dolt) | Hopfällt *Knep som behövs*, ur knepkatalogen |
| Så vill Thomas ha det (dolt) | Hopfällt, per uppgiftstyp: hur Thomas ställer upp och redovisar lösningen. Skrivs ur hans egna lösningsförslag (maj, aug, okt 2026) och examinatorprofilens §4 Svarsform, varje punkt med hänvisning till var den syns. Inget som inte står i hans lösningar. Saknas underlag för en typ visas rutan inte. Det allmänna (gäller alla uppgifter) står under Strategi, inte i rutan (S8, Jonatan 2026-12-20) |
| Hur gick det? | Inte klarad · Gjord med hjälp · Gjord själv (klicka igen för att ta bort). **En enda skala på hela sidan:** ej gjord 0, inte klarad 0, med hjälp 1, själv 3. Inte klarad lades till 2026-12-19: den ger inga poäng (ett misslyckat försök gör en inte mer redo, och med 1 p skulle fem missade uppgifter räknas som en klarad själv), men den syns för sig (⊗ i listorna, en egen del i stapeln, "2 inte klarade") och övas först. Den gamla sidans "Sitter" finns inte (beslut 2026-12-19; avviker från DESIGNLAG §4 Ikoner, som nämner sitter) |
| Nästa | Stor knapp i panelen (kompakt på smal skärm), nästa i listan man kom från |
| Verktyg | En ruta i panelen mellan fakta och Hjälp: Kopiera uppgiften (K, "Kopiera med lösning" när lösningen är öppen) och Öppna i GeoGebra ↗ (den tomma 3D-räknaren i en ny flik). Original-PDF står kvar i kortet (Jonatan 2026-12-20) |

**Visa text:** sidan visar `<fält>_visning_md` om det finns, annars `<fält>_md` (databasens regel för 9 fält).

Tangentbord: ← → nästa/föregående, L lösning, 1/2/3 status (inte klarad, med hjälp, själv), S spara, K kopiera.

---

## 6. Tentaläge

Som förut (fokusläge, helskärm, timer som går att dölja och överlever omladdning, Lämna in / Avbryt med fråga, genomgång uppgift för uppgift med lösning och statusknappar).

**Uppställning (S8, B Arbetsyta, Jonatan 2026-12-20):** samma två spalter som uppgiftsvyn. Kortet har uppgiften (i genomgången också källraden, lösningen, Knep och Så vill Thomas ha det). Panelen har en ruta med tentans namn, tiden i stort, numren och Dölj tiden · Lämna in · Avbryt (frågan om Lämna in eller Avbryt står överst i panelen), och under den Nästa uppgift / ← Föregående; i genomgången i stället resultatet i första rutan och en ruta med Dina poäng, Hur gick det? och Nästa. Under 60rem: tiden och numren ovanför uppgiften, resten under.

- Startas från ett tillfälle med **Skriv som tenta**, eller med **Slumpa en tenta** i Tentan-vyn (beslut 2026-12-19, FUNKTIONER rad 51): en befintlig uppgift per plats 1–6, vald ur platsens uppgifter med samma placering som i §4. Ordning A: inte klarade väljs först, sedan ej gjorda, sedan med hjälp, sist själv. Ingen AI, ingen server. Den slumpade tentan visar varifrån varje uppgift kommer först i genomgången. Skrivtid 5 h, inga betygsgränser (poängen visas utan betyg).
- Skrivtid: tillfällets `skrivtid_h` (5 h på Thomas tentor aug och okt 2026 och på AI-tentorna). Där den saknas (maj 2026, M0055M) används 5 h, och det står "skrivtid okänd, 5 h antas" vid starten.
- Under tentan: siffrorna 1–6 (1–7 för M0055M), inga lösningar, ingen nav.
- I genomgången (beslut 2026-12-19): fyll i poäng per uppgift och se summan mot betygsgränserna, där tillfället har sådana (14 / 20 / 25 av 30 på Thomas aug och okt och på AI-tentorna).
- *Byggt i S5:* Skriv som tenta finns inte på seminarierna (ingen poäng, ingen skrivtid). Slumpa en tenta väljer ur platsens kärna (§4) och räknar varje uppgift som 5 p. Betyget visas först när alla uppgifter har poäng. Saknar tentan egna gränser (maj, slumpad) står Thomas gränser från aug och okt som jämförelse, utan att något betyg räknas. M0055M får ingen jämförelserad (annan examinator).

---

## 7. Sidfot, inställningar, hjälp

Som förut:
- Sidfoten är en tyst rad: Hjälp · Strategi · Inställningar. Varningar (sparfel) syns där tills de är lösta.
- Hem (S10, Jonatan 2026-12-23): arket till vänster och dagens pass ur Schema i en ruta till höger (`Schema.hemRuta`), sist på sidan under 60rem. Ersätter raden Fortsätt / Börja / Öva vidare (S8, förslag 1). Kartan över modulerna 140 px hög (200 px på mobil) med "X % gjort" i varje ruta.
- Inställningar: tema, studietips på/av, kopia på disken, ladda ner / läs in, rensa (med ångra).
- Hjälpruta första gången, kort.
- Strategi: först "Så vill Thomas ha det", det som gäller alla uppgifter (S8), sedan de 15 blocken ur *A Mind for Numbers* (samma text som förut, utom två exempel om linjär algebra i block 5 och 14 som skrivits om för flervariabelanalys, S6). Studietipsen visas som tysta, hopfällda rader: block 3 när en lösning öppnas, block 12 på tentalägets startsida och block 14 i Lämna in-frågan.

## 8. Öppna frågor

1. **Formelsamling:** ingen hittad. Thomas försättsblad (aug och okt 2026) säger *"Inget annat än penna, sudda, rithjälpmedel"*, så på tentan finns ingen formelsamling. Sidan har därför ingen formelbladsknapp. Dyker en formelsamling upp läggs den till.
2. *Besvarad 2026-12-19: nej, kursverktyget länkar inte hit.* **Kursverktyget** planerar en egen Tentan-modul ("fungerar som förra kursens tentasida"). Ska den i stället länka hit, per kapitel (`#/uppgifter/kapitel/15.5`)? (FUNKTIONER rad 49)

## 9. Avsteg från DESIGNLAG (beslutslogg, DESIGNLAG §10)

| Vad | Var | Varför | Beslut |
|---|---|---|---|
| Brödtext 17 px i stället för 15 px (§4) | Uppgiftens text, lösningen, strategiblocken (`.uppg .text`, `.strategiblock .text`, `.strategi-kort`); spalt 34rem | Läsytan är där man räknar; 70 tecken/rad i stället för 107 (uppmätt) | Beslut 5, 2026-12-19 |
| Vikt 600 utanför h1 och modulrubriker (§4) | Valt läge (`.flik`, `.val`, `.statusval` med aria-pressed/aria-current, aktuell uppgift i tentaläget), h2/strong/b, rutans nummer i treemapen, Idag/Tenta och aktuell modul i tidslinjen, modulnamnen på Hem, varningsknappen, strategiblockens titel och kärnmening | Valt läge måste synas utan att färgen bär det ensam; rubriker och kärnmeningar ska gå att skumma | Beslut 9, 2026-12-19 |
| 12 px (`--storlek-minst`) som fjärde storlek (§4: 13 · 15 · 32) | Treemapen (modulnamn, titel, andel, skalan), andelen i Tentan, ✓ i tentalägets nummerrad, tidslinjens etiketter, noten på Hem | Rutorna är små och texten måste få plats utan att klippas; texten håller ändå 4,5:1 (S7.5) | Beslut 9, 2026-12-19 |
| Mellanrubriker 18–20 px (§4) | Utfällt kapitel och Hjälp (h2 20 px), strategiblock (h2 18 px) | En mellannivå mellan 15 och 32 behövs för att h2 ska skiljas från brödtexten på 17 px | Loggad i S7.7 (2026-12-20) under #26 (typskalan) |
| Typskalan 11 · 12 · 16 · 40 px i stället för 13 · 15 · 32 (§4), brödtext #111, en grå #6b6b6b (mörkt #f2f2f2 / #9c9c9c), mer luft (steg-5 4rem, listrader 0,8rem) | Hela sidan (variablerna i style.css) | Tydligare skillnad mellan rubrik, text och liten text: kontrast brödtext 18,1:1 mot tyst 5,1:1 (var 16,7 mot 6,2); liten text ändå ≥4,5:1 på alla ytor (räknat) | Jonatan 2026-12-20 ("annars ser det bra ut") |
| ~~Uppgiften på en egen yta (`--yta-grupp`, rundade hörn, ingen ram) (§8 kortytor)~~ Ersatt av raden nedan (B Arbetsyta) | Uppgiftsvyn och tentaläget (`.uppg-text`) | Uppgiften ska hållas ihop och synas som det viktigaste på sidan | Jonatan 2026-12-20 ("tydligare gruppering … eller till och med en ram") |
| Kort med ram och skugga, panelrutor med ram (§4 Yta och gruppering, §8 "Kortramar, skuggor") | Uppgiftsvyn och tentaläget (`.uv-kort`, `.uv-ruta`) | B Arbetsyta: uppgiften i ett kort, det man gör med den i en panel bredvid | Jonatan 2026-12-20 (valde prototyp B) |
| Uppgiftstexten 18 px, radavstånd 1,6, spalt 40rem (beslut 5: 17 px, 34rem) | Uppgiftsvyn och tentaläget (`.uv-kort .uppg-text`); lösningen i kortet 16 px | Som i prototyp B; spalten håller sig under §4:s 44rem | Jonatan 2026-12-20 (valde prototyp B) |
| Panelens text 13–14 px och rubriken "Uppgift 3" 32 px (typskalan 11 · 12 · 16 · 40) | Panelen i uppgiftsvyn och tentaläget, Kopiera/PDF, h1 i kortet | Panelen är sekundär och smal (18rem); rubriken står i kortet, inte på sidan | Jonatan 2026-12-20 (valde prototyp B) |
| Ett ark per vy med ram, rundning och svag skugga (§4 "ett ark per vy" utan ram, §8 "Kortramar, skuggor") | Alla vyer utom uppgiftsvyn och tentaläget (`main` via `body:not([data-vy="uppgift"])`) | Samma material som uppgiftsvyns kort, så att sidan hänger ihop (agentgranskningen 2026-12-20). Agenten föreslog att DESIGNLAG §4 skrivs om till "ett ark per vy, med ram" | Jonatan 2026-12-20 (riktning c, "genomför") |
| h1 32 px i stället för 40 px (S8-raden ovan) | Alla vyer | Samma rubrikstorlek som i uppgiftsvyns kort; 40 px kändes för stort på arket. Återgår till DESIGNLAG §4:s 32 px | Jonatan 2026-12-20 (riktning c) |
| Valt läge i `.val` som segment: grå skena, vald knapp vit med svag skugga (§8 skuggor) | Tema och Studietips i Inställningar (`.val`); flikarna (`.flik`: källflikarna, Karta/Svagast först, filtret) har kvar sin understrykning | Samma segment som uppgiftsvyns kompakta rad | Jonatan 2026-12-20 (riktning c) |
| Typskalan 11 · 13 · 16 · 32 (var 11 · 12 · 16 · 32) | Hela sidan (`--storlek-liten`); 11 px bara som etiketter i kartan och tidslinjen, 12 px kvar i rutornas nummer och chips | Text som ska läsas var för liten (Mac-genomgången); närmare DESIGNLAG §4:s 13 px | Jonatan 2026-12-23 ("fixa utan att förstöra hierarkin") |
| Huvudhandling på Hem ("Starta pass 1" i schemarutan) (S7 beslut 3: ingen huvudhandling på Hem) | Hem | Dagens schema ska synas och gå att starta därifrån | Jonatan 2026-12-23 (S10) |
| Alla knappar är kapslar: huvudhandling svart, `.knapp` med kant | Hela sidan; ersätter `.knapp-stor` och `.pass-starta` i Schema | Samma sorts handling ska se likadan ut | Jonatan 2026-12-23 (S10) |
| Tecken: ← tillbaka, ‹ › bläddra mellan dagar och uppgifter, → gå vidare, en vinkel för allt som fälls ut | Hela sidan | Ett tecken per betydelse | Jonatan 2026-12-23 (S10) |
