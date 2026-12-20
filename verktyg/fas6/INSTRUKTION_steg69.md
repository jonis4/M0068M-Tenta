# Fas 6, steg 6 och 9: andra granskningen av svar och kapitel

Projekt: `C:\Users\jonat\Documents\flervarre tentaapp` – en verifierad databas med tentauppgifter i flervariabelanalys (M0068M). Korrekthet går före allt. Du gör en **oberoende andra granskning**: du har inte sett första genomgången och ska inte heller titta på den.

## Får inte läsas (första genomgångens anteckningar)
`PROGRESS.md`, `KAPITEL_JAMFORELSE.md`, allt under `verktyg/fas4/` och `verktyg/fas5/`, `databas/manuellt/`, `databas/uppgifter/` och `kallmaterial/analys/`. Allt du behöver finns i paketen.

## Får inte ändras
Ingenting utom din egen resultatfil (eller dina egna resultatfiler). Rätta aldrig något i databasen. Skriv fynd i resultatfilen.

## Paketen
Mapp: `C:/Users/jonat/AppData/Local/Temp/claude/s/425906850653/scratchpad/fas6/granskning/`
- `<id>_1.md`: uppgiften (ordagrant) och lösningen (ordagrant). **Läs den först.**
- `<id>_2.md`: det lagrade svaret per deluppgift (`officiellt_md`, `korrekt_md`, `status`, `maskinläsbart`), kapitlen och verifieringsskriptets utdata.

## Gör så här för varje uppgift (en i taget, i nummerordning)
1. Läs `<id>_1.md`. Skriv **ditt eget svar** per deluppgift, så som lösningen ger det (seminarierna har svaret inne i lösningstexten). Finns ingen lösning räknar du själv, gärna med sympy: `PYTHONIOENCODING=utf-8 py <skript>`, med skripten i din egen mapp `C:/Users/jonat/AppData/Local/Temp/claude/s/425906850653/scratchpad/fas6/agent_<ditt namn>/`. Läs uppgiften noga: frågar den efter en enhetsvektor, en riktning, en punkt, ett värde eller en typ?
2. Läs först därefter `<id>_2.md` och jämför per deluppgift:
   - **officiellt_md**: är utdraget det som lösningen faktiskt ger som svar på just den deluppgiften (inte ett mellanled, inte en annan dels svar)? Det ska vara ordagrant, och det kontrolleras redan maskinellt. Du bedömer om det är **rätt utdrag**.
   - **korrekt_md**: säger det samma sak som ditt svar och som lösningen, med samma värden, punkter, typer och tecken? Svarar det på det uppgiften frågar efter (enhetsvektor eller riktning, alla punkter, både max och min osv.)? Påståenden som "eller varje nollskild multipel" ska vara sanna.
   - **status**: `stammer` = lösningens svar är rätt och `korrekt_md` säger samma sak. `avviker` = lösningen har fel (då ska ett AV-nummer finnas). `endast-omraknat` = ingen lösning finns. `ej-verifierbar` = svaret är en formulering eller beskrivning som inte går att räkna om.
   - **maskinläsbart** (sympy-syntax): stämmer det med `korrekt_md`? `None` är tillåtet för "visa att", typning och formuleringar.
   - Skriptets utdata är en oberoende omräkning. Använd den när ditt svar och det lagrade skiljer sig.
3. **Kapitel (steg 9):** läs om kapitlen mot lösningen med reglerna nedan. Säg OK eller ge ett konkret förslag med skäl.
4. Rimlighetskontroll av titel och kort: beskriver de uppgiften? (Bara uppenbara fel.)

