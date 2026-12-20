# Fas 6, steg 5: visuell kontroll mot pdf:en

Projekt: `C:\Users\jonat\Documents\flervarre tentaapp` – en verifierad databas med tentauppgifter i flervariabelanalys (M0068M). Korrekthet går före allt. Texterna i databasen är konverteringar (markdown + LaTeX) av pdf:er. Kontrollen ska visa om konverteringen och de utbrutna svaren stämmer med **originalet som bild**.

## Får inte ändras
Ingenting utom din egen resultatfil (eller dina egna resultatfiler). Rätta aldrig något. Skriv fynd i resultatfilen.

## Paketen
- `C:/Users/jonat/AppData/Local/Temp/claude/s/425906850653/scratchpad/fas6/visuellt/<id>.md`: postens fält (uppgiftstext, poäng, deluppgifter med poäng, officiellt och korrekt svar per deluppgift) och en lista med bilder.
- Bilderna (150 dpi) ligger i `…/scratchpad/fas6/bilder/`. Öppna dem med Read-verktyget. Om något är svårläst renderar du ett utsnitt i högre upplösning:
  `PYTHONIOENCODING=utf-8 py "C:/Users/jonat/Documents/flervarre tentaapp/verktyg/fas4/sida.py" <dokument-id> <sida> C:/Users/jonat/AppData/Local/Temp/claude/s/425906850653/scratchpad/fas6/agent_<ditt namn> 250 <x0> <y0> <x1> <y1>`
  (utsnittet anges som andelar 0–1 av sidan; dokument-id och sida står i paketet, till exempel `M0068M_tenta s. 2`).
- AI-tentorna (AI_A, AI_B, AI_C): källan är en .md-fil och pdf:en är en utskrift av den. Där kontrollerar du att utskriften och databasen säger samma sak.

## Gör så här för varje uppgift (en i taget)
Jämför bilden med paketet, punkt för punkt:
1. **Uppgiftstext:** varje formel, tal, tecken, exponent, gräns, variabelnamn och ord. Är det samma uppgift som i pdf:en? Saknas eller tillkommer något? (`<!-- s. N -->` och `[Figur: …]`-rader är konverteringens egna markeringar och ska inte finnas i pdf:en.)
2. **Poäng:** för uppgiften och per deluppgift, om pdf:en anger dem. Deluppgifternas bokstäver.
3. **Officiellt svar:** står `officiellt_md` i lösningen på bilden, med samma värden? Läs handskriften noga.
4. **Korrekt svar:** säger `korrekt_md` samma sak som lösningen på bilden? Undantag: status `avviker`, där lösningen har ett känt fel och `korrekt_md` medvetet skiljer sig. Kontrollera då att felet verkligen står i bilden.
5. Om konverteringen har en `[Anm. vid konvertering: …]` i lösningen: stämmer anmärkningen med bilden?

## Resultatfil: `C:\Users\jonat\Documents\flervarre tentaapp\verktyg\fas6\visuellt\<tillfälle>.md`
Skriv på svenska. En fil per tillfälle (tillfället är id:t utan `_uN`; M0072M_2026-05-29_u6 hör till M0068M_2026-05-29), och en sektion per uppgift i exakt den här formen:

```
# <tillfälle>: visuell kontroll mot pdf (steg 5)
Granskare: <ditt namn>, 2026-12-19.

## <id>
Bilder: <filnamn som du tittade på>
- Uppgiftstext: OK  (eller: FYND: databasen har …, bilden har …)
- Poäng och deluppgifter: OK  (eller FYND …)
- Officiellt svar: OK  (eller FYND …)
- Korrekt svar: OK  (eller FYND …)
- Anmärkningar vid konvertering: OK / finns inga  (eller FYND …)

RESULTAT <id> text=OK|FYND poang=OK|FYND svar=OK|FYND
```

Sista raden (`RESULTAT …`) räknas av ett skript. `svar=FYND` gäller både officiellt och korrekt svar. Är du osäker skriver du `FYND` och `OSÄKER: <vad och varför>`. Gissa aldrig. Sammanfatta aldrig flera uppgifter ihop, varje uppgift skrivs för sig. Små skillnader i layout och typografi (radbrytningar, mellanslag, `\dfrac` mot `\frac`) är inga fynd. Ett annat tal, tecken, en annan exponent, gräns eller ett annat ord är ett fynd.

Avsluta med att svara din uppdragsgivare: vilka filer du skrev, antal uppgifter, antal FYND per kategori, och en kort lista över alla fynd (id, vad).
