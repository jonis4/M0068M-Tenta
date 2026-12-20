# Examinatorprofil: Thomas Strömberg, M0068M Flervariabelanalys (fas 6)

*Reviderad 2026-11-25 efter fas 7 (blindtest). Nytt: avsnitt 0, samt justeringar i 1, 5 och 7.*

**Underlag:**
- **Huvudunderlag:** de tre M0068M-tentorna från 2026, alltså 18 uppgifter. Uppgifterna är Strömbergs enligt hans eget besked.
- **Kontrast:** 12 M0055M-tentor från 2024–2026 (84 uppgifter av en annan, okänd författare) och 6 problemseminarier med 52 uppgifter (John Fabricius).

Uppgifts-id förkortas: **maj** = `M0068M_2026-05-29`, **aug** = `M0068M_2026-08-27` och **okt** = `M0068M_2026-10-20`.

**Gradering av varje påstående:**
- **[alla]**: gäller alla tre M0068M-tentorna
- **[flera]**: gäller två av tre
- **[en gång]**: gäller en av tre

Tre tentor är ett litet underlag, så även **[alla]** är en tendens och inte en regel (se *Osäkerheter*).

---

## 0. Förutsägelse i korthet (testad i fas 7)

Blindtesten (`blindtest.md`) höll en tenta i taget utanför och förutsade den ur de två andra:

| Utelämnad | Platspoäng | Typtäckning (oavsett plats) |
|---|---|---|
| maj | 3 / 6 | 3 träff + 2 delvis av 6 |
| aug | 1,5 / 6 | 4 träff + 1 delvis av 6 |
| okt | 3,5 / 6 | 5 träff av 6 |

**Slutsats:** vilka uppgiftstyper som kommer går att förutsäga ganska väl, men inte i vilken ordning. En förutsägelse bör därför vara en **mängd uppgiftstyper** med grov ordning, inte en typ per plats.

**Kärna, väntas varje gång** (fanns på alla tre tentorna och träffades i blindtesten):
1. Extremvärden på ett kompakt "halvt" område eller en triangel, med `bivillkor-forenklar-f` (maj u1, aug u2, okt u1)
2. Multipelintegral i polära eller cylindriska koordinater, som "(a) dubbel, (b) trippel med udda term" eller som volym/massa (maj u4, aug u1 och u3, okt u3)
3. Kurvintegral med Greens sats, där fula termer försvinner (maj u5, aug u5, okt u6)
4. Flödesintegral (maj u6, aug u6, okt u4), oftast med Gauss sats och lock/botten (maj, okt), ibland direkt via parametrisering (aug)

**Troliga** (två av tre):
- "(a) Vilken enhetsvektor ger största/minsta riktningsderivata? (b) Bestäm och klassificera samtliga kritiska punkter" (maj u2, okt u2)
- "Är $\mathbf F$ konservativt?", som deluppgift (aug u5a) eller som egen uppgift med potential (okt u5)
- "*Ledning:* Gauss sats kan underlätta beräkningen." ordagrant (maj u6, okt u4)

**Möjliga, den sjätte platsen** (en av tre, eller vanligt hos M0055M): kurva på yta med normal och tangent (maj u3), kedjeregeln med berättelse (aug u4), parametriserad yta som ska kännas igen (aug u6), potential som egen uppgift (okt u5). Varje tenta har haft exakt en sådan "avvikande" uppgift, och den har varje gång missats i blindtestet.

**Inte förekommit, men kan inte uteslutas:** Lagrange, taylorutveckling, sfäriska koordinater, variabelbyte med Jacobian, Stokes sats, gränsvärde och kontinuitet. Varje blindtest missade ett moment som de två andra tentorna saknade, så "aldrig" på tre tentor är svagt belägg.

**Ordning:** differentialkalkyl först (u1–u2), integraler i mitten, vektoranalys sist. Inom vektoranalysblocket har ordningen varierat varje gång (maj Green → Gauss, aug potential/Green → flöde, okt Gauss → potential → Green). Även u1 och u2 kan byta (aug).

**Mallåteranvändning:** okt u1–u3 följde maj- och aug-mallarna nästan exakt. Strömberg bygger vidare på sina närmast föregående tentor, så de senaste tentornas mallar väger tyngst.

---

## 1. Tentastruktur

