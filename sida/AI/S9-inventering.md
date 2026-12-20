# S9 fas 1: Inventering av figurer och GeoGebra (2026-12-20)

Underlag för spår A (rita om figurerna) och spår B (GeoGebra-knappen) i `AI/S9-plan.md`. Alla 173 uppgifter, en post per uppgift, grupperade per källa och tillfälle.

**Hur listan är gjord.** Figurdatan (id, plats, typ, exakthet) är uttagen med skript direkt ur `dist/uppgiftsbank.js` och är exakt. GeoGebra-bedömningen är gjord för hand efter att hela `uppgift.text_md` har lästs för varje uppgift. Varje formel i backticks under **GeoGebra** är citerad ur uppgiftstexten, och ett skript har kontrollerat att den finns ordagrant i texten (blanksteg borträknade): alla citat hittades. Det som inte står i texten är skrivet med vanliga ord (t.ex. "0 ≤ x ≤ 1" ur integrationsgränser) och märkt som omskrivning eller "räknas fram i fas 3". Inga filer i `sida/` är ändrade.

**Exakthet** (från databasens rekonstruktion): *exakta ur texten* följer av uppgiftens ekvationer, *exakta i figuren* är utskrivna i originalfiguren (koordinater, ekvationer), *ungefärliga* är sådant som bara finns som skiss (form, läge, pilar, beroendeträd). Lösningens skisser är handritade och har ofta många ungefärliga objekt.

## Summering

### Figurer (spår A)

| | Thomas | M0055M | Seminarier | AI-tentor | Totalt |
|---|---|---|---|---|---|
| Uppgifter | 19 | 84 | 52 | 18 | **173** |
| Uppgifter med figur | 11 | 42 | 21 | 0 | **74** |
| Figurer | 18 | 69 | 22 | 0 | **109** |
| – i uppgiften | 1 | 34 | 20 | 0 | **55** |
| – i lösningen | 17 | 35 | 2 | 0 | **54** |
| – uppgift/2d | 1 | 17 | 11 | 0 | **29** |
| – uppgift/3d | 0 | 16 | 8 | 0 | **24** |
| – uppgift/nivakurvor | 0 | 1 | 1 | 0 | **2** |
| – lösning/skiss | 17 | 35 | 0 | 0 | **52** |
| – lösning/3d | 0 | 0 | 2 | 0 | **2** |
| Objekt exakta ur texten | 37 | 74 | 28 | 0 | **139** |
| Objekt exakta i figuren | 1 | 58 | 11 | 0 | **70** |
| Objekt ungefärliga | 18 | 60 | 15 | 0 | **93** |

Redan ritade: 4 (markerade **redan ritad** nedan). Kvar att rita: 105.

### GeoGebra (spår B)

| | Thomas | M0055M | Seminarier | AI-tentor | Totalt |
|---|---|---|---|---|---|
| ja | 16 | 75 | 47 | 17 | **155** |
| delvis | 2 | 5 | 1 | 1 | **9** |
| nej | 1 | 4 | 4 | 0 | **9** |
| – varav 3d (ja + delvis) | 14 | 59 | 32 | 14 | **119** |
| – varav graphing/2D (ja + delvis) | 4 | 21 | 16 | 4 | **45** |

Redan klara i `geogebra/kommandon.js`: 3 (29 maj u3, 27 aug u5, PS3a u6). Kvar: 161.

## Principer jag har följt (stäm av dessa först)

Besluten nedan avgör många rader på en gång. Om du vill ändra något av dem ändras alla berörda rader.

- **P1 Funktioner av två variabler** ritas som ytan z = f(x, y) i 3D, med området, kurvan eller punkten i xy-planet. Det gäller kritiska punkter, extremvärden, gradient och Taylor. Det som efterfrågas (kritiska punkter, tangentplan, Taylorpolynom, gradient) ritas inte, eftersom det inte står i texten.
- **P2 Funktioner av tre variabler och okända funktioner** har ingen graf. Om bara en punkt (och ev. en riktningsvektor) blir kvar har jag skrivit **delvis**, men knappen ger då nästan ingenting. Gäller 2024-01-09 u1, 2025-03-13 u1, 2025-10-21 u1 och AI C u2; 27 aug u4 har också en rektangel. Förslag: gör dem till **nej**.
- **P3 Integrander** i dubbel- och trippelintegraler (och densiteter) ritas inte, bara området eller kroppen. Undantag att ta ställning till: 2024-08-29 u4, där integranden är uppgiftens namngivna funktion min{x, y}.
- **P4 Okända konstanter** (radien a, konstanterna c, C, A, B, a i fältet, z i D(z)): GeoGebras vanliga skjutreglage eller ett fast värde. Där konstanten är själva svaret (PS1 u6, PS4 u2, AI A u5) är frågan om fältet/planet ska ritas alls.
- **P5 Lagrange med f(x, y) och en bivillkorskurva**: 3D med f som yta (ofta ett plan) och kurvan i xy-planet. Alternativet är graphing med bara kurvan. Jag har skrivit 3d överallt utom PS2 u11, där f = x.
- **P6 Kurvintegraler skrivna som P dx + Q dy** utan att fältet har ett namn: fältet (P, Q) läses direkt ur integranden och ritas med kurvan. När en uppgift har två integraler längs samma kurva föreslår jag att bara den med ett riktigt fält ritas.
- **P7 Deluppgifter med olika objekt** ritas i samma bild, enligt uppdraget. Där det blir för mycket (PS4 u1 med fem fält, PS5 u1–u2) föreslår jag att alla läggs in men bara ett visas åt gången. Synligheten växlas i algebrafönstret, vilket är vanlig GeoGebra.
- **P8 Ledningar och tips**: objekt som bara står i ett tips (variabelbyten, symmetrilinjer, T′) ritas inte. När uppgiften själv ber om en skiss ("rita en bild på ytan", "skissa området") visar GeoGebra svaret på den delen, vilket är OK enligt beslut 2.
- **Gemensamma tekniska risker**:
  - *Obegränsade objekt* måste kapas: ytor z = f(x, y), plan, cylindrar, kurvor för alla t, s ≥ 0.
  - *Kroppar fylls inte* i GeoGebra och ritas därför som randytor.
  - *Områden i xy-planet i 3D-appen* fylls inte av en olikhet, utan måste ritas som plana ytor.
  - *Vektorfält i 3D* har inget eget kommando och byggs med Sequence(Vector) i ett rutnät. Det blir tungt och plottrigt, och pilarna behöver normeras när termerna växer (e^…, x³).
  - *Implicita ytor av grad 3–4* och *skärningskurvor mellan två krökta ytor* behöver provas i fas 3 och kanske parametriseras.
  - *Parameterytor över en skiva* (u² + v² ≤ 1) kräver polär omskrivning.

## Thomas Strömberg (M0068M)

### Tenta 29 maj 2026 (`M0068M_2026-05-29`)

#### Uppgift 1 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u1`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren); `l2` · lösning · skiss · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l3` · lösning · skiss · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 2x^2 - x + 8y^2`; området i xy-planet `K:\ x^2 + 4y^2 \le 4,\ x \ge 0`
- **Risker/anteckningar:** Ytan är obegränsad: kapas, gärna till området K. Ett område i xy-planet ritas i 3D-appen som en plan yta (ingen olikhetsfyllning i 3D).

#### Uppgift 2 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 3x^2 + 3xy + y^2 + y^3`; punkten `(1, -1)` (i xy-planet)
- **Risker/anteckningar:** Obegränsad yta med kubisk term: kapas till en ruta och z-fönstret väljs. (a) och (b) i samma bild.

#### Uppgift 3 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u3`)
- **Figurer:** `l1` · lösning · skiss · 2 ungef. / 5 exakta (5 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · kurvan `\gamma:\ \begin{cases} x = 2t\cos(\pi t) \\ y = t\sin(\pi t) \\ z = 4t^2 \end{cases}`, `-\infty < t < \infty`; ytan `Y:\ z = x^2 + 4y^2`; punkten `(2, 0, 4)`
- **Risker/anteckningar:** **Redan klar i kommandon.js.** Alla t: kapad till −1,5 ≤ t ≤ 1,5. Vektorerna n, v, w efterfrågas och ritas inte.

#### Uppgift 4 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u4`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren); `l2` · lösning · skiss · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · kroppen `D:\ x^2 + y^2 + z^2 \le 13,\ z \ge 2`
- **Risker/anteckningar:** GeoGebra fyller inte kroppar: ritas som randytor (sfärdel + skiva i z = 2). Densiteten `\varrho = z\sqrt{x^2 + y^2}` ritas inte (integrand).

#### Uppgift 5 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u5`)
- **Figurer:** `l1` · lösning · skiss · 1 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · vektorfältet `\mathbf{F}(x, y) = \begin{bmatrix} -y^3 \\ 2x^3 + 2x + \cos y \end{bmatrix}`; området (cirkelsektorn) `x^2 + y^2 \le 1`, `0 \le y \le x` med randen γ moturs
- **Risker/anteckningar:** Pilarnas längd varierar mycket (x³-term): normeras som i 27 aug u5.

#### Uppgift 6 · Tenta 29 maj 2026 (`M0068M_2026-05-29_u6`)
- **Figurer:** `l1` · lösning · skiss · 4 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l2` · lösning · skiss · 3 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · konen `Y`: `z = \sqrt{x^2 + y^2}`, `z \le 1`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} e^{y + z} \\ 4e^{xz} \\ z^2 + 2 \end{bmatrix}`
- **Risker/anteckningar:** 3D-vektorfält: pilar med Sequence i 3D blir tungt och plottrigt; exponentialtermer ger mycket olika längder (normera). Normalens riktning (utåt) står i texten men ritas inte.

#### Uppgift 6 · Tenta 29 maj 2026 – alternativ till uppgift 6 för M0072M (`M0072M_2026-05-29_u6`)
- **Figurer:** –
- **GeoGebra:** **nej**. Didaktisk essäfråga (M0072M), ingen matematik att rita.

### Tenta 27 aug 2026 (`M0068M_2026-08-27`)

#### Uppgift 1 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `Y_1:\ z = 18 - 2x^2 - 5y^2`; ytan `Y_2:\ z = 2 + 2x^2 - y^2`
- **Risker/anteckningar:** Obegränsade ytor: kapas lämpligen över skärningens projektion (räknas fram i fas 3, står inte i texten).

#### Uppgift 2 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u2`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren); `l2` · lösning · skiss · 1 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = (x^2 + y^2)^2 + 32y`; området `K:\ x^2 + y^2 \le 9,\ y \le 0`
- **Risker/anteckningar:** Ytan växer som r⁴ (z upp till ca 81 på K): z-fönster/skala.

#### Uppgift 3 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u3`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 5 exakta (4 ur texten, 1 i figuren); `l2` · lösning · skiss · 1 ungef. / 4 exakta (4 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · (a) området i xy-planet `\Omega:\ x \ge 1,\ y \ge 1 \text{ och } xy \le 4`; (b) kroppen `D:\ 2\sqrt{x^2 + y^2} \le z \le 4`
- **Risker/anteckningar:** Två deluppgifter med olika objekt (ett plant område, en kropp) i samma 3D-bild. Integranderna ritas inte. Kroppen ritas som kon + lock.

#### Uppgift 4 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u4`)
- **Figurer:** `l1` · lösning · skiss · 2 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **delvis** · graphing (2D) · rektangeln (golvet) `0 \le x \le 6,\ 0 \le y \le 5`; punkten `P:\ (x, y) = (4, 3)`; punkten `Q:\ (x, y) = (5, 5)`; riktningsvektorn `\overrightarrow{PQ}`
- **Går inte att rita:** Temperaturen T är en okänd funktion (bara värden i P), så den kan inte ritas.
- **Risker/anteckningar:** Liten nytta: bara rektangel, två punkter och en vektor.

#### Uppgift 5 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u5`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · vektorfältet `\mathbf{F}(x, y) = \begin{bmatrix} \sin y + 2xy + y^2 \\ x\cos y + x^2 + 2y^2 \end{bmatrix}`; bågen `x^2 + y^2 = 4`, `y \le 0`, moturs
- **Risker/anteckningar:** **Redan klar i kommandon.js.**

#### Uppgift 6 · Tenta 27 aug 2026 (`M0068M_2026-08-27_u6`)
- **Figurer:** `l1` · lösning · skiss · 2 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l2` · lösning · skiss · 1 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ \begin{cases} x = r\cos\theta \\ y = r\sin\theta \\ z = \theta \end{cases}`, `0 < r < 2, \quad 0 < \theta < \pi`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} z \\ x \\ xy \end{bmatrix}`
- **Risker/anteckningar:** Öppna intervall ritas som slutna. (a) ber om en bild av ytan: GeoGebra visar svaret, vilket är OK enligt beslut 2. Normalen (uppåt) ritas inte.

### Tenta 20 okt 2026 (`M0068M_2026-10-20`)

#### Uppgift 1 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^2(1 - y) + y^2`; området (triangeln) `K:\ 0 \le x \le 2,\ 0 \le y \le x`
- **Risker/anteckningar:** Ytan kapas, gärna till K.

