# Blindtest (fas 7)

Varje blindtest håller en M0068M-tenta utanför, bygger en profil på resten, förutsäger tentan plats för plats och jämför sedan med den riktiga tentan.

**Gradering per plats:**

- **träff**: rätt uppgiftstyp, och minst ett av knepen eller områdestypen stämmer
- **delvis**: rätt huvudområde (t.ex. kurvintegral, flöde) men fel deltyp, metod eller uppläggning, eller rätt typ men på en annan plats
- **miss**: fel uppgiftstyp

Poäng: träff = 1, delvis = ½, miss = 0. Bara **huvudförutsägelsen** graderas. Alternativen redovisas men räknas inte.

| Blindtest | Utelämnad tenta | Profil | Poäng per plats | Övergripande |
|---|---|---|---|---|
| 1 | M0068M 2026-05-29 | `analys/profil_utan_M0068M_2026-05-29.md` | **3 / 6** (2 träff, 2 delvis, 2 miss) | 5 träff, 1 delvis, 1 miss av 7 |
| 2 | M0068M 2026-08-27 | `analys/profil_utan_M0068M_2026-08-27.md` | **1,5 / 6** (1 träff, 1 delvis, 4 miss; 3/6 om fel plats räknas som delvis). Detaljer i `analys/blindtest_2.md` | 4 träff, 0 delvis, 4 miss av 8 |
| 3 | M0068M 2026-10-20 | `analys/profil_utan_M0068M_2026-10-20.md` | **3,5 / 6** (3 träff, 1 delvis, 2 miss). Typtäckning 5 träff, 0 delvis av 6. Detaljer i `analys/blindtest_3.md` | 6 träff, 0 delvis, 2 miss av 8 |

---

## Blindtest 1: M0068M 2026-05-29 utelämnad (2026-11-25)

### Underlag

- Lästa i sin helhet: `uppgifter/M0068M_2026-08-27_u1–u6.md` och `uppgifter/M0068M_2026-10-20_u1–u6.md`.
- Lästa till metadata och uppgiftstext (inte lösningar): alla 84 `uppgifter/M0055M_*.md` och alla 52 `uppgifter/M0068M_seminarie_*.md`.
- Inte lästa före jämförelsen: `uppgifter/M0068M_2026-05-29_*`, `analys/profil.md`, `analys/frekvens.md`, `analys/inbordes-likheter.md`, `analys/knepkatalog.md`, `analys/bokkopplingar.md`, `analys/forfattare.md`.
- Rader i de lästa filerna som nämnde "2026-05-29" eller "maj" filtrerades bort med `grep -v`. Det berörde 6 filer: aug u2, okt u2, okt u4, M0055M 2026-01-13 u7, PS1 u1 och PS3b u4.
- Profilen och förutsägelsen sparades i `analys/profil_utan_M0068M_2026-05-29.md` **innan** maj-filerna öppnades.

### Hur blint var testet?

**Inte helt.** Planen kräver att sessionen startar med att läsa `PLAN.md` och `PROGRESS.md`, och båda innehåller uppgifter om maj-tentan:

- `PROGRESS.md`, fasrapporten för fas 2-piloten, anger maj-tentans ordning: "extremvärden på kompakt område, riktningsderivata och kritiska punkter, kurva och yta, trippelintegral, Green och Gauss". Rapporten nämner också "Ingen av vektorerna … får vara nollvektorn".
- `PROGRESS.md`, fas 3 och 5: att u4 löses med skivning i $z$-led, att u5 löses med Green och liknar Adams 17.3 Ex. 3, att u6 löses med Gauss på en kon med utåtriktad normal, och att "*Ledning:* Gauss sats kan underlätta beräkningen." finns i maj u6.
- `PLAN.md`, pilotkörningen: "ett känt fel i uppg. 4b".

Med den informationen hade alla sex platser kunnat "förutsägas" rätt. Förutsägelsen följde ändå aug/okt-underlaget och inte läckan. Det syns på att den **gick emot** läckan på plats 3, 4 och 6: den förutsade integraler på plats 3, Gauss på plats 4 och parametriserad yta på plats 6. Träffarna på plats 1 och 2 stämmer däremot också med läckan, så de kan inte räknas som rent blinda. De stöds dock lika starkt av okt u1 och okt u2, som har samma mall.