- **6 uppgifter à 5 p, totalt 30 p.** **[alla]** (maj, aug, okt; försättsbladen till aug och okt). Betygsgränser 14/20/25. Skrivtid 5 h. Inga hjälpmedel utom penna, sudd och rithjälpmedel. **[flera]** (försättsblad aug och okt; maj saknar försättsblad.)
- **Deluppgifter** med delpoäng i formen "(2p)", "(3p)" och "(1p)", högerställda. Ungefär hälften av uppgifterna har (a)/(b) eller (a)/(b)/(c). **[alla]** (maj u2–u4, aug u3–u6, okt u2, u3, u5).
- **Ordningen** går från differentialkalkyl till multipelintegraler och sist vektoranalys. **[alla]**
  - **Uppg. 1–2:** extremvärden på ett kompakt område och/eller riktningsderivata och kritiska punkter. Undantag: aug u1, som är en volymuppgift.
  - **Mitten (uppg. 3–4):** multipelintegraler, ibland en kurva eller yta (maj u3) eller kedjeregeln (aug u4).
  - **De två eller tre sista:** kurvintegral/Green och flöde/Gauss **[alla]**. Ordningen mellan dem varierar: maj u5 Green, u6 Gauss; aug u5 kurvintegral, u6 flöde; okt u4 Gauss, u5 kurvintegral, u6 Green.
- **Lagrange, taylorutveckling, sfäriska koordinater, variabelbyte med Jacobian och Stokes sats har inte förekommit.** **[alla]** (`frekvens.md`). Gränsvärde och kontinuitet (kursplanmoment 2) förekommer inte heller. *Efter fas 7:* detta är en iakttagelse, inte en regel. Blindtesten visade att moment som saknades på två tentor ändå kom på den tredje (avsnitt 0).
- *Efter fas 7:* ordningen ovan är grov. I blindtesten kostade fel ordning mer poäng än fel uppgiftstyp.

## 2. Per uppgiftsplats

### Uppg. 1–2: extremvärden på kompakt område **[alla]**

- **Förekomst:** maj u1, aug u2, okt u1.
- **Formuleringsmall [alla]:** "Bestäm det största och det minsta värde som funktionen $f(x,y) = \ldots$ antar på området $K: \ldots$"
- **Område:**
  - en halv ellips- eller cirkelskiva (maj $x^2 + 4y^2 \le 4$, $x \ge 0$; aug $x^2 + y^2 \le 9$, $y \le 0$) **[flera]**
  - eller en triangel med ett hörn i origo (okt $0 \le y \le x \le 2$) **[en gång]**
- **Konstruktion:**
  - `bivillkor-forenklar-f` **[alla]**: $f$ innehåller randens uttryck ($2(x^2 + 4y^2) - x$; $(x^2 + y^2)^2$), så $f$ blir linjär eller enkel på den krökta randen.
  - Den inre kritiska punkten har heltals- eller bråkkoordinater ($(1/4, 0)$, $(0, -2)$, $(\sqrt2, 1)$).
  - Extremvärdena är heltal eller enkla bråk: $8$ och $-1/8$; $81$ och $-48$; $4$ och $0$.
- **Officiell metod [flera]** (maj och aug, handskrivna):
  1. inre kritiska punkter
  2. singulära punkter ("saknas")
  3. randgenomsökning, del för del ($\gamma_1$, $\gamma_2$)
  4. tabell över intressanta punkter
  5. svar

### Uppg. 2: riktningsderivata + klassificering av kritiska punkter **[flera]**

- **Förekomst:** maj u2, okt u2. Mallen är (a) 2 p och (b) 3 p.
- **(a):** "Vilken enhetsvektor $\mathbf u$ ger det *minsta*/största värdet hos riktningsderivatan $D_{\mathbf u}f(a, b)$? Ange också detta minsta/största värde." Gradienten är pythagoreisk: $(3, 4)$ ger $5$, och $e(3, 1)$ ger $e\sqrt{10}$ (`pythagoreisk-gradient`).
- **(b):** "Bestäm och klassificera samtliga kritiska punkter till $f$." Det finns två kritiska punkter: en extrempunkt och en sadelpunkt **[flera]**.
  - Systemet reduceras till en enkel relation: $y = -2x$ (maj) eller $y = x$ genom symmetri (okt).
  - Funktionstyper: ett polynom med en kubisk term (maj), och $(4 - x^2 - y^2)e^{x+y}$ (okt).
