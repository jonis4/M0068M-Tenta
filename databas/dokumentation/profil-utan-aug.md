# Profil utan M0068M_2026-08-27 (blindtest 2)

Skriven 2026-11-25 **innan** något om den utelämnade tentan öppnades.

## Underlag

- `uppgifter/M0068M_2026-05-29_u1–u6.md` och `uppgifter/M0068M_2026-10-20_u1–u6.md`, lästa i sin helhet (verifieringsavsnitten för oktober hoppades över).
- `uppgifter/M0055M_*.md` (12 tentor, 2024-01-09 till 2026-03-12): bara metadata (`uppgiftstyp`, `knep`, `poang`). Uppgiftstexten lästes för de två sensommartentorna M0055M_2024-08-29 och M0055M_2025-08-28.
- `uppgifter/M0068M_seminarie_*.md` (PS1–PS5, 52 filer): bara metadata.
- Alla filer lästes genom `grep -viE '2026-08-27|\baug\b|augusti'`. Av 148 filer **påverkades 2** (1 rad vardera): `M0068M_2026-10-20_u3.md` och `M0068M_seminarie_PS1_u10.md`.
- Filnamnslistan i `uppgifter/` visade att det finns 6 filer för den utelämnade tentan (u1–u6). Inget annat om dem är känt.

## Profil

### Format
- M0068M: 6 uppgifter à 5 p (30 p). Tentaförfattare Thomas Strömberg i båda tentorna. Lösning handskriven (maj) eller maskinskriven av John Fabricius (okt).
- M0055M har 7 uppgifter (3–6 p), med kedjeregel, Taylor och Lagrange som egna platser. Dessa moment saknas helt i båda M0068M-tentorna.

### Uppgiftstyper per plats

| Plats | Maj 2026 | Okt 2026 | M0055M-mönster |
|---|---|---|---|
| u1 | extremvärden på kompakt område (halv ellipsskiva) | extremvärden på kompakt område (triangel) | tangentplan/riktningsderivata (3 p) |
| u2 | (a) riktning för *minsta* riktningsderivata 2 p, (b) kritiska punkter 3 p | (a) riktning för *största* riktningsderivata 2 p, (b) kritiska punkter 3 p | kritiska punkter / kedjeregel |
| u3 | kurva på yta: normal, tangent, $\mathbf n\times\mathbf v$ | (a) dubbelintegral, (b) trippelintegral (cyl.) | Lagrange / kritiska punkter / extremvärden |
| u4 | trippelintegral: volym + massa av kalott (cyl.) | flöde, Gauss med bottenskiva | dubbelintegral |
| u5 | kurvintegral via Green, cirkelsektor (polärt) | konservativt fält, potential, kurvintegral | trippelintegral / volym |
| u6 | flöde genom kon, Gauss med lock | Green: välj kurva som maximerar integralen | kurvintegral (Green eller potential) |
| (u7) | – | – | flöde / Gauss |

Fasta platser: u1 (extremvärden) och u2 (riktningsderivata + kritiska punkter) är identiska som mall. u3–u6 täcker integraler (moment 6), kurvintegraler (7) och flöde (8), i varierande ordning. u3 kan också vara kurvor/ytor (moment 1, 4).

### Knep (återkommande)
- `bivillkor-forenklar-f`: $f$ innehåller randens uttryck, eller blir enkel längs sidorna (u1 båda gångerna; M0055M 4 gånger).
- `pythagoreisk-gradient` / `pythagoreisk-radie`: $(3,4)\to 5$, $13-4=9$.
- `kvadratkomplettering-Q` eller `symmetri-ger-y-lika-x` vid klassificering.
- "Fula" termer som försvinner: `green-dodar-fula-termer` (2 ggr), `div-dodar-fula-komponenter`, `udda-term-symmetri` (vanligast i M0055M, 8+ ggr).
- `sluta-ytan-gauss` med lock/botten där $F_3$ är konstant (båda Gauss-uppgifterna).
- `potential-ger-slutpunkt-minus-startpunkt` (M0055M nästan varje termin, okt u5).
- `kryssprodukt-ger-ortogonal-vektor`, `fel-parametervarde-falla`, `densitet-forenklar-integrand`.