#### Uppgift 2 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = (4 - x^2 - y^2)e^{x + y}`; punkten `(0, 1)`
- **Risker/anteckningar:** e^{x+y} växer snabbt: ruta och z-fönster väljs med omsorg.

#### Uppgift 3 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) området mellan kurvorna `y = 2x` och `y = x^2` i xy-planet; (b) kroppen `D:\ x^2 + y^2 \le z \le 1`
- **Risker/anteckningar:** Två deluppgifter, olika objekt, samma bild. Skärningspunkterna (0,0), (2,4) står inte i texten och räknas fram i fas 3. Integranderna ritas inte.

#### Uppgift 4 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · halvsfären `Y`: `x^2 + y^2 + z^2 = 4`, `z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} xz \\ yz - y \\ z + 1 \end{bmatrix}`
- **Risker/anteckningar:** 3D-vektorfält (se 29 maj u6).

#### Uppgift 5 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) det plana fältet `\mathbf{F}(x, y) = \begin{bmatrix} x\sin y + y \\ x^2 + \cos(y^3) \end{bmatrix}`; (b) rymdfältet `\mathbf{G}(x, y, z) = \begin{bmatrix} z\cos(xz) \\ 2y \\ x\cos(xz) \end{bmatrix}`; (c) linjestycket från `(1, -1, 3)` till `(0, 2, 4)`
- **Risker/anteckningar:** Ett plant och ett rymdfält i samma bild: F får ritas i planet z = 0 (eller utelämnas). 3D-fält blir plottrigt.

#### Uppgift 6 · Tenta 20 okt 2026 (`M0068M_2026-10-20_u6`)
- **Figurer:** `u1` · uppgift · 2d · 1 ungef. / 0 exakta (0 ur texten, 0 i figuren) · **redan ritad**
- **GeoGebra:** **delvis** · graphing (2D) · vektorfältet ur integranden: `(x^3\cos x + x^2 y)\, dx + (4x - xy^2)\, dy`
- **Går inte att rita:** Kurvan γ är godtycklig (bara en illustration utan ekvation), så den kan inte ritas.
- **Risker/anteckningar:** Fältet heter inget i texten; P och Q läses direkt ur integranden. Kurvan som söks är svaret och ritas inte.

## M0055M

### Tenta 9 jan 2024 (`M0055M_2024-01-09`)

#### Uppgift 1 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u1`)
- **Figurer:** –
- **GeoGebra:** **delvis** · 3d · punkten `P = (0, 1, 2)`
- **Går inte att rita:** `f(x, y, z) = z^3 + xy^2 + xz` och `g(x, y, z) = 2x - y + 3z` är funktioner av tre variabler och har ingen graf; nivåytor står inte i texten.
- **Risker/anteckningar:** Bara en punkt att rita: kanske hellre nej (principfråga P2).
- **Osäker:** Nej eller delvis? Bara punkten P går att rita (princip P2).

#### Uppgift 2 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u2`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren) · **redan ritad**; `l1` · lösning · skiss · 0 ungef. / 3 exakta (2 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · 3d · ellipsen `E:\ x^2 - 2xy + 2y^2 = 5`; punkten `(3, 1)`; funktionen som yta (ett plan) `f(x, y) = 2x - y`
- **Risker/anteckningar:** Alternativ: graphing med bara E och punkten (f som yta kräver 3D). Tangentlinjen är svaret i (a) och ritas inte. Implicit kurva i 3D-appen ritas i planet z = 0.
- **Osäker:** 3d (f som plan över ellipsen) eller graphing (bara E och punkten)? Gäller alla Lagrange-uppgifter med f(x, y) och en bivillkorskurva (princip P5).

#### Uppgift 3 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = xye^{-x-y}`
- **Risker/anteckningar:** Obegränsad; för negativa x, y växer e^{−x−y} kraftigt: ruta och z-fönster väljs.

#### Uppgift 4 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u4`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren); `l1` · lösning · skiss · 1 ungef. / 3 exakta (0 ur texten, 3 i figuren); `l2` · lösning · skiss · 1 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln `T` med hörn i `(1, 0)`, `(2, 2)` och `(0, 1)`
- **Risker/anteckningar:** Integranden x ritas inte.

#### Uppgift 5 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u5`)
- **Figurer:** `u1` · uppgift · 3d · 3 ungef. / 1 exakta (1 ur texten, 0 i figuren) · **redan ritad**; `l1` · lösning · skiss · 1 ungef. / 0 exakta (0 ur texten, 0 i figuren); `l2` · lösning · skiss · 0 ungef. / 1 exakta (0 ur texten, 1 i figuren); `l3` · lösning · skiss · 0 ungef. / 6 exakta (0 ur texten, 6 i figuren)
- **GeoGebra:** **ja** · 3d · området `U:\ x + y \le z \le 1,\ x \ge 0,\ y \ge 0` (tetraeder)
- **Risker/anteckningar:** f är okänd och ritas inte. Tetraedern ritas som polyeder/randytor; hörnen står i figurtexten, inte i olikheterna (räknas fram).

#### Uppgift 6 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren); `l1` · lösning · skiss · 1 ungef. / 1 exakta (0 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · vektorfältet `\mathbf{F}(x, y) = (3x^2 + y^2)\,\mathbf{i} + 2xy\,\mathbf{j}`; kurvan `C:\ \begin{cases} x = 3t(2t - 1) + (t - 1)^2 \\ y = t(2t - 1) + 2(t - 1)^2 \end{cases}`, `(0 \le t \le 1)`, från t = 0 till t = 1
- **Risker/anteckningar:** Pilarna växer kvadratiskt: normeras.

#### Uppgift 7 · Tenta 9 jan 2024 (`M0055M_2024-01-09_u7`)
- **Figurer:** `l1` · lösning · skiss · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l2` · lösning · skiss · 1 ungef. / 2 exakta (1 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ z = 9 - x^2 - y^2,\ z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = zy^3\,\mathbf{i} + xy\,\mathbf{j} + (y^2 + 2z)\,\mathbf{k}`
- **Risker/anteckningar:** 3D-fält (y³-term, stora pilar): normeras.

### Tenta 14 mars 2024 (`M0055M_2024-03-14`)

#### Uppgift 1 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ellipsoiden `x^2 + 9y^2 + 4z^2 = 17`; planet `x - 8z = 0`
- **Risker/anteckningar:** Planet är obegränsat (GeoGebra ritar det i vyn; kapas visuellt). Ellipsoiden implicit, men andragradsyta fungerar direkt.

#### Uppgift 2 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x + y + \frac{4}{xy^2}`
- **Risker/anteckningar:** Odefinierad längs x = 0 och y = 0 (går mot ±∞): ruta och z-fönster måste kapas, GeoGebra kan rita lodräta 'väggar'.

#### Uppgift 3 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = xy - x - 3y`; triangeln `T` med hörn i `(0, 0)`, `(5, 0)` och `(0, 5)`
- **Risker/anteckningar:** Ytan kapas, gärna till T.

#### Uppgift 4 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · integrationsområdet ur gränserna i `I = \int_{1/2}^{1} \left( \int_1^{1/x} ye^{xy}\, dy \right) dx`, dvs 1/2 ≤ x ≤ 1, 1 ≤ y ≤ 1/x
- **Risker/anteckningar:** Området står bara som integrationsgränser (olikheterna är en direkt omskrivning). (a) ber om en skiss: GeoGebra visar svaret, OK enligt beslut 2. Integranden ritas inte.

#### Uppgift 5 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u5`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · halvklotet `H:\ x^2 + y^2 + z^2 \le a^2,\ z \ge 0`
- **Risker/anteckningar:** Okänd radie a > 0: skjutreglage eller a = 1 (beslut, se P4). Kroppen ritas som halvsfär + bottenskiva.
- **Osäker:** Parametern a: skjutreglage eller fast värde (princip P4)?

