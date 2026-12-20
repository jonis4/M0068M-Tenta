# Examinatorprofil utan M0068M 2026-05-29 (blindtest 1)

Skapad 2026-11-25 i fas 7, blindtest 1. Profilen bygger **bara** på:

- M0068M-tentorna 2026-08-27 (`aug`) och 2026-10-20 (`okt`), alltså 12 uppgiftsfiler, lästa i sin helhet
- de 84 M0055M-uppgiftsfilerna och de 52 seminarieuppgifterna, där metadata (`uppgiftstyp`, `knep`, `poang`, `svarsform`) och uppgiftstext lästes, men inte lösningarna

Följande lästes **inte**: `uppgifter/M0068M_2026-05-29_*`, `analys/profil.md`, `analys/frekvens.md`, `analys/inbordes-likheter.md`. Rader i övriga filer som nämner 2026-05-29 eller "maj" filtrerades bort vid läsningen. Om läckage från `PROGRESS.md` och `PLAN.md`: se `analys/blindtest.md`, avsnittet "Hur blint var testet?".

Graderingen är "båda" (båda M0068M-tentorna i underlaget) eller "en gång". Med bara två tentor är "båda" ett svagt belägg.

---

## 1. Tentastruktur

| Påstående | Belägg | Gradering |
|---|---|---|
| 6 uppgifter à 5 p, max 30 p | aug u1–u6, okt u1–u6 | båda |
| Hälften av uppgifterna har deluppgifter med poäng i parentes, (2, 3), (3, 2), (1, 4), (1, 2, 2), (2, 2, 1) | aug u3–u6, okt u2 (okt u3 och u5 har deluppgifter utan poäng) | båda |
| Extremvärden på kompakt område ligger tidigt (u1 eller u2) | aug u2, okt u1 | båda |
| Uppg. 3 är "(a) dubbelintegral, (b) trippelintegral" med rubriken "Beräkna följande integraler:" | aug u3, okt u3 | båda |
| Uppg. 5 handlar om vektorfält i planet/rummet: "Är $\mathbf F$ ett konservativt vektorfält? Ange i så fall en potential." plus en kurvintegral | aug u5, okt u5 | båda |
| Sista uppgiften (u6) är vektoranalys: flöde genom parametriserad yta (aug) eller Green (okt) | aug u6, okt u6 | båda (men olika typ) |
| Uppg. 4 varierar: kedjeregel och riktningsderivata med berättelse (aug) eller flöde med Gauss (okt) | aug u4, okt u4 | en gång var |
| Kurvintegraler och flödesintegraler (moment 7–8) upptar 2–3 av 6 platser | aug u5, u6; okt u4, u5, u6 | båda |

**Kursplanmoment på tentorna:** 5 (båda), 6 (båda), 7 (båda), 8 (båda), 3 (aug u4, okt u2 indirekt), 9 (aug u1), 1 (aug u6a).
**Aldrig i underlaget:** moment 2 (gränsvärde, kontinuitet), moment 4 (tangentplan, linjär approximation), taylorpolynom, Lagrange, Stokes sats, variabelbyte med Jacobian, sfäriska koordinater. Alla dessa förekommer däremot på M0055M-tentorna och i seminarierna (t.ex. M0055M_2024-01-09_u2 tangentlinje och Lagrange, PS5_u8 Stokes, PS3a_u8 Jacobian).

## 2. Per uppgiftsplats

### Plats 1–2: extremvärden på kompakt område

