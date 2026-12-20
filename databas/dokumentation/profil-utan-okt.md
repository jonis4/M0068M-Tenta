# Profil utan M0068M_2026-10-20 (blindtest 3)

Skriven **innan** något om `M0068M_2026-10-20` öppnades. Datum: 2026-11-25.

## Underlag

- M0068M-tentor: `M0068M_2026-05-29_u1–u6` och `M0068M_2026-08-27_u1–u6`, lästa i sin helhet.
- M0055M-tentor 2024-01-09 – 2026-03-12 (12 tentor × 7 uppgifter): metadata (poäng, uppgiftstyp, knep). Uppgiftstext lästes för 2025-10-21 och 2026-03-12.
- Seminarieuppgifter PS1–PS5 (54 st): metadata (uppgiftstyp, knep).
- Allt lästes genom filtret `grep -viE '2026-10-20|\bokt\b|oktober'`. **3 filer påverkades**, med 1 bortfiltrerad rad vardera: `M0068M_2026-08-27_u3.md`, `M0068M_2026-08-27_u6.md`, `M0068M_seminarie_PS2_u8.md`.
- Inget i `analys/`, `verifiering/`, `tentor/`, PLAN.md, PROGRESS.md, _INDEX.md eller INVENTERING.md lästes.

## Profil

### Form (M0068M, Thomas Strömberg)

- 6 uppgifter à 5 p (30 p). Ungefär hälften har deluppgifter (2+3, 3+2, 1+3+1, 2+2+1, 1+2+2, 1+4).
- Handskrivna lösningar med fast struktur: "1. inre kritiska punkter, 2. singulära punkter, 3. rand" och en tabell över kandidatpunkter.
- Svaren är "snälla": heltal, rationella tal, π-multiplar. Ibland ett avsiktligt "fult" delsvar (13√13, sin 8, cos 8).
- Formuleringar: "Bestäm det största och det minsta värde som funktionen … antar på området", "*Ledning:* Gauss sats kan underlätta beräkningen", "Ingen av vektorerna … får vara nollvektorn", "Lägg märke till att … inte är en enhetsvektor", "Förklara, motivera och rita en bild".
- Berättelseinramning förekommer (Kleopatra och marmorgolvet). M0055M använder det ofta (Sakkara, Grasmere, tältduk).

### Uppgiftstyper per plats

| Plats | maj 2026 | aug 2026 |
|---|---|---|
| u1 | extremvärden kompakt område (halvellips) | volym mellan två ytor (dubbelintegral, polärt) |
| u2 | riktningsderivata (minsta) + kritiska punkter | extremvärden kompakt område (halvcirkel) |
| u3 | kurva på yta, normal, tangent, kryssprodukt | (a) dubbelintegral (hyperbel), (b) trippelintegral kon, udda term |
| u4 | trippelintegral, kalott: volym + massa (cyl.) | kedjeregel polärt + riktningsderivata (berättelse) |
| u5 | kurvintegral, Green på cirkelsektor | konservativt? + Green, sluta kurvan |
| u6 | flöde genom kon, Gauss med lock | parametriserad yta (helikoid), ytelement, flöde |

Stabilt: **u5 = kurvintegral/Green**, **u6 = flödesintegral**. Extremvärden på kompakt område i u1 eller u2. Differentialkalkyl (gradient, riktningsderivata, kedjeregel, kritiska punkter, tangent/normal) i två platser bland u2–u4. Integraler (dubbel/trippel, volym) i två platser bland u1–u4.

M0055M följer kursplanens ordning (differential → integraler → kurvintegral → flöde). Jämfört med M0055M saknas i M0068M hittills: Lagrange, Taylorpolynom, separat tangentplan, ren kedjeregel-identitet. Det kan bero på att M0068M bara har 6 platser.

### Knep (förekomst i de två M0068M-tentorna)

- `bivillkor-forenklar-f` (båda extremvärdesuppgifterna): f innehåller randens uttryck, blir linjär på bågen.
- `pythagoreisk-*` (gradient (3,4), radie 3, punkt (4,3), radie 2): nästan varje uppgift.
- Polära/cylindriska koordinater: i 6 av 12 uppgifter.
- "Döda fula termer": `green-dodar-fula-termer`, `div-dodar-fula-komponenter`, `udda-term-symmetri`, sin y/x cos y som tar ut varandra.
- `sluta-ytan-gauss` / `sluta-kurvan-green`: öppen yta/kurva sluts med lock eller sträcka där bidraget är enkelt (konstant eller 0).
- `densitet-forenklar-integrand`, `skillnad-blir-rotationssymmetrisk`, `valj-integrationsordning`.
- `kvadratkomplettering-Q` för klassificering.
- `fel-parametervarde-falla` (t = ±1, bara ett stämmer).

### Svarsformer

Punkter med typ (lokalt min/sadel), max/min med punkter, enhetsvektor, vektorer med π, π-multiplar, rationella tal, ord ("helikoid"), enheter (°C/m).

## Huvudförutsägelser per plats

| Plats | Huvudförutsägelse (typ, område, knep) | Alternativ |
|---|---|---|
| u1 | **Extremvärden på kompakt område**: halv/kvarts cirkel- eller ellipsskiva; `bivillkor-forenklar-f`, inre kritisk punkt med heltal/bråk, tabell. | Volym mellan två ytor via dubbelintegral i polära koordinater. |
| u2 | **Differentialkalkyl i två delar**: gradient/riktningsderivata (största/minsta, pythagoreisk gradient) + kritiska punkter och klassificering (`kvadratkomplettering-Q`). | Kedjeregel (polära koordinater, ev. berättelse). |
| u3 | **Dubbelintegral** (eventuellt + trippelintegral i (b)): `valj-/byt-integrationsordning`, `udda-term-symmetri`. | Kurva/yta: tangentvektor, normal, kryssprodukt. |
| u4 | **Trippelintegral, volym/massa** i cylindriska (ev. sfäriska) koordinater: kalott/kon/paraboloid, `pythagoreisk-radie`, `densitet-forenklar-integrand`. | Kedjeregel + riktningsderivata med berättelse. |
| u5 | **Kurvintegral i planet**: (a) konservativt? / potential, (b) Green, ev. `sluta-kurvan-green` eller cirkelsektor i polära koordinater; termer som dör. | Kurvintegral med potential (slutpunkt − startpunkt). |
| u6 | **Flödesintegral med Gauss sats**: öppen yta (kon/paraboloid/halvsfär) sluts med lock, `div-dodar-fula-komponenter`, konstant på locket, "*Ledning:*". | Parametriserad yta: ytelement N dS + flöde, "känn igen ytan". |

## Övergripande förutsägelser

1. Tentan har 6 uppgifter à 5 p, och minst 3 har deluppgifter.
2. Exakt en uppgift om största/minsta värde på kompakt område, med formuleringen "Bestäm det största och det minsta värde …" och `bivillkor-forenklar-f`.
3. u5 är en kurvintegral med Greens sats och u6 en flödesintegral (Gauss eller parametriserad yta).
4. Polära/cylindriska koordinater används i minst 3 uppgifter.
5. Pythagoreiska tal (radie, gradientlängd eller punkt) i minst 2 uppgifter.
6. Ingen Lagrange-uppgift och inget Taylorpolynom.
7. Minst en uppgift där fula termer försvinner (Green, divergens eller udda symmetri).
8. Alla slutsvar är "snälla" (heltal, bråk, π-multiplar), möjligen med ett fult delsvar.