#### Uppgift 6 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · ellipsen `C:\ (x - 1)^2 + 4y^2 = 4`, moturs; vektorfältet ur integranden `xy\, dx + (x + y)^2\, dy`
- **Risker/anteckningar:** Fältet heter inget i texten; läses ur integranden.

#### Uppgift 7 · Tenta 14 mars 2024 (`M0055M_2024-03-14_u7`)
- **Figurer:** `u1` · uppgift · 3d · 2 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ \mathbf{r}(s, t) = (s + t)\,\mathbf{i} + st\,\mathbf{j} + (s - t)\,\mathbf{k}`, `(-1 \le s, t \le 1)`; vektorfältet `\mathbf{F}(x, y, z) = -y\,\mathbf{i} + x\,\mathbf{j} + z\,\mathbf{k}`
- **Risker/anteckningar:** Parameteryta (Surface med s och t). Orienteringen (positiv y-komponent) ritas inte. 3D-fält.

### Tenta 28 maj 2024 (`M0055M_2024-05-28`)

#### Uppgift 1 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \frac{x - y}{xy + 2}`; punkten `P = (1, -1)`
- **Risker/anteckningar:** Odefinierad längs hyperbeln xy = −2 (går mot ±∞): kapa ruta/z-fönster, annars lodräta väggar. Taylorpolynomet är svaret och ritas inte.

#### Uppgift 2 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u2`)
- **Figurer:** `l1` · lösning · skiss · 1 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `g(x) = f(x, x^2, x^3)`, inget konkret att rita.

#### Uppgift 3 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 2\ln x + \ln y - 4x - y`
- **Risker/anteckningar:** Definierad bara för x > 0, y > 0, går mot −∞ vid axlarna: ruta och z-fönster kapas.

#### Uppgift 4 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u4`)
- **Figurer:** `u1` · uppgift · 2d · 1 ungef. / 2 exakta (0 ur texten, 2 i figuren); `l1` · lösning · skiss · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren); `l2` · lösning · skiss · 2 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · (a) triangeln med hörn `O = (0, 0)`, `A = (1, 0)`, `B = (0, 1)`; (b) triangeln med hörn `O = (0, 0)`, `A = (4, 1)`, `B = (2, 3)`
- **Risker/anteckningar:** Två deluppgifter med olika trianglar i samma bild (de överlappar; olika färger). Punkterna A och B har olika värden i (a) och (b): namnge t.ex. A_a, A_b. Integranden ritas inte.

#### Uppgift 5 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · sfären `x^2 + y^2 + (z - 1)^2 = 1`; sfären `x^2 + y^2 + z^2 = 1`; skärningskurvan `C:\ \begin{cases} x^2 + y^2 + (z - 1)^2 = 1 \\ x^2 + y^2 + z^2 = 1 \end{cases}`; området `U:\ \begin{cases} x^2 + y^2 + (z - 1)^2 \le 1 \\ x^2 + y^2 + z^2 \le 1. \end{cases}` (linsen)
- **Risker/anteckningar:** C som skärning av två sfärer (Intersect) bör fungera i GeoGebra; att C är en cirkel är svaret i (a), OK enligt beslut 2. Linsen U ritas som två sfärkalotter (randytor).

#### Uppgift 6 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y, z) = e^{y + 2z}(\mathbf{i} + x\,\mathbf{j} + 2x\,\mathbf{k})`; sträckan från `(1, 0, 0)` till `(1, 1, 1)`
- **Risker/anteckningar:** Exponentialfaktor: pilarna normeras. 3D-fält plottrigt.

#### Uppgift 7 · Tenta 28 maj 2024 (`M0055M_2024-05-28_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l1` · lösning · skiss · 2 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ z = 2 - x^2 - 2y^2,\ z \ge x^2`; ytan `z = x^2` (den Y ligger ovanför); vektorfältet `\mathbf{F}(x, y, z) = x\,\mathbf{i} + y\,\mathbf{j} + 2z\,\mathbf{k}`
- **Risker/anteckningar:** Y måste kapas till z ≥ x² (projektionen räknas fram i fas 3). Parabolisk cylinder obegränsad: kapas.

### Tenta 29 aug 2024 (`M0055M_2024-08-29`)

#### Uppgift 1 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `Y_1:\ xz^2 - 2xyz + y^2 = 1`; planet `Y_2:\ y = 2z`; punkten `P = (1, 2, 1)`; skärningskurvan `C` mellan Y₁ och Y₂
- **Risker/anteckningar:** Implicit tredjegradsyta: GeoGebras 3D-räknare ritar implicita ytor men långsamt/grovt; skärningskurvan mellan en implicit yta och ett plan kanske inte går med Intersect (kan behöva parametriseras i fas 3). Planet obegränsat.
- **Osäker:** Går den implicita kubiska ytan Y₁ och skärningskurvan C att rita i GeoGebra? Provas i fas 3.

#### Uppgift 2 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 2x^3 + y^2 - 6xy`
- **Risker/anteckningar:** Obegränsad, kubisk: ruta och z-fönster.

#### Uppgift 3 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta (ett plan) `f(x, y) = x + 4y`; bivillkorskurvan `4x^2 - 3xy + y^2 = 11`
- **Risker/anteckningar:** Lagrange med f(x, y) och en kurva (princip P5): 3D med f som plan, eller graphing med bara kurvan.

#### Uppgift 4 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \min\{x, y\}`; kvadraten ur gränserna `\int_0^1\int_0^1`, dvs 0 ≤ x, y ≤ 1
- **Risker/anteckningar:** Här är integranden en namngiven funktion, så den ritas som yta (undantag från P3). Annars bara kvadraten.
- **Osäker:** Ska integranden f = min{x, y} ritas som yta (den är uppgiftens funktion), eller bara kvadraten (princip P3)?

#### Uppgift 5 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u5`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (1 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · 3d · kroppen `U:\ \begin{cases} y \ge x^2, \\ 0 \le z \le 1 - y. \end{cases}`
- **Risker/anteckningar:** Kroppen avgränsas av y = x², z = 0 och z = 1 − y; att y ≤ 1 följer av olikheterna. Ritas som randytor, kapade.

#### Uppgift 6 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 1 ungef. / 1 exakta (0 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C`: den del av `y = 2x - x^2` som genomlöps från `(0, 0)` till `(2, 0)`; vektorfältet ur integranden `\left( y - 2xe^{y - x^2} \right) dx + \left( x^2 + e^{y - x^2} \right) dy`
- **Risker/anteckningar:** Fältet heter inget i texten; läses ur integranden. e^{y−x²}: pilarna normeras.

#### Uppgift 7 · Tenta 29 aug 2024 (`M0055M_2024-08-29_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l1` · lösning · skiss · 1 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · 3d · tetraedern `T:\ \begin{cases} 2x + y + z \le 2 \\ x, y, z \ge 0. \end{cases}`; den sneda sidan `Y:\ \begin{cases} 2x + y + z = 2 \\ x, y, z \ge 0, \end{cases}`; vektorfältet `\mathbf{F}(x, y, z) = z\,\mathbf{i} + (y - z)\,\mathbf{j} + x\,\mathbf{k}`
- **Risker/anteckningar:** Hörnen (1,0,0), (0,2,0), (0,0,2) räknas fram (står i figurtexten). Tetraedern som polyeder.

### Tenta 23 okt 2024 (`M0055M_2024-10-23`)

#### Uppgift 1 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `x\ln y + y\ln z = x - y`; punkten `P = (2, 1, e)`
- **Risker/anteckningar:** Implicit yta med logaritmer: osäkert om GeoGebras implicita 3D-ytor klarar ln; den kan lösas ut som z = e^{(x − y − x ln y)/y} för y > 0 (härledning i fas 3). Definierad bara för y, z > 0.
- **Osäker:** Den implicita ytan med ln: ritas den direkt eller måste den lösas ut för z?

#### Uppgift 2 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \sqrt{2x + 3y}`; punkten `P = (-1, 2)`
- **Risker/anteckningar:** Definierad bara där 2x + 3y ≥ 0 (halvplan).

#### Uppgift 3 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u3`)
- **Figurer:** `u1` · uppgift · nivakurvor · 3 ungef. / 2 exakta (2 ur texten, 0 i figuren) · **redan ritad**
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \frac{3x + 4y}{x^2 + y^2 + 25}`; punkterna `(3, 4)` och `(-3, -4)`; området `D:\ x^2 + y^2 \le 100`
- **Risker/anteckningar:** f ligger mellan ca −0,5 och 0,5 medan D har radie 10: z-axeln måste förstoras (inte 1:1:1), annars blir ytan platt. Figuren i uppgiften är en nivåkurvsplot: graphing med nivåkurvor vore ett alternativ.

#### Uppgift 4 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · cirkelskivan `D` `x^2 + y^2 \le 1`
- **Risker/anteckningar:** Bara enhetsskivan: liten nytta. Integranderna `x - y` och `|x - y|` ritas inte (P3).

#### Uppgift 5 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · kroppen `U:\ \begin{cases} x^2 \le y \le 1, \\ 0 \le z \le 1 - y. \end{cases}`
- **Risker/anteckningar:** f är godtycklig och ritas inte. Samma kropp som 2024-08-29 u5.

#### Uppgift 6 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · kurvan `C:\ \mathbf{r}(t) = t^2\,\mathbf{i} + t^3\,\mathbf{j} + t^4\,\mathbf{k}`, `(1 \le t \le 2)`; vektorfältet ur integranden `(\ln z - \ln y)\, dx + \frac{\ln z - \ln x}{\sqrt{x}}\, dy + \frac{\ln y - \ln x}{x}\, dz`
- **Risker/anteckningar:** Kurvan är utdragen (x 1–4, y 1–8, z 1–16): ej 1:1:1. Fältet definierat bara för x, y, z > 0. Fältet heter inget i texten.

#### Uppgift 7 · Tenta 23 okt 2024 (`M0055M_2024-10-23_u7`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · området `U:\ \begin{cases} x^2 + y^2 + (z - 1)^2 \le 1 \\ x^2 + y^2 + z^2 \le 1. \end{cases}` (linsen; randen består av delar av de två sfärerna); vektorfältet `\mathbf{F}(x, y, z) = xz\,\mathbf{i} - x\,\mathbf{j} + y^2\,\mathbf{k}`
- **Risker/anteckningar:** Samma lins som 2024-05-28 u5, plus fältet.

### Tenta 14 jan 2025 (`M0055M_2025-01-14`)

#### Uppgift 1 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u1`)
- **Figurer:** `l1` · lösning · skiss · 5 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ 4x^2 - 3xy + y^2 = 11`; punkten `P = (2, 5)`
- **Risker/anteckningar:** Normal, tangent och tangentlinje är svaren och ritas inte.

#### Uppgift 2 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u2`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `g(x, y) = f(x, x^2 y)`.