- **Typ:** "Bestäm det största och det minsta värde som funktionen $f(x,y) = \dots$ antar på området $K: \dots$" (aug u2, okt u1, nästan ordagrant samma mening; båda).
- **Område:** halv cirkelskiva $x^2 + y^2 \le 9$, $y \le 0$ (aug u2) eller triangel $0 \le y \le x \le 2$ (okt u1). Området anges med olikheter och betecknas $K$ (båda).
- **Funktion:** polynom (båda). Konstruerat så att $f$ förenklas på randen: $f = 81 + 32y$ på cirkelbågen, $x^4$ på diametern (aug u2); $x^2$, $(y-2)^2$ och $2x^2 - x^3$ (okt u1). Knep `bivillkor-forenklar-f` (båda).
- **Inre kritisk punkt:** en enda i det inre, med heltal eller $\sqrt2$ (aug $(0,-2)$, okt $(\sqrt2, 1)$).
- **Svar:** heltal, med punkter (båda). Lösningen ställer upp en tabell eller lista över kandidater.
- **Lösningsmetod:** (i) inre kritiska punkter, (ii) singulära punkter saknas, (iii) randen uppdelad i delkurvor (båda).

### Plats 2 (alternativ) eller 4: differentialkalkyl

- **okt u2:** (a) "Vilken enhetsvektor $\mathbf u$ ger det största värdet hos riktningsderivatan $D_{\mathbf u} f(0,1)$? Ange också detta största värde." (b) "Bestäm och klassificera samtliga kritiska punkter till $f$." $f = (4 - x^2 - y^2)e^{x+y}$, symmetrisk, så $y = x$ (knep `symmetri-ger-y-lika-x`). Klassificering med Hessian och kvadratisk form (en gång).
- **aug u4:** kedjeregel i polära koordinater, derivator ur givna mätvärden, enheter, riktningsderivata i riktning $\overrightarrow{PQ}$ som inte är enhetsvektor. Berättelse ("Teknologen Kleopatra"), pythagoreisk punkt $(4,3)$ (en gång).
- **Gemensamt:** riktningsderivata förekommer på båda tentorna (aug u4c, okt u2a). Gradienten skrivs som kolumnvektor i hakparenteser.

### Plats 3: dubbel- och trippelintegral

- **(a) dubbelintegral** över ett område mellan två kurvor: hyperbeln $xy = 4$ och linjerna $x = 1$, $y = 1$ (aug), eller $y = 2x$ och $y = x^2$ (okt). Integrationsordningen spelar roll i aug (`valj-integrationsordning`). Svar: uttryck med $\sin$/$\cos$ (aug) eller rationellt tal $52/5$ (okt).
- **(b) trippelintegral** över en rotationssymmetrisk kropp under planet $z = c$: kon $2\sqrt{x^2+y^2} \le z \le 4$ (aug) eller paraboloid $x^2 + y^2 \le z \le 1$ (okt). Integranden är "$cz$ + ful udda term", till exempel $6z + z^2\sin(2xy)$ eller $4z + \sin(xy^2)$. Den udda termen försvinner av symmetri (`udda-term-symmetri`, båda). Resten räknas i cylindriska koordinater. Svar: π-multipel ($96\pi$, $4\pi/3$).
- **Gradering:** mallen "(b) $cz$ + udda term över rotationskropp" finns på båda tentorna.

### Plats 4 eller 6: flöde genom yta

- **okt u4:** halvsfär $x^2 + y^2 + z^2 = 4$, $z \ge 0$, "orienterad med snett uppåtpekande normal (så att normalvektorns tredje komponent är positiv)". "*Ledning:* Gauss sats kan underlätta beräkningen." Sluts med bottenskiva, divergensen blir enkel ($2z$). Svar $12\pi$.
- **aug u6:** parametriserad yta (helikoid) i cylindriska parametrar. (a) "Är $Y$ en halvsfär, en cirkulär cylinder, en rotationsparaboloid eller någon annan sorts yta? Förklara, motivera och rita en bild." (b) orienterat ytelement $\hat{\mathbf N}\,dS$. (c) flöde. Samma orienteringsfras ("så att normalvektorns tredje komponent är positiv").
- **Gemensamt:** orienteringen anges via normalens tredje komponent (båda). Radie 2 (båda). Svar π-multipel (båda).

### Plats 5: konservativt fält och kurvintegral

