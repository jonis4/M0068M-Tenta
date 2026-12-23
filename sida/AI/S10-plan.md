# S10: putsning efter Mac-genomgången (plan, 2026-12-23)

Status: **genomförd och publicerad 2026-12-23.**
Originalmaterialet och uppgiftsbanken rörs inte. Ändringarna gäller bara utseende, Hem och menyn.

## Steg 1: Små rättningar
- [x] Fokusram i Kapitel: ingen ram runt hela avsnittet. Den syns bara när man öppnar kapitlet med tangentbordet (testat i Edge: Enter ja, mus nej). Fokus flyttas som förut, och knappar och länkar behåller sin ram.
- [x] Sidhopp: reservera plats för rullisten (`scrollbar-gutter: stable`) så att menyn står på samma ställe i alla vyer.
- [x] Tryckkänsla: knappar och klickbara rader blir lite mörkare medan de trycks ner.
- [x] Menyn: ett streck under sidan man är på.

## Steg 2: Text, knappar och pilar
- [x] Text som ska läsas går från 12 till 13 px (förklaringar, metadata, flikar, tentaregler, inställningar). Förklaringen under kartan på Hem går från 11 till 13 px.
- [x] 11 px finns kvar bara som etiketter i kartan och tidslinjen. 14, 16 och 18 px, rubrikerna och de grå tonerna ändras inte. Ordningen blir 11, 13, 14, 16, 18, rubrik.
- [x] En huvudknapp överallt: svart kapsel. "Starta" i Schema får samma. Sekundära knappar får ett gemensamt utseende.
- [x] En pil för tillbaka (←) och en för fäll ut (samma vinkel som Hjälp i uppgifterna).

## Steg 3: Full bredd
- [x] Kapitel, Tentan, Uppgifter, Schema, Inställningar och Strategi använder hela bredden. Menyn och vänsterkanten står kvar.
- [x] Listor och kartan växer. Löpande text behåller sin högsta radlängd så att den går att läsa.
- [x] Titlar kapas inte med "…" när det finns plats.
- [x] Uppgiftsvyn och tentaläget ändras inte.
- [x] Ersätter regeln "samma ark i alla vyer" från S8. Loggas i `layout.md` §9.

## Steg 4: Hem med dagens schema till höger
- [x] Raden "Börja/Fortsätt" tas bort.
- [x] Ny ruta i högerkolumnen: dagens datum och ämne, passen med sina uppgifter och status, "Starta" för nästa ogjorda pass och en länk till hela schemat.
- [x] Rutan läser samma schema som Schema-vyn, så att de alltid säger samma sak.
- [x] Ledig dag: "Ledigt, jul" och när nästa pass är. Tentapass: startar tentaläget utan att visa uppgifterna. Alla pass klara, tentadagen och efter tentan får egna texter.
- [x] Smal skärm: rutan ligger längst ner (Jonatan 2026-12-23).

## Steg 5: Ikon
- Utgår: "Inställningar" på menyraden (Jonatan 2026-12-23: skippas). Länken ligger kvar i sidfoten.
- [x] En enkel ikon för fliken, bokmärken och Dock/hemskärm.

## Steg 6: Kontroll
- [x] Skärmbilder före och efter av alla vyer: 1280 och 360 px, ljust och mörkt.
- [x] Hem testas med olika datum: vanlig dag, ledig dag, tentapass, sista dagen, tentadagen och efter tentan.
- [x] Alla befintliga tester, ingen sidledsrullning, inga konsolfel.
- [x] Ny versionsstämpel, logg i `PROGRESS.md` och `layout.md`.
- [x] Stopp: Jonatan tittar. Publicering först efter ett eget ja.

## Hittat på vägen och rättat
- Formler skars av i nederkanten (588 av 973, 1–7 px, till exempel D under trippelintegralen i 29 maj u4). Nu 0.
- Strategi: rubrik till vänster, text till höger, så att bredden används.
- Mobil: luft mellan "Visa lösningsförslag" och knappraden, kapiteltitlar i Svagast först bryts i stället för att kapas.

## Görs inte
- Stöd för ökad kontrast (Jonatan: bryr sig inte).
- Radhöjden på 44 px.