#### Uppgift 3 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \ln(x + y) + x^2 - y`
- **Risker/anteckningar:** Definierad bara för x + y > 0.

#### Uppgift 4 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u4`)
- **Figurer:** `u1` · uppgift · 2d · 1 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 2 ungef. / 3 exakta (1 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · fyrhörningen `U` med hörn `O = (0, 0)`, `A = (1, 1)`, `B = (0, 3)` och `C = (-1, 1)`
- **Risker/anteckningar:** Integranden ritas inte.

#### Uppgift 5 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 1 ungef. / 4 exakta (0 ur texten, 4 i figuren)
- **GeoGebra:** **ja** · 3d · paraboloiden `z = x^2 + 3y^2`; paraboloiden `z = 8 - x^2 - y^2`; skärningskurvan `C`
- **Risker/anteckningar:** Skärning mellan två andragradsytor går inte alltid med Intersect i GeoGebra; C kan behöva parametriseras (projektionen är svaret i (a), OK). Ytorna kapas vid skärningen.

#### Uppgift 6 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y, z) = (2x\ln y - yz)\,\mathbf{i} + \left( \frac{x^2}{y} - xz \right)\mathbf{j} - xy\,\mathbf{k}`; sträckan från `(1, 1, 1)` till `(5, 2, 3)`
- **Risker/anteckningar:** Fältet definierat bara för y > 0: pilarnas rutnät läggs där. Pilarna normeras.

#### Uppgift 7 · Tenta 14 jan 2025 (`M0055M_2025-01-14_u7`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren); `l1` · lösning · skiss · 2 ungef. / 0 exakta (0 ur texten, 0 i figuren); `l2` · lösning · skiss · 2 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `\begin{cases} x = \sin s\cos t \\ y = \sin s\sin t \\ z = \cos s \end{cases}`, `0 \le s \le \frac{\pi}{3},\ 0 \le t \le 2\pi`; enhetssfären `x^2 + y^2 + z^2 = 1` (Y är delen med `z \ge \frac{1}{2}`); vektorfältet `\mathbf{F}(x, y, z) = c\,\mathbf{k}`
- **Risker/anteckningar:** Okänd konstant c (P4): reglage eller c = 1. Hela sfären bara som genomskinlig bakgrund (eller utelämnas).

### Tenta 13 mars 2025 (`M0055M_2025-03-13`)

#### Uppgift 1 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u1`)
- **Figurer:** –
- **GeoGebra:** **delvis** · 3d · punkten `P = (1, 1, 1)`; riktningen `\mathbf{v} = 2\,\mathbf{i} - 2\,\mathbf{j} + \mathbf{k}` (som vektor från P)
- **Går inte att rita:** `f(x, y, z) = x^3 + 4xz - 3y^2` har ingen graf (tre variabler).
- **Risker/anteckningar:** Princip P2: bara punkt och vektor.
- **Osäker:** Nej eller delvis? Bara punkt och riktningsvektor (princip P2).

#### Uppgift 2 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \ln(x + y) + x^2 - y`; punkten `P = (-1/2, 3/2)`
- **Risker/anteckningar:** Definierad bara för x + y > 0. Taylorpolynomet är svaret och ritas inte.

#### Uppgift 3 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^2`; bivillkorskurvan `17x^2 + 12xy + 8y^2 = 100`
- **Risker/anteckningar:** Princip P5 (3D eller bara kurvan i graphing).

#### Uppgift 4 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u4`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 4 exakta (4 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · området `U:\ \frac{4}{x + 1} \le y \le 7 - 2x`
- **Risker/anteckningar:** **Olikheten ensam beskriver också en obegränsad del för x < −1** (där 4/(x+1) < 0). Det avsedda området (figuren) ligger mellan skärningspunkterna (−1/2, 8) och (3, 1), som inte står i texten: x-gränserna måste läggas till. f är godtycklig.
- **Osäker:** Området U: olikheten gäller också för alla x < −1; ska GeoGebra begränsas till −1/2 ≤ x ≤ 3 som i figuren?

#### Uppgift 5 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u5`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 6 exakta (4 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · 3d · kroppen `U:\ \begin{cases} 1 \le z \le 3 \\ (x, y) \in D(z), \end{cases}`; tvärsnittet `D(z):\ 1 \le x \le z,\ 1 \le y \le z,\ z \le x + y`
- **Risker/anteckningar:** Kroppen är en polyeder (plan x = 1, y = 1, x = z, y = z, x + y = z, z = 3); hörnen räknas fram. Tvärsnittet D(z) beror på z: reglage för z eller ett fast z (P4).
- **Osäker:** Tvärsnittet D(z): reglage för z, ett fast z, eller bara kroppen U?

#### Uppgift 6 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln (kurvan `C`, moturs) genom `A = (-1, 0)`, `B = (0, -1)` och `P = (1, 1)`; vektorfältet ur integranden `xy\, dx + (x^2 + 3x)\, dy`
- **Risker/anteckningar:** Fältet heter inget i texten.

#### Uppgift 7 · Tenta 13 mars 2025 (`M0055M_2025-03-13_u7`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `Y:\ z = \frac{1 - x^2 - y^2}{2},\ z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = z\,\mathbf{i} + 0\,\mathbf{j} + (x^2 + 2z)\,\mathbf{k}`
- **Risker/anteckningar:** Ytan kapas vid z = 0.

### Tenta 28 maj 2025 (`M0055M_2025-05-28`)

#### Uppgift 1 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ellipsoiden `x^2 + 3y^2 + 3z^2 = 10`; punkten `P` `(2, 1, -1)`; planet `x + 2y + 4z = 0`; skärningskurvan `C` mellan ellipsoiden och planet
- **Risker/anteckningar:** Planet obegränsat. Skärning ellipsoid–plan går med IntersectConic/Intersect. Tangentplanet är svaret i (a) och ritas inte.

#### Uppgift 2 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^3 + x^2 + 4xy - 2y^2`
- **Risker/anteckningar:** Obegränsad, kubisk: ruta och z-fönster.

#### Uppgift 3 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta (ett plan) `f(x, y) = x + y`; bivillkoret `x^2 + 4y^2 = 4`
- **Risker/anteckningar:** Princip P5.

#### Uppgift 4 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u4`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 0 ungef. / 5 exakta (1 ur texten, 4 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln `T` med hörn `A = (1, 0)`, `B = (0, 1)` och `C = (-1, -1)`
- **Risker/anteckningar:** Integranderna ritas inte.

#### Uppgift 5 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 3 ungef. / 0 exakta (0 ur texten, 0 i figuren); `l2` · lösning · skiss · 1 ungef. / 3 exakta (1 ur texten, 2 i figuren)
- **GeoGebra:** **delvis** · 3d · basytan `x^2 + y^2 \le a^2` med radie `a > 0`
- **Går inte att rita:** Tältet har ingen ekvation i texten: tvärsnitten är liksidiga trianglar, och sidlängden L(x) är svaret i (b). Att rita tältet kräver härledning.
- **Risker/anteckningar:** Okänd radie a (P4). Tältet kan byggas i fas 3 ur L(x) = 2√(a² − x²) (härlett, inte citerat).
- **Osäker:** Ska tältet ritas (härlett ur L(x), som är svaret i (b)) eller bara basytan?

#### Uppgift 6 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \begin{cases} x = t^2 - 3t + 3 \\ y = 2t^2 - t + 1 \end{cases}`, `(0 \le t \le 1)`, från t = 0 till t = 1; (b) vektorfältet ur integranden `\frac{2x}{x^2 + y^2}\, dx + \frac{2y}{x^2 + y^2}\, dy`
- **Risker/anteckningar:** Fältet i (b) är singulärt i origo (utanför kurvan). Integranden i (a), `x\, dy`, ger fältet (0, x); två fält i samma bild blir rörigt: förslag att bara rita (b).

#### Uppgift 7 · Tenta 28 maj 2025 (`M0055M_2025-05-28_u7`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 4 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · halvsfären `Y:\ x^2 + y^2 + z^2 = 1,\ z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = x^3\,\mathbf{i} + y^3\sin z\,\mathbf{j} + 3y^2\cos z\,\mathbf{k}`
- **Risker/anteckningar:** 3D-fält.

### Tenta 28 aug 2025 (`M0055M_2025-08-28`)

#### Uppgift 1 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · hyperboloiden `x^2 + 4y^2 - z^2 = 4`; punkten `P = (1, 1, 1)`; planet `2x + 2y + z = 5`
- **Risker/anteckningar:** Hyperboloiden och planet är obegränsade: GeoGebra ritar dem i vyn, ruta väljs.

#### Uppgift 2 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u2`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren); `l2` · lösning · skiss · 1 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x + 2y - xy`; rektangeln `R:\ 0 \le x \le 3,\ 0 \le y \le 2`
- **Risker/anteckningar:** Ytan kapas, gärna till R.

#### Uppgift 3 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u3`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `g(x, y) = f(e^x\cos y,\ e^x\sin y)`.

#### Uppgift 4 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u4`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 3 exakta (0 ur texten, 3 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · integrationsområdet ur gränserna `\int_0^1\int_y^1 x^2\, dx\, dy` (samma gränser i (b)), dvs 0 ≤ y ≤ 1, y ≤ x ≤ 1
- **Risker/anteckningar:** Området står bara som gränser. Integranderna ritas inte.

#### Uppgift 5 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) området ur gränserna `\int_0^1\int_0^z\int_0^z`, dvs 0 ≤ z ≤ 1, 0 ≤ y ≤ z, 0 ≤ x ≤ z; (b) enhetskuben ur gränserna `\int_0^1\int_0^1\int_0^1`
- **Risker/anteckningar:** `f(x, y, z) = \max\{x, y, z\}` har ingen graf (tre variabler, och integrand). Två kroppar i samma bild (kuben genomskinlig).
- **Osäker:** Liten nytta (bara en pyramid och en kub): ja eller nej?

#### Uppgift 6 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u6`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · cirkeln `C` `x^2 + y^2 = 1`, moturs; vektorfältet ur integranden `2x^2 y\, dx + (x - y)^3\, dy`
- **Risker/anteckningar:** Fältet heter inget i texten.

#### Uppgift 7 · Tenta 28 aug 2025 (`M0055M_2025-08-28_u7`)
- **Figurer:** `u1` · uppgift · 3d · 2 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l1` · lösning · skiss · 0 ungef. / 3 exakta (0 ur texten, 3 i figuren)
- **GeoGebra:** **ja** · 3d · tetraedern `U:\ x + y \le z \le 1,\ x \ge 0,\ y \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = 2(x + y)e^z\,\mathbf{i} + 3(y + z)e^z\,\mathbf{j} + 4e^{x+y}\,\mathbf{k}`
- **Risker/anteckningar:** Samma tetraeder som 2024-01-09 u5. Exponentialtermer: pilarna normeras.

### Tenta 21 okt 2025 (`M0055M_2025-10-21`)

#### Uppgift 1 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u1`)
- **Figurer:** –
- **GeoGebra:** **delvis** · 3d · punkten `P = (2, 0, 1)`
- **Går inte att rita:** `f(x, y, z) = \frac{e^{xy}}{1 + z^2}` har ingen graf (tre variabler).
- **Risker/anteckningar:** Princip P2: bara en punkt.
- **Osäker:** Nej eller delvis? Bara punkten P (princip P2).