**Bedömning:** resultatet 3/6 är troligen inte uppblåst av läckan (säkerhet medel). Men testet uppfyller inte planens krav på blindhet fullt ut.

### Jämförelse plats för plats

| Plats | Förutsägelse (huvud) | Verklig uppgift | Gradering |
|---|---|---|---|
| u1 | Max/min av polynom på kompakt område (halvskiva eller triangel), `bivillkor-forenklar-f`, en inre kritisk punkt | Max/min av $2x^2 - x + 8y^2$ på halv ellipsskiva $x^2 + 4y^2 \le 4$, $x \ge 0$. På bågen blir $f = 8 - x$. En inre kritisk punkt $(1/4, 0)$ | **träff** |
| u2 | (a) riktningsderivata/gradient, (b) bestäm och klassificera kritiska punkter. Knep `symmetri-ger-y-lika-x` | (a) "Vilken enhetsvektor $\mathbf u$ ger det *minsta* värdet hos riktningsderivatan $D_{\mathbf u} f(1,-1)$?" (b) kritiska punkter. Knep `pythagoreisk-gradient` och `kvadratkomplettering-Q` | **träff** (typ och formuleringsmall rätt, knepet fel) |
| u3 | (a) dubbelintegral, (b) trippelintegral av "$cz$ + udda term" över rotationskropp | Kurva på yta: visa att $\gamma$ ligger på $z = x^2 + 4y^2$, normalvektor, tangentvektor, $\mathbf w = \mathbf n \times \mathbf v$. Moment 1 och 4 | **miss** |
| u4 | Flöde genom halvsfär/kon med "*Ledning:* Gauss sats", sluten med bottenskiva | Volym och massa av sfärisk kalott $x^2 + y^2 + z^2 \le 13$, $z \ge 2$, med densitet $z\sqrt{x^2 + y^2}$. Cylindriska koordinater, pythagoreisk radie $3$ | **miss** (men se "förskjutna träffar") |
| u5 | (a) Är $\mathbf F$ konservativt? (b) kurvintegral via Green (sluta kurvan) eller potential | Kurvintegral längs randen till cirkelsektor $0 \le y \le x$, $x^2 + y^2 \le 1$, med Green. Fältet i hakparenteser. Termen $\cos y$ försvinner. Ingen fråga om konservativt fält | **delvis** (Green-kurvintegral rätt, men ingen konservativ-del och sluten kurva från början) |
| u6 | Parametriserad yta: känn igen ytan, $\hat{\mathbf N}\,dS$, flöde | Flöde genom konen $z = \sqrt{x^2 + y^2}$, $z \le 1$, utåtriktad normal. "*Ledning:* Gauss sats kan underlätta beräkningen." Lock $z = 1$, `div-dodar-fula-komponenter` | **delvis** (flöde rätt, men Gauss och inte parametrisering) |

**Summa:** 2 träff + 2 delvis + 2 miss = **3 / 6**.

**Alternativen** (räknas inte): alternativet för u5 ("ren Green över sluten kurva") och alternativet för u6 ("Green") hade gett träff respektive miss.

### Förskjutna träffar

Om ordningen bortses från, och förutsägelserna paras ihop med den uppgift som passar bäst:

| Förutsagd typ (plats) | Verklig plats | Kommentar |
|---|---|---|
| Extremvärden (u1) | u1 | träff |
| Riktningsderivata + kritiska punkter (u2) | u2 | träff |
| Gauss-flöde med ledning, halvsfär eller kon (u4) | **u6** | träff på typ, knep (`sluta-ytan-gauss`), yta (kon) och ordagrann ledning |
| Trippelintegral över rotationskropp, cylindriska koordinater (u3b) | **u4** | delvis: kalott i stället för kon/paraboloid, och ingen udda term. Men "$z$-faktor i integranden som förenklar" stämmer (`densitet-forenklar-integrand`) |
| Kurvintegral (u5) | u5 | delvis, se ovan |
| Parametriserad yta (u6) | — | ingen motsvarighet |
| — | u3 | kurva och yta förutsades inte alls |