- **(a)** "Är $\mathbf F$ ett konservativt vektorfält? Ange i så fall en potential." (båda; okt frågar om två fält, ett 2D och ett 3D).
- **Konstruktion:** ett fält som är "nästan konservativt" (aug: $Q_x - P_y = -2y$; okt: $x\sin y + y$ mot $x^2 + \cos(y^3)$). Svaret på (a) är "nej" för det plana fältet på båda tentorna.
- **(b)** kurvintegral: längs halvcirkel, sluten med en sträcka och Green (aug, `sluta-kurvan-green`), eller längs rät linje via potential (okt, `potential-ger-slutpunkt-minus-startpunkt`).
- **Fält med trigonometriska termer** som tar ut varandra ($\sin y$, $x\cos y$; $\sin(xz)$).

### Plats 6: Green eller flöde

- **okt u6:** Green används för att välja den slutna kurva som maximerar en kurvintegral. Integranden blir $4 - x^2 - y^2$, så svaret är cirkeln med radie 2 och $8\pi$. "*Ledning:* Greens sats." Ful term $x^3\cos x$ som försvinner.
- **aug u6:** se flöde ovan.

## 3. Siffror, geometri och konstruktion

- **Radie 2 och integralen $\int_0^2 (4 - r^2)\,r\,dr = 4$** återkommer: aug u1 (volym $32\pi$), aug u3b ($16 - 4r^2$), okt u4 ($4r - r^3$), okt u6 ($8\pi$). Båda tentorna, flera gånger.
- **Pythagoreiska tal:** $P = (4, 3)$, $r = 5$ (aug u4); $\|(3,1)\| = \sqrt{10}$ är inte pythagoreiskt (okt u2).
- **Udda termer som försvinner** (aug u3b, okt u3b) och **termer som tar ut varandra** (aug u5, okt u4: $z + (z - 1) + 1 = 2z$). Båda.
- **Halvcirkel/halvsfär/halvskiva:** aug u2 ($y \le 0$), aug u5 ($y \le 0$), okt u4 ($z \ge 0$). Båda.
- **Svarsformer:** π-multipel (8 av 12 deluppgiftssvar), heltal med punkter (extremvärden), rationellt tal, uttryck med $\sin$/$\cos$/$e$.

## 4. Formuleringar och notation

- Vektorer som kolumnvektorer i hakparenteser $\begin{bmatrix} \cdot \\ \cdot \end{bmatrix}$ (båda).
- "*Ledning:*" i kursiv (okt u4, okt u6), aldrig "Tips:" (som M0055M och seminarierna använder).
- "Betrakta det plana vektorfältet" / "Betrakta vektorfälten" / "Betrakta kurvintegralen" (aug u5, okt u5, okt u6).
- "Denna yta är orienterad med snett uppåtriktad/uppåtpekande normal (så att normalvektorns tredje komponent är positiv)" (aug u6, okt u4).
- Berättelse förekommer en gång (aug u4, Kleopatra), med enheter i svaret.
- Uppgiftstexten pekar ut fallgropar: "Lägg märke till att riktningsvektorn $\overrightarrow{PQ}$ inte är en enhetsvektor." (aug u4).

## 5. Vad M0055M och seminarierna tillför (vägs lägre)

- M0055M har 7 uppgifter à 3–6 p och en fast ordning: tangentplan/gradient, kedjeregel/kritiska punkter, extremvärden/Lagrange, dubbelintegral, trippelintegral, kurvintegral, flöde. Strömberg har behållit ungefär samma innehåll men slagit ihop dubbel- och trippelintegral till en uppgift och strukit tangentplan, taylor och Lagrange.
- Knep som finns i M0055M men inte (ännu) hos Strömberg: `skivning-tvarsnitt` (M0055M_2025-03-13_u5, 2025-05-28_u5), `ellipsbyte-jacobian`, `byt-integrationsordning`, `kvadratkomplettering-Q`, flöde genom kon med normal med negativ $z$-komponent (M0055M_2026-01-13_u7), `div-dodar-fula-komponenter`.
- Seminarierna betonar kedjeregel (PS1 u10–u12, där u10 är exakt polära koordinater som i aug u4), riktningsderivata, Lagrange (PS2 u10–u12), symmetri i integraler (PS3a u7, PS3b u2–u3), konservativa fält (PS4) och Gauss/Stokes (PS5).