#### Uppgift 2 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = xy + 2x - \ln(x^2 y)`
- **Risker/anteckningar:** Definierad bara för y > 0, x ≠ 0; −∞/+∞ nära axlarna: kapas.

#### Uppgift 3 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \cos(2x + y) + \sin(xy)`; punkten `(0, 0)`
- **Risker/anteckningar:** Periodisk, obegränsad: ruta väljs kring origo. Taylorpolynomet är svaret och ritas inte.

#### Uppgift 4 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · integrationsområdet ur gränserna `\int_0^2 \left( \int_{x^2}^{4} f(x, y)\, dy \right) dx`, dvs 0 ≤ x ≤ 2, x² ≤ y ≤ 4
- **Risker/anteckningar:** Området står bara som gränser. Integranderna i (a) och (b) ritas inte.

#### Uppgift 5 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · kroppen `U:\ 0 \le z \le x^2 + y^2,\ x^2 + y^2 \le 4`; paraboloiden `z = x^2 + y^2`, planet `z = 0` och cylindern `x^2 + y^2 = 4` (randytorna, nämnda i texten)
- **Risker/anteckningar:** Randytorna kapas till kroppen. Integranden `x + y + z` ritas inte.

#### Uppgift 6 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u6`)
- **Figurer:** `u1` · uppgift · 2d · 1 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \begin{cases} x = t^2 - 3 \\ y = 2t + 1 \end{cases}`, `(-2 \le t \le 3)`, t växande; vektorfältet ur integranden `(2x - y)e^{x^2 - xy}\, dx - xe^{x^2 - xy}\, dy`
- **Risker/anteckningar:** e^{x² − xy} blir enorm längs kurvan: pilarna måste normeras. 'Punkten där y = 3' har inga koordinater i texten (räknas fram, t = 1) – ritas inte. Fältet heter inget i texten.

#### Uppgift 7 · Tenta 21 okt 2025 (`M0055M_2025-10-21_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ \begin{cases} x = u - \frac{v^2}{2} \\ y = v + \frac{u^2}{2} \\ z = uv \end{cases}`, `(u^2 + v^2 \le 1)`; vektorfältet `\mathbf{F}(x, y, z) = z\,\mathbf{k}`
- **Risker/anteckningar:** Parameterområdet är en skiva, inte en rektangel: Surface kräver omskrivning med u = r cos θ, v = r sin θ (fas 3).

### Tenta 13 jan 2026 (`M0055M_2026-01-13`)

#### Uppgift 1 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `z = f(x, y) = 20 - 3x^2 y^2`; punkten `P = (1, -2)` (djupet 8 m där, alltså (1, −2, 8) på ytan)
- **Risker/anteckningar:** Sjöns område anges inte: ytan kapas till en ruta. z är vattendjup men ritas som höjd. Obegränsad (−3x²y²).

#### Uppgift 2 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 4xy - 2y^2 - x^4`
- **Risker/anteckningar:** Obegränsad nedåt: ruta och z-fönster.

#### Uppgift 3 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u3`)
- **Figurer:** –
- **GeoGebra:** **delvis** · 3d · sfären (bivillkoret) `x^2 + y^2 + z^2 = 9`
- **Går inte att rita:** Målfunktionen `f(x, y, z) = 2x + y - 2z` har ingen graf (tre variabler).
- **Risker/anteckningar:** Princip P2.

#### Uppgift 4 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u4`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · området `T:\ |x| \le y \le \frac{x + 4}{3}`
- **Risker/anteckningar:** Olikheten ger ett begränsat område (triangeln) direkt. Integranden ritas inte.

#### Uppgift 5 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u5`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · kroppen `U:\ \begin{cases} 0 \le y \le \sqrt{x} \\ x \le z \le 1 \end{cases}`
- **Risker/anteckningar:** Randytor y = √x (parabolisk), z = x, z = 1, y = 0 kapas till kroppen.

#### Uppgift 6 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · punkterna `A = (1, 0),\ B = (0, 1),\ D = (-1, 0),\ E = (0, -1)`; (a) sträckan från A till B; (b) den slutna kurvan `A \to B \to D \to E \to A`; vektorfältet ur integranden `-y\, dx + x\, dy`
- **Risker/anteckningar:** Sträckan i (a) är en del av romben i (b): ritas i samma bild. Fältet heter inget i texten.

#### Uppgift 7 · Tenta 13 jan 2026 (`M0055M_2026-01-13_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · konytan `Y:\ z = \sqrt{x^2 + y^2},\ 0 \le z \le 2`; vektorfältet `\mathbf{F}(x, y, z) = xe^{-z}\,\mathbf{i} + yz\,\mathbf{j} + e^{-z}\,\mathbf{k}`
- **Risker/anteckningar:** 3D-fält. Normalens riktning (negativ z-komponent) ritas inte.

### Tenta 12 mars 2026 (`M0055M_2026-03-12`)

#### Uppgift 1 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · nätet, ytan `x + y^3 z = y + xz^2`; punkten `P = (1, -1, -2)`; linjen `L:\ 2x + y = 1,\ z = -2`; planet (sjöytan) `z = 0`; planet `x = 0` (där fisken börjar)
- **Risker/anteckningar:** Implicit tredjegradsyta (se 2024-08-29 u1). Linjen och planen är obegränsade. Planen z = 0 och x = 0 är sammanhang i texten; kan utelämnas.
- **Osäker:** Implicit kubisk yta (provas i fas 3); ska planen z = 0 och x = 0 med?

#### Uppgift 2 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u2`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `w = f(xz, yz)`.

#### Uppgift 3 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u3`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren); `l1` · lösning · skiss · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren); `l2` · lösning · skiss · 3 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 1 + xy - 2x + y`; triangeln `T` med hörn i `(-2, 1)`, `(2, 1)` och `(-2, 5)`
- **Risker/anteckningar:** Ytan kapas, gärna till T.