- **Officiell metod:** kvadratkomplettering av $Q(h, k)$ i maj, egenvärden eller exempelvärden i okt. Olika lösningsförfattare (se `forfattare.md`).
- **Variant [en gång]:** aug u4 har riktningsderivata i en berättelse ("Teknologen Kleopatra") kombinerad med kedjeregeln i polära koordinater. Punkten är pythagoreisk: $(4, 3)$ ger $r = 5$.

### Uppg. 3 (ibland 1 eller 4): multipelintegraler **[alla]**

- **Dubbel- och trippelintegral som (a) och (b) [flera]** (aug u3, okt u3):
  - (a) är en dubbelintegral mellan kurvor ($xy = 4$, eller $y = 2x$ och $y = x^2$).
  - (b) är $\iiint_D (cz + \text{udda term})\,dV$ över ett rotationssymmetriskt område (kon $2\sqrt{x^2 + y^2} \le z \le 4$, eller paraboloid $x^2 + y^2 \le z \le 1$). Den udda termen ($z^2\sin(2xy)$, $\sin(xy^2)$) **ska försvinna av symmetri** (`udda-term-symmetri`).
- **Volym och massa [flera]** (maj u4 kalott, aug u1 volym mellan två paraboloider):
  - `pythagoreisk-radie`: $13 - 4 = 9$, och $16 = 4 \cdot 2^2$.
  - Integranden $\int (4 - r^2)\,r\,dr$ eller liknande **[flera]**.
  - Densiteten $z\sqrt{x^2 + y^2}$ ger ett polynom (maj u4b).
- **Koordinater:** polära och cylindriska **[alla]**. Aldrig sfäriska.
- **Kurva på yta [en gång]** (maj u3): visa att $\gamma \subset Y$ med `trig-ettan`, och normal-, tangent- och kryssproduktvektorer. Uppgiften innehåller `fel-parametervarde-falla`: $t = \pm 1$, men bara $t = -1$ ger rätt punkt.

### De två eller tre sista: vektoranalys **[alla]**

- **Kurvintegral och Green [alla]** (maj u5, aug u5, okt u5 och u6):
  - Fält där "fula" termer försvinner i $Q_x - P_y$ (`green-dodar-fula-termer`): $\cos y$ i $Q$ och $x^3\cos x$ i $P$ **[flera]**.
  - Mallen "(a) Är $\mathbf F$ konservativt? (b) Beräkna …" **[flera]** (aug u5, okt u5). Ett fält är "nästan" konservativt, och/eller det finns ett konservativt fält med en trigonometrisk potential ($y^2 + \sin(xz)$).
  - Öppen kurva som sluts (`sluta-kurvan-green`) **[en gång]** (aug u5).
  - En optimeringsvariant av Green **[en gång]** (okt u6): integralen maximeras när området är exakt där $4 - x^2 - y^2 > 0$.
  - Områden: cirkelsektor (maj), halvcirkel (aug) och cirkel med radie 2 (okt). Polära koordinater **[alla]**.
- **Flöde och Gauss [alla]** (maj u6, aug u6, okt u4):
  - Gauss med lock eller botten (`sluta-ytan-gauss`) **[flera]**, för kon (maj) och halvsfär (okt). Formuleringen "*Ledning:* Gauss sats kan underlätta beräkningen." är **ordagrann [flera]**.
  - Divergensen förenklas: `div-dodar-fula-komponenter` i maj ($e^{y+z}$, $4e^{xz}$). I okt tar konstanterna ut varandra till $2z$.
  - Fältet har en konstant term i $F_3$ ($z^2 + 2$, $z + 1$), så locket ger ett enkelt bidrag **[flera]**.
  - Parametriserad yta [en gång] (aug u6, helikoid): (a) identifiera ytan ("Är $Y$ en halvsfär, en cirkulär cylinder, en rotationsparaboloid eller någon annan sorts yta? Förklara, motivera och rita en bild"), (b) $\hat N\,dS$, (c) flöde.
  - Orientering: "(så att normalvektorns tredje komponent är positiv)" **[flera]** (aug u6, okt u4), "orienterad med utåtriktad normal" [en gång] (maj u6), "snett uppåtpekande normal" [flera].

## 3. Notation och språk

- Kolumnvektorer i **hakparenteser** $\begin{bmatrix}\cdot\end{bmatrix}$ i uppgiftstexterna **[alla]**. M0055M använder $\mathbf i$, $\mathbf j$, $\mathbf k$.
- "*Ledning:*" **[flera]**. M0055M och Fabricius skriver "*Tips:*".
- "Ingen av vektorerna … får vara nollvektorn" [en gång] (maj u3).
- Berättelser förekommer sällan: [en gång] (aug u4, Kleopatra). Hos M0055M är de vanligare (Pimpinella, Pollux, Sakkara, tältduk).
- Enheterna "v.e." och "m.e." i lösningarna **[flera]** (maj, aug).