### Formuleringar
- "Bestäm det största och det minsta värde som funktionen … antar på området $K$."
- "Vilken enhetsvektor $\mathbf u$ ger det största/*minsta* värdet hos riktningsderivatan $D_{\mathbf u}f(a,b)$? Ange också detta … värde." och "Bestäm och klassificera samtliga kritiska punkter till $f$."
- "orienterad med utåtriktad / snett uppåtpekande normal (så att normalvektorns tredje komponent är positiv)" och "*Ledning:* Gauss sats kan underlätta beräkningen."
- "*Ledning:* Greens sats."

### Svarsformer
- u1: heltal/enkla bråk med punkter. u2: enhetsvektor och längd (heltal eller $e\sqrt{10}$), punkter med typ.
- Integraluppgifter: $\pi$-multiplar ($-5\pi/2$, $12\pi$, $8\pi$, $4\pi/3$, $162\pi/5$), ibland blandat ($(17\pi+6)/32$, $3-\sin 3$).

## Huvudförutsägelser per plats

| Plats | Huvudförutsägelse (typ, område, knep) | Alternativ |
|---|---|---|
| u1 | `extremvarden-kompakt-omrade`: polynom på ett område med krökt eller rätlinjig rand (ellips/cirkelsektor/triangel); `bivillkor-forenklar-f`, en inre kritisk punkt, heltalssvar | – |
| u2 | (a) `riktningsderivata-gradient`: enhetsvektor för största/minsta riktningsderivata, 2 p, `pythagoreisk-gradient`; (b) `kritiska-punkter-klassificering`, 3 p, två punkter (en extrem, en sadel), `kvadratkomplettering-Q` eller `symmetri-ger-y-lika-x` | (b) ersatt med Taylor/linjär approximation |
| u3 | `kurvor-ytor-parametrisering` + `tangentplan-normal-linjar-approximation`: normal till yta, tangent till kurva, ev. skärningskurva; `kryssprodukt-ger-ortogonal-vektor` | dubbel- + trippelintegral (som okt u3) |
| u4 | `trippelintegral` med `cylindriska-koordinater`, volym/massa (`volym-massa-tillampning`); `pythagoreisk-radie`, `densitet-forenklar-integrand` eller `udda-term-symmetri` | `dubbelintegral` med polära koordinater / byt integrationsordning |
| u5 | `kurvintegral` + `greens-sats` över sektor/cirkel/halvskiva i polära koordinater; `green-dodar-fula-termer` | `konservativt-falt-potential` + `potential-ger-slutpunkt-minus-startpunkt` |
| u6 | `flodesintegral` + `gauss-sats` genom öppen yta (kon, paraboloid, halvsfär) med lock/botten; `sluta-ytan-gauss`, `div-dodar-fula-komponenter`, *Ledning* | Green-uppgift (som okt u6) |

## Övergripande förutsägelser

1. **Format:** 6 uppgifter à 5 p, tentaförfattare Thomas Strömberg.
2. **u1 och u2 följer samma mall som maj och okt** (extremvärden på kompakt område; riktningsderivata 2 p + kritiska punkter 3 p).
3. **Gauss sats ingår** med en öppen yta som sluts med lock/botten, och uppgiften har "*Ledning:* Gauss sats kan underlätta beräkningen."
4. **Minst en kurvintegraluppgift** (Green eller potential). Sannolikt finns båda delområdena representerade i u3–u6 sammantaget med minst ett av dem.
5. **Minst en "ful" term som försvinner** (via Green, divergens eller udda symmetri).
6. **Polära/cylindriska koordinater används i minst två uppgifter**, och minst två svar är $\pi$-multiplar.
7. **Inget Lagrange, ingen Taylorutveckling och ingen kedjeregeluppgift** (inga sådana i någon M0068M-tenta).
8. **Ingen ytparametrisering med $\mathbf r_u\times\mathbf r_v$** som huvudmetod; flödet tas med Gauss.