Utan hänsyn till ordningen stämmer alltså 5 av 6 uppgiftstyper (3 helt, 2 delvis). Det som saknas är uppgiften om kurva, yta, normal och tangent.

### Övergripande förutsägelser

| Nr | Förutsägelse | Utfall | Gradering |
|---|---|---|---|
| Ö1 | 6 uppgifter à 5 p | 6 × 5 p | träff |
| Ö2 | Minst en "*Ledning:*" | u6: "*Ledning:* Gauss sats kan underlätta beräkningen." (ordagrant som okt u4) | träff |
| Ö3 | π-multipel med radie 2 någonstans | π-multiplar finns (u4b, u5, u6), men radierna är $\sqrt{13}$ och $3$ (u4), $1$ (u5, u6). Halvaxel 2 i u1 | delvis |
| Ö4 | Inget om tangentplan, taylor, Lagrange eller Stokes | u3 frågar efter normalvektor och tangentvektor till en yta (moment 4) | miss |
| Ö5 | Kolumnvektorer i hakparenteser | u5 och u6 | träff |
| Ö6 | Minst en "ful" term som försvinner | u5 ($\cos y$), u6 ($e^{y+z}$, $4e^{xz}$) | träff |
| Ö7 | Högst en berättelseuppgift | ingen berättelse | träff |

### Lärdomar för profilen

1. **Plats 1 och 2 är stabila.** Extremvärden på kompakt område med "halvt" område (halvskiva, triangel, halvellips) och en enda inre kritisk punkt finns på alla tre tentorna. Mallen "Vilken enhetsvektor $\mathbf u$ ger det största/*minsta* värdet hos riktningsderivatan …? (2 p) / Bestäm och klassificera samtliga kritiska punkter (3 p)" är identisk i maj u2 och okt u2.
2. **Plats 3–6 är inte fasta.** Mallen "(a) dubbel, (b) trippel" på plats 3 fanns bara i aug och okt. Profilen överskattade hur fast ordningen är när den byggde på två tentor.
3. **Gauss med samma ledning** (maj u6, okt u4) och **Green** (aug u5b, okt u6, maj u5) verkar komma varje gång, men på olika platser.
4. **Moment 1 och 4 (kurva och yta, normal, tangent) kan komma**, trots att de saknades i aug och okt. Slutsatsen "aldrig tangentplan" byggde på för lite underlag.
5. **Pythagoreiska tal är ett säkrare kännetecken än radie 2.** $\nabla f = (3, 4)$ och $13 - 2^2 = 3^2$ i maj, $(4, 3)$ i aug.
6. **"$z$-faktor förenklar trippelintegralen"** återkommer (aug u3b, okt u3b, maj u4b), oavsett om den kombineras med en udda term eller med en densitet.

### Rekommendation inför blindtest 2 och 3

`PROGRESS.md` och `PLAN.md` läcker fortfarande uppgifter om de tentor som ska hållas utanför. Före blindtest 2 (aug) och 3 (okt) bör Jonatan avgöra om:

- fasrapporterna med uppgiftsdetaljer flyttas till en egen fil som den nya sessionen inte läser, eller
- sessionsinstruktionen uttryckligen säger att bara rubrikerna "Aktuell fas", "Nästa enhet" och checklistan för fas 7 i `PROGRESS.md` får läsas.

Okt-detaljer i `PROGRESS.md`: "*Ledning:* Gauss sats …" (okt u4) och lösningsmallen "Sammanfattning av problem N". Aug-detaljer: få. Det är också värt att notera att `profil_utan_M0068M_2026-05-29.md` själv innehåller detaljer om aug och okt, och därför inte heller får läsas i blindtest 2 och 3. Detsamma gäller den här filen (`blindtest.md`), som citerar okt u2 och okt u4. Blindtest 2 och 3 bör därför skriva sina resultat i en egen fil först (t.ex. `analys/blindtest_2.md`) och föra in dem här först efter jämförelsen.