## Kapitelregler (beslutade, gäller)
- Exakt ett **huvud**kapitel: det avsnitt vars metod är kärnan i uppgiften. `delar` anger vilka deluppgifter kapitlet gäller (tom = hela). Varje deluppgift ska täckas.
- **ocksa**-kapitel bara när metoden **syns i källan**: i uppgiftstexten, det officiella svaret eller lösningen. En metod som bara är väntad räcker inte, och inte heller vår egen omräkning.
- Förkunskaper räknas inte, till exempel envariabelintegration eller partiella derivator i en extremvärdesuppgift.
- Praxis: polära koordinater i en dubbelintegral → 15.4. 2D-variabelbyte med jacobian → 15.4. Cylindriska eller sfäriska koordinater i en trippelintegral → 15.6. Massa eller tyngdpunkt → 15.7 (inte ren volym). Flöde genom en yta räknat direkt → 16.6. Greens sats → 17.3. Gauss sats → 17.4. Stokes sats → 17.5. Rotation/divergens som efterfrågas → 17.1. Potential/konservativt fält → 16.2. Kurvintegral av vektorfält → 16.4. Kurvintegral av skalär funktion (∫ f ds, båglängd) → 16.3. Ytintegral av skalär funktion, ytarea → 16.5. Bivillkor som löses genom parametrisering: 14.3 huvud och 14.2 också (beslut, står kvar).
- Kapitel som finns: 8.2 Parametric Curves, 12.1 Vector Functions of One Variable, 12.3 Curves and Parametrizations, 13.1 Functions of Several Variables, 13.2 Limits and Continuity, 13.3 Partial Derivatives, 13.4 Higher-Order Derivatives, 13.5 The Chain Rule, 13.6 Linear Approximations, Differentiability, and Differentials, 13.7 Gradients and Directional Derivatives, 13.9 Taylor's Formula, 14.1 Extreme Values, 14.2 Extreme Values on Restricted Domains, 14.3 Lagrange Multipliers, 15.1 Double Integrals, 15.2 Iteration of Double Integrals in Cartesian Coordinates, 15.3 Improper Integrals and a Mean-Value Theorem, 15.4 Double Integrals in Polar Coordinates, 15.5 Triple Integrals, 15.6 Change of Variables in Triple Integrals, 15.7 Applications of Multiple Integrals, 16.1 Vector and Scalar Fields, 16.2 Conservative Fields, 16.3 Line Integrals, 16.4 Line Integrals of Vector Fields, 16.5 Surfaces and Surface Integrals, 16.6 Oriented Surfaces and Flux Integrals, 17.1 Gradient, Divergence, and Curl, 17.2 Some Identities Involving Grad, Div, and Curl, 17.3 Green's Theorem in the Plane, 17.4 The Divergence Theorem in 3-Space, 17.5 Stokes's Theorem.
- För Thomas uppgifter står `kurs.json`-värdet i paketet. Skillnader där "också"-kapitel lagts till enligt reglerna ovan är redan godkända. Flagga bara fel.

## Resultatfil: `C:\Users\jonat\Documents\flervarre tentaapp\verktyg\fas6\granskning\<tillfälle>.md`
Skriv på svenska, matte i LaTeX. En fil per tillfälle, en sektion per uppgift, exakt i den här formen:

```
# <tillfälle>: andra granskningen (steg 6 och 9)
Granskare: <ditt namn>, 2026-12-19. Underlag: paketen <id>_1.md och <id>_2.md.

## <id>
**Eget svar ur lösningen (skrivet före del 2):**
- a: …
- b: …

| Del | officiellt_md rätt utdrag | korrekt_md stämmer | status rätt | maskinläsbart stämmer | Kommentar |
|---|---|---|---|---|---|
| a | ja | ja | ja | ja | |

**Kapitel:** OK  (eller: FÖRSLAG: … , skäl: …)
**Titel/kort:** OK  (eller: FYND: …)
**Fynd:** inga  (eller en punktlista; skilj på fel i datan, fel i originalet och osäkerhet)

RESULTAT <id> svar=OK|FYND kapitel=OK|FYND titel=OK|FYND
```

Sista raden i varje sektion (`RESULTAT …`) räknas av ett skript. Skriv `FYND` så fort något i den kategorin behöver en människas blick. Är du osäker skriver du `FYND` och `OSÄKER: <vad och varför>`. Gissa aldrig. Sammanfatta aldrig flera uppgifter ihop ("som ovan" är förbjudet), varje uppgift skrivs för sig.

Avsluta med att svara din uppdragsgivare: vilka filer du skrev, antal uppgifter, antal FYND per kategori, och en kort lista över alla fynd (id, del, vad).