## 4. Svarsform

- **π-multiplar** (heltal eller bråk gånger π) i alla integraluppgifter **[alla]**: $32\pi$, $96\pi$, $-5\pi/2$, $4\pi/3$, $12\pi$, $8\pi$, $\pi$, $162\pi/5$.
- **Heltal eller enkla bråk** för extremvärden **[alla]**.
- Ibland ett avsiktligt "fult" svar **[flera]**: $2\pi(13\sqrt{13} - 35)/3$ (maj u4a), $-6\cos 8 + \sin 8 - \sin 2$ (aug u3a), $3 - \sin 3$ (okt u5c), $(17\pi + 6)/32$ (maj u5).
- Uttryck med $e$ förekommer [en gång] (okt u2: $e\sqrt{10}$, $2e^2$).
- Inga svar med $\ln$ eller $\arctan$ **[alla]**. Hos M0055M är de vanliga.

## 5. Typiska tal och geometrier

- **Radier:** $2$ (aug u1, aug u5, okt u4, okt u6) och $3$ (maj u4, aug u2). Strömberg använder dem **[alla]**.
- **Pythagoreiska tal:** $(3, 4) \to 5$ (maj u2), $(4, 3) \to 5$ (aug u4), $13 - 2^2 = 3^2$ (maj u4) **[flera]**. *Efter fas 7:* okt har inga pythagoreiska tal ($e\sqrt{10}$ i u2), så de är ett möjligt men inte säkert kännetecken.
- **Integralen** $\int_0^2 (4 - r^2)\,r\,dr = 4$ **[flera]** (aug u1, okt u6). Med $2z$: $\int_0^2 (4r - r^3)\,dr$ (okt u4).
- **Halva områden** ($x \ge 0$, $y \le 0$, $z \ge 0$) **[alla]**.

## 6. Koppling till Adams och andra källor

- Strömberg modifierar Adams exempel i undantagsfall [en gång] (maj u5 ↔ 17.3 Ex. 3: sektorvinkeln ändrad och koefficienterna gjorda olika). Övriga uppgifter har bara gemensam idé med boken, eller ingen hittad koppling (`bokkopplingar.md`).
- Inga av hans uppgifter är kopior av M0055M-tentor eller av seminarierna, och tvärtom (`inbordes-likheter.md`).
- Problemseminarierna (V26) består till stor del av M0055M-tentauppgifter. De visar **kursens** prioriteringar men inte Strömbergs stil. Seminarierna innehåller ämnen som Strömberg inte har tentat: Lagrange (PS2 u10–u12), taylorutveckling (PS2 u1–u2), Stokes (PS5 u8) och vektorpotential (PS5 u3).

## 7. Osäkerheter och luckor

1. **Litet underlag:** tre tentor. En typ som saknas, till exempel Lagrange, kan ha uteblivit av slump. Lagrange finns i kursplanen (moment 5) och i seminarierna. Fas 7 (blindtest) gav platspoäng 3 / 1,5 / 3,5 av 6 och typtäckning 4 / 4,5 / 5 av 6 (delvis räknat som ½). Varje test missade minst ett moment som profilen hade räknat bort.
6. **Blindtest 1 var delvis läckt** (maj-detaljer i PROGRESS.md). Blindtest 2 och 3 var i stort sett helt blinda. Se `blindtest.md`.
2. **Lösningsförfattare:**
   - Lösningarna till maj och aug är troligen Strömbergs, med medelsäkerhet.
   - Lösningsförslaget till okt är troligen Fabricius. Metodvalen i okt-lösningen (egenvärden, notation) visar därför inte nödvändigtvis Strömbergs egen metod.
3. **Vägning:** profilen bygger nästan helt på de 18 M0068M-uppgifterna. M0055M och seminarierna används bara som kontrast.
4. **Kända fel i officiella lösningar:** AV-1 (maj u4b, $262\pi/5$, rätt är $162\pi/5$). Det påverkar inte profilen men visar att även examinatorns lösningar kan ha räknefel.
5. **Inget kompendium:** kursens kompendium (*M0068M Multivariable Calculus – compiled by LTU*) saknas i underlaget. Kopplingar till det har inte kunnat kontrolleras.