## 6. Osäkerheter och luckor

- **Två tentor** är ett mycket tunt underlag. "Båda" betyder bara två av två.
- Platserna 4 och 6 skiljer sig mellan aug och okt, så profilen kan inte avgöra ordningen där.
- Moment som saknas i underlaget (tangentplan, taylor, Lagrange, Stokes, Jacobian, sfäriska koordinater) kan ändå komma. Att de saknas på två tentor säger lite.
- Okt-lösningen är troligen skriven av Fabricius (enligt `PROGRESS.md`, fas 4). Lösningsmetoden i okt behöver alltså inte vara Strömbergs.

---

## 7. Förutsägelse för den utelämnade tentan (M0068M 2026-05-29)

Skriven innan någon fil om 2026-05-29 öppnades. Varje plats har en **huvudförutsägelse**, som är den som graderas, och ett alternativ.

| Plats | Huvudförutsägelse: uppgiftstyp | Troliga knep | Typ av område/fält | Alternativ |
|---|---|---|---|---|
| **u1** | Största och minsta värde av ett polynom på ett kompakt område $K$ | `bivillkor-forenklar-f`; en inre kritisk punkt | Halvskiva eller triangel, radie/sida 2–3 | Volym mellan två ytor i polära koordinater (som aug u1) |
| **u2** | (a) riktningsderivata/gradient i en punkt, (b) bestäm och klassificera kritiska punkter | `symmetri-ger-y-lika-x` eller liknande "snygg" faktorisering; Hessian/kvadratisk form | Funktion av typen polynom $\cdot e^{\dots}$ eller polynom i $x, y$ | Kedjeregel (polära koordinater) med givna värden |
| **u3** | "Beräkna följande integraler:" (a) dubbelintegral mellan två kurvor, (b) trippelintegral av "$cz$ + udda term" över en rotationssymmetrisk kropp | `udda-term-symmetri`, cylindriska koordinater, $\int_0^2 (4 - r^2)r\,dr$-liknande | (a) parabel/linje/hyperbel; (b) kon eller paraboloid under planet $z = c$ | Bara trippelintegral/volym |
| **u4** | Flöde genom en del av en yta (halvsfär, kon eller paraboloid) med "*Ledning:* Gauss sats", sluten med en bottenskiva | `sluta-ytan-gauss`, divergens som förenklas | Halvsfär eller kon med radie 2; orientering via normalens tredje komponent | Kedjeregel/riktningsderivata med berättelse och enheter (som aug u4) |
| **u5** | (a) Är $\mathbf F$ konservativt? Ange i så fall potential. (b) kurvintegral | Svaret på (a) "nej", sedan `sluta-kurvan-green`; eller `potential-ger-slutpunkt-minus-startpunkt` | Halvcirkel eller rät linje; fält med $\sin$/$\cos$-termer som tar ut varandra | Ren Green över sluten kurva |
| **u6** | Parametriserad yta: (a) känn igen ytan, (b) $\hat{\mathbf N}\,dS$, (c) flöde | `kann-igen-ytan`; orientering via tredje komponent | Yta i cylindriska parametrar $(r\cos\theta, r\sin\theta, g(r,\theta))$ | Green-uppgift (som okt u6) |

**Övergripande förutsägelser** (graderas separat):

- Ö1. 6 uppgifter à 5 p.
- Ö2. Minst en uppgift har "*Ledning:*".
- Ö3. Minst ett svar är en π-multipel med radie 2 någonstans.
- Ö4. Ingen uppgift om tangentplan, taylorpolynom, Lagrange eller Stokes.
- Ö5. Vektorer som kolumnvektorer i hakparenteser.
- Ö6. Minst en "ful" term som försvinner (udda symmetri eller tar ut varandra).
- Ö7. Högst en berättelseuppgift.