#### Uppgift 4 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u4`)
- **Figurer:** `l1` · lösning · skiss · 0 ungef. / 4 exakta (1 ur texten, 3 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · området `D:\ \frac{\sqrt{x}}{2} \le y \le 1,\ x \ge 0`
- **Risker/anteckningar:** (a) ber om en skiss: GeoGebra visar svaret, OK enligt beslut 2. Integranden `e^{y^3}` ritas inte.

#### Uppgift 5 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · kroppen `U:\ \begin{cases} 0 \le z \le 1 - y^2 \\ 0 \le x \le 2 - y - z. \end{cases}`
- **Risker/anteckningar:** Kroppen avgränsas av z = 0, z = 1 − y², x = 0 och x = 2 − y − z; ritas som randytor. y-intervallet (−1 ≤ y ≤ 1) är svaret i (a) och behövs för att kapa.

#### Uppgift 6 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u6`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 5 exakta (5 ur texten, 0 i figuren); `l1` · lösning · skiss · 1 ungef. / 1 exakta (0 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \begin{cases} x = 4t^3 + 3t^2 - 3t \\ y = -4t^3 + t^2 + 3t \end{cases}`, `(-1 \le t \le 1)`; vektorfältet ur integranden i sista deluppgiften: `\ln(1 + e^y)\, dx + \frac{xe^y}{1 + e^y}\, dy`
- **Risker/anteckningar:** Två deluppgifter märkta (b). Den första, `(x + y)\, dy`, ger fältet (0, x + y); två fält i en bild blir rörigt: förslag att bara rita det sista. (a) ber om orienteringen: GeoGebra visar den (OK).

#### Uppgift 7 · Tenta 12 mars 2026 (`M0055M_2026-03-12_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l1` · lösning · skiss · 2 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · ytan `Y:\ \begin{cases} x = s\cos t \\ y = s\sin t \\ z = 3e^{-s} \end{cases}`, `(0 \le s \le 1,\ 0 \le t \le 2\pi)`; vektorfältet `\mathbf{F}(x, y, z) = -yz\,\mathbf{i} + xz\,\mathbf{j} + z\,\mathbf{k}`
- **Risker/anteckningar:** 3D-fält.

## Problemseminarier

### Problemseminarium 1 (`M0068M_seminarie_PS1`)

#### Uppgift 1 · Problemseminarium 1 (`M0068M_seminarie_PS1_u1`)
- **Figurer:** `u1` · uppgift · 2d · 3 ungef. / 2 exakta (1 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \begin{cases} x = t^3 - 4t \\ y = t^2 \end{cases}`, `(-\infty < t < \infty)`; punkten `(x, y) = (3, 1)`
- **Risker/anteckningar:** Alla t: kapas (figuren visar ungefär −2,5 ≤ t ≤ 2,5). Tangentvektorn är svaret och ritas inte.

#### Uppgift 2 · Problemseminarium 1 (`M0068M_seminarie_PS1_u2`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · ellipsen `(2x - 1)^2 + 6y^2 = 3`
- **Risker/anteckningar:** Parametriseringen är svaret och ritas inte.

#### Uppgift 3 · Problemseminarium 1 (`M0068M_seminarie_PS1_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · nivåkurvan `f(x, y) = 3x^2 + xy + y^2 = 3`; punkten `(-1, 1)`
- **Risker/anteckningar:** Alternativ: 3D med f som yta; nivåkurvan räcker.

#### Uppgift 4 · Problemseminarium 1 (`M0068M_seminarie_PS1_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `(z^2 + xy)^2 = x^2 + z^3`; punkten `(1, -1, 2)`
- **Risker/anteckningar:** Implicit fjärdegradsyta: osäkert hur väl GeoGebra ritar den.
- **Osäker:** Implicit fjärdegradsyta: går den att rita läsbart? Provas i fas 3.

#### Uppgift 5 · Problemseminarium 1 (`M0068M_seminarie_PS1_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 3 exakta (3 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · sfären `x^2 + y^2 + z^2 = 2`; sadelytan `z = x^2 - y^2`; skärningskurvan `C` (systemet); punkten `P = (1, -1, 0)`
- **Risker/anteckningar:** Skärning sfär–sadel med Intersect kanske inte fungerar; kan behöva parametriseras. Sadelytan kapas.

#### Uppgift 6 · Problemseminarium 1 (`M0068M_seminarie_PS1_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `z = x^2 - y^2`; planet `6x - 4y - z = C` med okänd konstant C
- **Risker/anteckningar:** Konstanten C är det som söks: reglage för C (P4), eller ett fast värde.
- **Osäker:** Planet med okänd konstant C: reglage, fast värde, eller bara ytan?

#### Uppgift 7 · Problemseminarium 1 (`M0068M_seminarie_PS1_u7`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `T(x, y) = 5x^3 - 6xy`; punkten `P = (2, 2)` (T = 16 där)
- **Risker/anteckningar:** Kubisk, obegränsad: ruta och z-fönster.

#### Uppgift 8 · Problemseminarium 1 (`M0068M_seminarie_PS1_u8`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \frac{x^2}{1 + xy}`; punkten `(1, 1)`; riktningen `\mathbf{v} = \mathbf{i} - \mathbf{j}` (vektor från punkten)
- **Risker/anteckningar:** Odefinierad längs xy = −1: kapa.

#### Uppgift 9 · Problemseminarium 1 (`M0068M_seminarie_PS1_u9`)
- **Figurer:** –
- **GeoGebra:** **nej**. f och punkten (a, b) är okända; bara enhetsvektorerna u och v är givna, och de säger inget utan punkt och funktion.

#### Uppgift 10 · Problemseminarium 1 (`M0068M_seminarie_PS1_u10`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `z = f(x, y)` i polära koordinater.

#### Uppgift 11 · Problemseminarium 1 (`M0068M_seminarie_PS1_u11`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okända y(x), u(x, y), f(x, y, u).

#### Uppgift 12 · Problemseminarium 1 (`M0068M_seminarie_PS1_u12`)
- **Figurer:** –
- **GeoGebra:** **nej**. Kedjeregel med okänd f: `g(x, y) = f(2x + 3y,\, xy)`.

### Problemseminarium 2 (`M0068M_seminarie_PS2`)

#### Uppgift 1 · Problemseminarium 2 (`M0068M_seminarie_PS2_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \arctan\left(\frac{y}{x}\right)`; punkten `P = (1, \sqrt{3})`
- **Risker/anteckningar:** Odefinierad och språng längs x = 0: kapa/varning för lodrät vägg.

#### Uppgift 2 · Problemseminarium 2 (`M0068M_seminarie_PS2_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \ln(x + y) + x^2 - y`; punkten `P = (-1/2,\, 3/2)`
- **Risker/anteckningar:** Samma som M0055M 2025-03-13 u2. Definierad för x + y > 0.

#### Uppgift 3 · Problemseminarium 2 (`M0068M_seminarie_PS2_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 4xy - 2y^2 - x^4`
- **Risker/anteckningar:** Samma som M0055M 2026-01-13 u2.

#### Uppgift 4 · Problemseminarium 2 (`M0068M_seminarie_PS2_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = \ln(x + y) + x^2 - y`
- **Risker/anteckningar:** Samma som M0055M 2025-01-14 u3.

#### Uppgift 5 · Problemseminarium 2 (`M0068M_seminarie_PS2_u5`)
- **Figurer:** `u1` · uppgift · nivakurvor · 6 ungef. / 0 exakta (0 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = (x^2 + y)\,e^{-x^2 - 4y^2}`
- **Risker/anteckningar:** Värden bara −0,2…0,37: z-axeln förstoras. Uppgiftens figur är en nivåkurvsplot; graphing med nivåkurvor (ContourPlot) är ett alternativ.

#### Uppgift 6 · Problemseminarium 2 (`M0068M_seminarie_PS2_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `T(x, y) = 5xy + 20`; cirkeln `x^2 + y^2 = 4`
- **Risker/anteckningar:** Princip P5 (funktion + kurva).

#### Uppgift 7 · Problemseminarium 2 (`M0068M_seminarie_PS2_u7`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^2 + 4y`; ellipsen `3x^2 + 4y^2 = 12`
- **Risker/anteckningar:** Princip P5.

#### Uppgift 8 · Problemseminarium 2 (`M0068M_seminarie_PS2_u8`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = y(1 - 3xy)`; triangeln `T:\ 0 \le x \le 1,\ 0 \le y \le x`
- **Risker/anteckningar:** Ytan kapas, gärna till T.

#### Uppgift 9 · Problemseminarium 2 (`M0068M_seminarie_PS2_u9`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 4 exakta (2 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^3 - xy + \frac{y^2}{2}`; området `U:\ x^2 \le y \le 1`
- **Risker/anteckningar:** Ytan kapas, gärna till U.

#### Uppgift 10 · Problemseminarium 2 (`M0068M_seminarie_PS2_u10`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta (ett plan) `f(x, y) = x + 3y`; bivillkoret (ellipsen) `x^2 + 3xy + 4y^2 = 4`
- **Risker/anteckningar:** Princip P5.

#### Uppgift 11 · Problemseminarium 2 (`M0068M_seminarie_PS2_u11`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (1 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `x^3 - 3xy + y^3 = 0` med `x \ge 0` och `y \ge 0`
- **Risker/anteckningar:** f(x, y) = x är trivial (planet z = x), därför graphing. En implicit kurva kan inte begränsas till x, y ≥ 0 direkt: hela Descartes blad ritas, eller slingan parametriseras (fas 3). Den lodräta tangentlinjen i figuren är svaret och ritas inte.

#### Uppgift 12 · Problemseminarium 2 (`M0068M_seminarie_PS2_u12`)
- **Figurer:** –
- **GeoGebra:** **delvis** · 3d · ellipsoiden (bivillkoret) `\frac{x^2}{4} + y^2 + z^2 = 4`
- **Går inte att rita:** `f(x, y, z) = x^2 + y^2 + 3(z - 1)^2` har ingen graf (tre variabler).
- **Risker/anteckningar:** Princip P2.

### Problemseminarium 3a (`M0068M_seminarie_PS3a`)

#### Uppgift 1 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u1`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 4 exakta (4 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · det ändliga området mellan kurvan `y = x^2` och linjen `y = x + 2`
- **Risker/anteckningar:** Skärningspunkterna står inte i texten (tipset ber studenten räkna fram dem); området ritas mellan kurvorna med x-gränser från fas 3.

#### Uppgift 2 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u2`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 4 exakta (4 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · området `U:\ \frac{4}{x + 1} \le y \le 7 - 2x`
- **Risker/anteckningar:** **Samma fälla som M0055M 2025-03-13 u4:** olikheten gäller också för alla x < −1. Det avsedda området ligger mellan (−1/2, 8) och (3, 1).
- **Osäker:** Samma fråga som 2025-03-13 u4 (begränsa till −1/2 ≤ x ≤ 3?).

#### Uppgift 3 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u3`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln `T` med hörn i `(-1, 0)`, `(0, 0)` och `(1, 2)` (definierad i figuren; tipset nämner sidorna `y = 0`, `y = 2x`)
- **Risker/anteckningar:** Triangeln finns bara i figuren (hörnen utskrivna där). Tredje sidans ekvation är 'y = ?' i tipset, alltså en del av uppgiften (OK att visa). Integranden ritas inte.

#### Uppgift 4 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · integrationsområdet ur gränserna `I = \int_0^3 \int_{x^2}^9 x\cos(y^2)\, dy\, dx`, dvs 0 ≤ x ≤ 3, x² ≤ y ≤ 9
- **Risker/anteckningar:** Området står bara som gränser. Integranden ritas inte.

#### Uppgift 5 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · kvartscirkeln `D:\ x^2 + y^2 \le 9,\ x \ge 0,\ y \ge 0`
- **Risker/anteckningar:** Integranden `2xy` ritas inte.

#### Uppgift 6 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · området `D:\ 1 \le x^2 + y^2 \le 4,\ y \ge 0`
- **Risker/anteckningar:** **Redan klar i kommandon.js.** Integranden ritas inte.

#### Uppgift 7 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u7`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 1 exakta (0 ur texten, 1 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · romben `Q:\ |x| + |y| \le 1`
- **Risker/anteckningar:** Integranden ritas inte. Symmetrilinjerna i tipset ritas inte (ledtråd).

#### Uppgift 8 · Problemseminarium 3a (`M0068M_seminarie_PS3a_u8`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln `T` med hörn i `(0, 0)`, `(2, 3)` och `(-1, 2)` (definierad i figuren)
- **Risker/anteckningar:** Triangeln finns bara i figuren. Variabelbytet och T′ i tipset ritas inte (ledtråd). Integranden ritas inte.

### Problemseminarium 3b (`M0068M_seminarie_PS3b`)

#### Uppgift 1 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u1`)
- **Figurer:** `l1` · lösning · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · området `U:\ 0 \le x \le y \le z \le 1` (tetraeder)
- **Risker/anteckningar:** Uppgiften frågar 'Kan du rita en tredimensionell figur av området?': GeoGebra visar svaret, OK enligt beslut 2. Hörnen räknas fram.

#### Uppgift 2 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u2`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · tetraedern `T` med hörn `A = (1, 0, 0)`, `B = (0, 1, 0)`, `C = (0, -1, 0)` och `D = (0, 0, 1)`; planen `x + y + z = 1` och `x - y + z = 1` (som tetraederns sidor)
- **Risker/anteckningar:** Planen är obegränsade: visas bara som sidoytor. Integranden ritas inte.

#### Uppgift 3 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u3`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren); `l1` · lösning · 3d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · konen `K:\ 0 \le z \le 1 - \sqrt{x^2 + y^2}`
- **Risker/anteckningar:** Kroppen som konyta + bottenskiva. Integranden ritas inte.

#### Uppgift 4 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · halvklotet `H:\ x^2 + y^2 + z^2 \le 1,\ z \ge 0`
- **Risker/anteckningar:** Integranden ritas inte.

#### Uppgift 5 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · paraboloiden `z = x^2 + 3y^2`; paraboloiden `z = 8 - x^2 - y^2`; skärningskurvan `C`
- **Risker/anteckningar:** Samma som M0055M 2025-01-14 u5.

#### Uppgift 6 · Problemseminarium 3b (`M0068M_seminarie_PS3b_u6`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · skålen `S:\ \frac{x^2}{16} + \frac{y^2}{9} \le 1 + \frac{z^2}{4},\ 0 \le z \le 1`
- **Risker/anteckningar:** Sidoytan är en del av en enmantlad hyperboloid (implicit andragradsyta) som måste kapas till 0 ≤ z ≤ 1; botten och öppningen är ellipsskivor. Figuren i originalet är inte skalenlig (GeoGebra blir korrekt).

### Problemseminarium 4 (`M0068M_seminarie_PS4`)

#### Uppgift 1 · Problemseminarium 4 (`M0068M_seminarie_PS4_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) `\mathbf{F}(x, y) = 2xy\,\mathbf{i} + (x^2 - y^2)\,\mathbf{j}`; (b) `\mathbf{F}(x, y) = (1 + xy)\,\mathbf{i} + x^2\,\mathbf{j}`; (c) `\mathbf{F}(x, y) = (1 + xy)e^{xy}\,\mathbf{i} + x^2 e^{xy}\,\mathbf{j}`; (d) `\mathbf{F}(x, y, z) = \dfrac{2xy}{x^2 + e^z}\,\mathbf{i} + \ln(x^2 + e^z)\,\mathbf{j} + \dfrac{ye^z}{x^2 + e^z}\,\mathbf{k}`; (e) `\mathbf{F}(x, y, z) = 2xz\,\mathbf{i} - 3yx\,\mathbf{j} + zy\,\mathbf{k}`
- **Risker/anteckningar:** Fem fält (tre plana, två i rummet) i en bild blir oläsligt: alla läggs in men bara ett visas åt gången (synligheten växlas i algebrafönstret, vanlig GeoGebra). Plana fält i planet z = 0.
- **Osäker:** Fem fält i samma uppgift: alla i en 3D-bild med synligheten avslagen för alla utom ett, eller två bilder (2D/3D)?

#### Uppgift 2 · Problemseminarium 4 (`M0068M_seminarie_PS4_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y) = \left( Axy - z^3 \right)\mathbf{i} + x^2\,\mathbf{j} + Bxz^2\,\mathbf{k}` med konstanterna A och B
- **Risker/anteckningar:** Fältet beror på z fast det står F(x, y) i texten (originalets skrivning). A och B är det som söks: reglage (P4) eller utelämnas.
- **Osäker:** Konstanterna A och B (svaret): reglage, eller ingen knapp alls?

#### Uppgift 3 · Problemseminarium 4 (`M0068M_seminarie_PS4_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · sträckan `C` från `(-1, 0)` till `(1, 3)`; vektorfältet `\mathbf{F} = y^2\,\mathbf{i} + (xy + y)\,\mathbf{j}` (namngivet i tipset)
- **Risker/anteckningar:** Fältet står i tipset, men är samma som integranden.

#### Uppgift 4 · Problemseminarium 4 (`M0068M_seminarie_PS4_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \mathbf{r}(t) = \frac{t^2 + t - 1}{t^2 + 1}\,\mathbf{i} + \frac{t^3 - t}{t + 1}\,\mathbf{j}`, `(0 \le t \le 2)`; vektorfältet `\mathbf{F}(x, y) = (1 + xy)e^{xy}\,\mathbf{i} + x^2 e^{xy}\,\mathbf{j}`
- **Risker/anteckningar:** e^{xy}: pilarna normeras.

#### Uppgift 5 · Problemseminarium 4 (`M0068M_seminarie_PS4_u5`)
- **Figurer:** `u1` · uppgift · 2d · 0 ungef. / 2 exakta (2 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · kurvan `C:\ \begin{cases} x = t^2 - 3t + 3 \\ y = 2t^2 - t + 1 \end{cases}`, `(0 \le t \le 1)`; (b) vektorfältet ur integranden `\frac{2x}{x^2 + y^2}\, dx + \frac{2y}{x^2 + y^2}\, dy`
- **Risker/anteckningar:** Samma som M0055M 2025-05-28 u6 (fältet (0, x) i (a) utelämnas förslagsvis).

#### Uppgift 6 · Problemseminarium 4 (`M0068M_seminarie_PS4_u6`)
- **Figurer:** `u1` · uppgift · 2d · 1 ungef. / 2 exakta (0 ur texten, 2 i figuren)
- **GeoGebra:** **ja** · graphing (2D) · triangeln `C` med hörn i `(0, 0)`, `(1, 3)` och `(-2, 1)`, moturs (definierad i figuren); vektorfältet ur integranden `(x - y)\, dx + (x + y)\, dy`
- **Risker/anteckningar:** Kurvan finns bara i figuren (hörnen utskrivna där). Fältet heter inget i texten.

### Problemseminarium 5 (`M0068M_seminarie_PS5`)

#### Uppgift 1 · Problemseminarium 5 (`M0068M_seminarie_PS5_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) `\mathbf{F}(x, y, z) = 2xz\,\mathbf{i} - 3yx\,\mathbf{j} + zy\,\mathbf{k}`; (b) `\mathbf{F}(x, y, z) = e^x\cos y\,\mathbf{i} - e^x\sin y\,\mathbf{j} + ze^x\,\mathbf{k}`; (c) `\mathbf{F}(x, y, z) = ye^z\,\mathbf{i} + \dfrac{ye^z}{x^2 + e^z}\,\mathbf{j} - \ln(x^2 + e^z)\,\mathbf{k}`
- **Risker/anteckningar:** Tre 3D-fält, bara fält (inga ytor/kurvor): liten nytta och plottrigt. Ett åt gången synligt.
- **Osäker:** Rena fältuppgifter (divergens/rotation) utan kurva eller yta: ja eller nej? Gäller PS5 u1–u3 och PS4 u1–u2.

#### Uppgift 2 · Problemseminarium 5 (`M0068M_seminarie_PS5_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) `\mathbf{F}(x, y, z) = (y - 2z)\,\mathbf{i} + (2x - 3z)\,\mathbf{j} + (4y + 3x)\,\mathbf{k}`; (b) `\mathbf{F}(x, y, z) = e^{y + 2z}\,(\mathbf{i} + x\,\mathbf{j} + 2x\,\mathbf{k})`
- **Risker/anteckningar:** Två 3D-fält; ett åt gången synligt. Se PS5 u1.

#### Uppgift 3 · Problemseminarium 5 (`M0068M_seminarie_PS5_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y, z) = 0\,\mathbf{i} + (x - 3z)\,\mathbf{j} + y\,\mathbf{k}`
- **Risker/anteckningar:** G är svaret (bara G₁ = xz givet) och ritas inte. Se PS5 u1.

#### Uppgift 4 · Problemseminarium 5 (`M0068M_seminarie_PS5_u4`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · paraboloiden `Y:\ z = x^2 + y^2`, parametriserad `\mathbf{r}(s, t) = s\cos t\,\mathbf{i} + s\sin t\,\mathbf{j} + s^2\,\mathbf{k}`, `(s \ge 0,\ 0 \le t < 2\pi)`
- **Risker/anteckningar:** s ≥ 0 obegränsat: kapas (t.ex. s ≤ 2). Normalen är svaret och ritas inte.

#### Uppgift 5 · Problemseminarium 5 (`M0068M_seminarie_PS5_u5`)
- **Figurer:** `u1` · uppgift · 3d · 0 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · sadelytan `Y:\ z = xy` över `(x^2 + y^2 \le 1)`
- **Risker/anteckningar:** Skivan som definitionsområde: polär parametrisering i fas 3.

#### Uppgift 6 · Problemseminarium 5 (`M0068M_seminarie_PS5_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · halvsfären `x^2 + y^2 + z^2 = 1`, `z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = x\,\mathbf{i} - z\,\mathbf{j} + y\,\mathbf{k}`
- **Risker/anteckningar:** Normalen (tipset) ritas inte.

#### Uppgift 7 · Problemseminarium 5 (`M0068M_seminarie_PS5_u7`)
- **Figurer:** `u1` · uppgift · 3d · 1 ungef. / 1 exakta (1 ur texten, 0 i figuren)
- **GeoGebra:** **ja** · 3d · sfären `x^2 + y^2 + z^2 = 4`; vektorfältet `\mathbf{F}(x, y, z) = x^3\,\mathbf{i} - y^2 z\,\mathbf{j} + (yz^2 - 2x^2 z)\,\mathbf{k}`
- **Risker/anteckningar:** x³-term: pilarna normeras.

#### Uppgift 8 · Problemseminarium 5 (`M0068M_seminarie_PS5_u8`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · kurvan `C:\ z = xy,\ x^2 + y^2 = 1`, moturs sett från `(0, 0, 1)`; vektorfältet `\mathbf{F}(x, y, x) = (xz + y)\,\mathbf{i} - (x + yz)\,\mathbf{j} + (y^2 - x^2)\,\mathbf{k}` (står så; avsett F(x, y, z)); ytan Y från Problem 5 (z = xy över enhetsskivan, se PS5 u5), eftersom `C = \partial Y` enligt kommentaren
- **Risker/anteckningar:** C måste parametriseras (cos t, sin t, cos t sin t). Ytan Y finns bara via hänvisningen till PS5 u5; kan utelämnas.

## AI-tentor

### Övningstenta A – Flervariabelanalys (M0068M) (`AI_A`)

#### Uppgift 1 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 4x^2 + y^2 - 6y`; området `K:\ 4x^2 + y^2 \le 16,\ y \ge 0`
- **Risker/anteckningar:** Ytan kapas, gärna till K.

#### Uppgift 2 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = x^3 - 3x^2 + 3xy - y^2`; punkten `(2, 1)`
- **Risker/anteckningar:** Kubisk, obegränsad: ruta och z-fönster.

#### Uppgift 3 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) parallellogrammen `\Omega:\ 0 \le x + y \le 2,\ 0 \le 2x - y \le 3`; (b) kroppen `D:\ \sqrt{x^2 + y^2} \le z \le \sqrt{8 - x^2 - y^2}`
- **Risker/anteckningar:** Två deluppgifter, olika objekt, samma bild. Hörnen till Ω räknas fram. Ledningens u, v ritas inte. Kroppen = kon + sfärkalott. Integranderna ritas inte.

#### Uppgift 4 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `Y`: `z = 4 - x^2 - y^2` där `z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} x^3 + e^{yz} \\ y^3 + \cos(xz) \\ 2 - z \end{bmatrix}`
- **Risker/anteckningar:** 3D-fält, pilarna normeras.

#### Uppgift 5 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} 2xy + z^3 \\ x^2 + az \\ 3xz^2 + 2y \end{bmatrix}` med konstanten a; kurvan `\gamma:\ \begin{cases} x = 1 + t \\ y = t^2 \\ z = \sin(\pi t/2) \end{cases}`, `0 \le t \le 1`, från `(1, 0, 0)` till `(2, 1, 1)`
- **Risker/anteckningar:** Konstanten a är svaret i (a): reglage (P4) eller fältet utelämnas.
- **Osäker:** Konstanten a (svaret i (a)): reglage, eller bara kurvan?

#### Uppgift 6 · Övningstenta A – Flervariabelanalys (M0068M) (`AI_A_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · halvringen `D:\ 1 \le x^2 + y^2 \le 4,\ y \ge 0` med randen γ positivt orienterad; vektorfältet `\mathbf{F}(x, y) = \begin{bmatrix} e^{x^2} - 2x^2 y \\ 2x + xy^2 + \cos(y^3) \end{bmatrix}`
- **Risker/anteckningar:** Området är samma som PS3a u6 (klar). e^{x²}: pilarna normeras.

### Övningstenta B – Flervariabelanalys (M0068M) (`AI_B`)

#### Uppgift 1 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = 3x^2 - 2xy + y^2 - 2x - 2y`; triangeln `K:\ 0 \le y \le 3,\ 0 \le x \le y`
- **Risker/anteckningar:** Ytan kapas, gärna till K.

#### Uppgift 2 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u2`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `z = f(x, y)` med `f(x, y) = (x^2 + y^2)e^{-x}`; punkten på ytan där `(x, y) = (1, 2)`
- **Risker/anteckningar:** e^{−x} växer för negativa x: ruta och z-fönster. Tangentplanet är svaret i (b) och ritas inte.

#### Uppgift 3 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = xy`; ellipsen `\gamma:\ x^2 + xy + y^2 = 3`
- **Risker/anteckningar:** Princip P5.

#### Uppgift 4 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · sfären `x^2 + y^2 + z^2 = 18`; paraboloiden `3z = x^2 + y^2`; kroppen `K:\ \frac{x^2 + y^2}{3} \le z \le \sqrt{18 - x^2 - y^2}`
- **Risker/anteckningar:** Ytorna kapas till kroppen. Densiteten ritas inte.

#### Uppgift 5 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · vektorfältet `\mathbf{F}(x, y) = \begin{bmatrix} y\cos x - y^3 \\ \sin x + x^3 + 2x \end{bmatrix}`; cirkelbågen `x^2 + y^2 = 9`, `y \ge 0`, moturs
- **Risker/anteckningar:** Samma uppställning som 27 aug u5 (klar).

#### Uppgift 6 · Övningstenta B – Flervariabelanalys (M0068M) (`AI_B_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · ytan `Y:\ \begin{cases} x = r\cos\theta \\ y = r\sin\theta \\ z = 4 - r^2 \end{cases}`, `0 < r < 2, \quad 0 < \theta < 2\pi`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} xz \\ y \\ 1 \end{bmatrix}`
- **Risker/anteckningar:** (a) ber om en bild: GeoGebra visar svaret (OK). Öppna intervall ritas slutna.

### Övningstenta C – Flervariabelanalys (M0068M) (`AI_C`)

#### Uppgift 1 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u1`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · funktionen som yta `f(x, y) = xy^2 + x^2 - 3x`; området `K:\ x^2 + y^2 \le 4,\ x \ge 0`
- **Risker/anteckningar:** Ytan kapas, gärna till K.

#### Uppgift 2 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u2`)
- **Figurer:** –
- **GeoGebra:** **delvis** · graphing (2D) · punkten `P:\ (x, y) = (-3, 4)`
- **Går inte att rita:** Höjden h är en okänd funktion (bara värden i P), så den kan inte ritas.
- **Risker/anteckningar:** Princip P2: bara en punkt.
- **Osäker:** Nej eller delvis? Bara punkten P (princip P2).

#### Uppgift 3 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u3`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · (a) området `\Omega:\ 1 \le x \le 2,\ y \ge 0 \text{ och } xy \le \frac{\pi}{2}`; (b) kroppen `D:\ x^2 + y^2 \le z \le 8 - x^2 - y^2`
- **Risker/anteckningar:** Två deluppgifter, olika objekt, samma bild. Integranderna ritas inte.

#### Uppgift 4 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u4`)
- **Figurer:** –
- **GeoGebra:** **ja** · graphing (2D) · cirkelsektorn `x^2 + y^2 \le 4`, `0 \le x \le y` med randen γ moturs; vektorfältet `\mathbf{F}(x, y) = \begin{bmatrix} x^2 e^x - y^3 \\ 2x^3 + x + y\sin y \end{bmatrix}`
- **Risker/anteckningar:** Pilarna normeras.

#### Uppgift 5 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u5`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · konen `Y`: `z = 3 - \sqrt{x^2 + y^2}`, `z \ge 0`; vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} ye^z \\ x^2 + \sin z \\ z^2 + 1 \end{bmatrix}`
- **Risker/anteckningar:** 3D-fält.

#### Uppgift 6 · Övningstenta C – Flervariabelanalys (M0068M) (`AI_C_u6`)
- **Figurer:** –
- **GeoGebra:** **ja** · 3d · vektorfältet `\mathbf{F}(x, y, z) = \begin{bmatrix} e^{x^2} + z \\ 3x + \sin(y^3) \\ 2y + \cos z \end{bmatrix}`; cylindern `x^2 + y^2 = 4`; planet `y + z = 3`; skärningskurvan `\gamma`, moturs sett ovanifrån
- **Risker/anteckningar:** Cylinder och plan obegränsade: kapas. γ som skärning plan–cylinder fungerar (eller parametriseras). e^{x²}: pilarna normeras.

## Osäkra uppgifter att titta på (21 st)

- `M0055M_2024-01-09_u1` (Tenta 9 jan 2024 uppgift 1): Nej eller delvis? Bara punkten P går att rita (princip P2).
- `M0055M_2024-01-09_u2` (Tenta 9 jan 2024 uppgift 2): 3d (f som plan över ellipsen) eller graphing (bara E och punkten)? Gäller alla Lagrange-uppgifter med f(x, y) och en bivillkorskurva (princip P5).
- `M0055M_2024-03-14_u5` (Tenta 14 mars 2024 uppgift 5): Parametern a: skjutreglage eller fast värde (princip P4)?
- `M0055M_2024-08-29_u1` (Tenta 29 aug 2024 uppgift 1): Går den implicita kubiska ytan Y₁ och skärningskurvan C att rita i GeoGebra? Provas i fas 3.
- `M0055M_2024-08-29_u4` (Tenta 29 aug 2024 uppgift 4): Ska integranden f = min{x, y} ritas som yta (den är uppgiftens funktion), eller bara kvadraten (princip P3)?
- `M0055M_2024-10-23_u1` (Tenta 23 okt 2024 uppgift 1): Den implicita ytan med ln: ritas den direkt eller måste den lösas ut för z?
- `M0055M_2025-03-13_u1` (Tenta 13 mars 2025 uppgift 1): Nej eller delvis? Bara punkt och riktningsvektor (princip P2).
- `M0055M_2025-03-13_u4` (Tenta 13 mars 2025 uppgift 4): Området U: olikheten gäller också för alla x < −1; ska GeoGebra begränsas till −1/2 ≤ x ≤ 3 som i figuren?
- `M0055M_2025-03-13_u5` (Tenta 13 mars 2025 uppgift 5): Tvärsnittet D(z): reglage för z, ett fast z, eller bara kroppen U?
- `M0055M_2025-05-28_u5` (Tenta 28 maj 2025 uppgift 5): Ska tältet ritas (härlett ur L(x), som är svaret i (b)) eller bara basytan?
- `M0055M_2025-08-28_u5` (Tenta 28 aug 2025 uppgift 5): Liten nytta (bara en pyramid och en kub): ja eller nej?
- `M0055M_2025-10-21_u1` (Tenta 21 okt 2025 uppgift 1): Nej eller delvis? Bara punkten P (princip P2).
- `M0055M_2026-03-12_u1` (Tenta 12 mars 2026 uppgift 1): Implicit kubisk yta (provas i fas 3); ska planen z = 0 och x = 0 med?
- `M0068M_seminarie_PS1_u4` (Problemseminarium 1 uppgift 4): Implicit fjärdegradsyta: går den att rita läsbart? Provas i fas 3.
- `M0068M_seminarie_PS1_u6` (Problemseminarium 1 uppgift 6): Planet med okänd konstant C: reglage, fast värde, eller bara ytan?
- `M0068M_seminarie_PS3a_u2` (Problemseminarium 3a uppgift 2): Samma fråga som 2025-03-13 u4 (begränsa till −1/2 ≤ x ≤ 3?).
- `M0068M_seminarie_PS4_u1` (Problemseminarium 4 uppgift 1): Fem fält i samma uppgift: alla i en 3D-bild med synligheten avslagen för alla utom ett, eller två bilder (2D/3D)?
- `M0068M_seminarie_PS4_u2` (Problemseminarium 4 uppgift 2): Konstanterna A och B (svaret): reglage, eller ingen knapp alls?
- `M0068M_seminarie_PS5_u1` (Problemseminarium 5 uppgift 1): Rena fältuppgifter (divergens/rotation) utan kurva eller yta: ja eller nej? Gäller PS5 u1–u3 och PS4 u1–u2.
- `AI_A_u5` (Övningstenta A – Flervariabelanalys (M0068M) uppgift 5): Konstanten a (svaret i (a)): reglage, eller bara kurvan?
- `AI_C_u2` (Övningstenta C – Flervariabelanalys (M0068M) uppgift 2): Nej eller delvis? Bara punkten P (princip P2).
