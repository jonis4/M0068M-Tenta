# Inbördes likheter mellan tentor och seminarier (fas 5b)

Här samlas uppgifter som är varianter av varandra: samma mall med nya siffror eller funktioner, inom en serie eller mellan serier.

**Metod (2026-11-25):**
1. Alla 154 uppgiftstexter är jämförda parvis mellan olika källor (`likheter.py`). Jämförelsen gäller textlikhet (difflib) och gemensamma normaliserade formeluttryck.
2. Uppgiftstyper och knep från fas 2 är använda.
3. Varje par nedan är granskat för hand.

**Nivåer:**
- **identisk:** ordagrann kopia
- **samma objekt:** samma funktion, kurva eller område, med en annan fråga
- **samma mall:** samma uppgiftsstruktur med nya data
- **samma formulering:** återkommande fras

---

## 1. Identiska uppgifter (kopior)

Alla kopior går från M0055M-tentor till Fabricius problemseminarier V26.

| Original (M0055M-tenta) | Kopia (seminarium) | Kommentar |
|---|---|---|
| 2025-01-14 u3 (kritiska punkter till $\ln(x + y) + x^2 - y$) | PS2 u4 | Ordagrann (likhet 1.00). |
| 2025-03-13 u2 (taylorpolynom av ordning två, samma funktion och punkt) | PS2 u2 | Ordagrann (0.99). |
| 2025-05-28 u6 (parameterkurva, $\int x\,dy$ och ett konservativt fält) | PS4 u5 | Ordagrann. Rubriken i PS4 har till och med kvar "(5 p)" från tentan. |
| 2025-01-14 u5 (två paraboloider, ellipsprojektion, volym) | PS3b u5 | Ordagrann, utom tipsraden. |
| 2026-01-13 u2 (kritiska punkter till $4xy - 2y^2 - x^4$) | PS2 u3 | Samma funktion. Seminariet har ett tips om Hessianen. |
| 2025-03-13 u4 (gränser för $\frac{4}{x+1} \le y \le 7 - 2x$ i båda ordningarna) | PS3a u2 | Samma område och fråga. |

**Slutsats:** problemseminarierna V26 är delvis sammanställda ur M0055M-tentorna 2025–2026. Ingen seminarieuppgift är kopierad från Strömbergs M0068M-tentor, och omvänt har Strömberg inte tagit någon seminarieuppgift ordagrant till sina tentor.

## 2. Samma objekt i olika uppgifter

| Uppgifter | Gemensamt objekt | Skillnad |
|---|---|---|
| M0055M 2025-01-14 u3, 2025-03-13 u2, PS2 u2, PS2 u4 | $f = \ln(x + y) + x^2 - y$, punkten $(-1/2, 3/2)$ | Klassificering mot taylorpolynom. Den kritiska punkten gör att linjära termer saknas i Taylorpolynomet. |
| M0055M 2024-08-29 u3, 2025-01-14 u1 | Kurvan $4x^2 - 3xy + y^2 = 11$ | Lagrange mot normal och tangent i $(2, 5)$, som är maxpunkten i 2024-08-29. |
| M0055M 2024-08-29 u5, 2024-10-23 u5 | Området $x^2 \le y \le 1$, $0 \le z \le 1 - y$ | Volym mot gränser i tre ordningar. |
| M0055M 2024-05-28 u5, 2024-10-23 u7 | Linsen mellan två enhetssfärer med centrum i $(0,0,0)$ och $(0,0,1)$ | Volym mot Gauss ($\iiint z$). Samma figur. |
| M0055M 2024-05-28 u6, PS5 u2b | $\mathbf F = e^{y+2z}(\mathbf i + x\mathbf j + 2x\mathbf k)$ | Kurvintegral mot rotation och potential. |
| PS4 u1c, PS4 u4 | $\mathbf F = (1 + xy)e^{xy}\mathbf i + x^2e^{xy}\mathbf j$ | Konservativt? mot kurvintegral. |
| PS4 u1e, PS5 u1a | $\mathbf F = 2xz\,\mathbf i - 3yx\,\mathbf j + zy\,\mathbf k$ | Rotation mot divergens. |
| PS5 u5, PS5 u8 | Sadelytan $z = xy$ över enhetsskivan | Area mot Stokes. |
| M0068M 2026-05-29 u4b, PS3b u4 | Integranden $z\sqrt{x^2 + y^2}$ | Kalott (Strömberg) mot halvklot (Fabricius). |
| M0068M 2026-05-29 u6, M0055M 2026-01-13 u7 | Konytan $z = \sqrt{x^2 + y^2}$ med Gauss sats och lock | Olika fält och höjder. Olika författare. |

## 3. Samma mall med nya data

### Inom Strömbergs M0068M-tentor (maj, aug, okt 2026)

| Mall | Förekomster | Gemensamt | Ändrat |
|---|---|---|---|
| Extremvärden på kompakt område | maj u1, aug u2, okt u1 | Formuleringen "Bestäm det största och det minsta värde som funktionen … antar på området $K$". $f$ förenklas på den krökta eller sneda randen. | Halvellips, halvcirkel och triangel. |
| (a) extremal riktningsderivata + (b) klassificering | maj u2, okt u2 | Två deluppgifter med 2 + 3 p. Pythagoreiska gradienter, $(3, 4)$ respektive $e(3, 1)$. | Minsta mot största riktningsderivata. |
| (a) dubbelintegral + (b) trippelintegral "$cz$ + udda term" | aug u3, okt u3 | (b) har ett rotationssymmetriskt område och en udda term ($z^2\sin(2xy)$, $\sin(xy^2)$) som försvinner. | Kon mot paraboloid. |
| (a) konservativt? + (b)/(c) kurvintegral | aug u5, okt u5 | Ett fält som "nästan" är konservativt och ett som är det. | Green med slutning mot potential. |
| Gauss sats med lock eller botten | maj u6, okt u4 | "*Ledning:* Gauss sats kan underlätta beräkningen." **ordagrant**. Konstant term i $F_3$. | Kon mot halvsfär. |
| Greens sats | maj u5, okt u6 | Fula termer försvinner i $Q_x - P_y$. Polära koordinater. | Sektor mot optimering av kurvan. |
| Orientering "(så att normalvektorns tredje komponent är positiv)" | aug u6, okt u4 | Formuleringen ordagrant. | Helikoid mot halvsfär. |

### Inom M0055M-serien (2024–2026)

| Mall | Förekomster |
|---|---|
| "Bestäm och klassificera samtliga/de kritiska punkterna till $f$" | 2024-01-09 u3, 2024-03-14 u2, 2024-05-28 u3, 2024-08-29 u2, 2025-01-14 u3, 2025-05-28 u2, 2025-10-21 u2, 2026-01-13 u2, alltid uppg. 2 eller 3 |
| Tangentplan till nivåyta (+ tangentvektor eller parallellt plan) | 2024-03-14 u1, 2024-08-29 u1, 2024-10-23 u1, 2025-05-28 u1, 2025-08-28 u1, 2026-03-12 u1, alltid uppg. 1 |
| Tangentvektor till en snittkurva via $\mathbf N_1 \times \mathbf N_2$ | 2024-08-29 u1b, 2025-05-28 u1b (även PS1 u5) |
| Punkter där tangentplanet är parallellt med ett givet plan | 2024-03-14 u1, 2025-08-28 u1b (även PS1 u6) |
| Byte av integrationsordning eftersom primitiv saknas | 2024-03-14 u4 ($ye^{xy}$), 2025-10-21 u4b ($xe^{y^2}$), 2026-03-12 u4 ($e^{y^3}$); PS3a u4 ($x\cos y^2$); jfr Adams 15.2 Ex. 3 |
| Integral över en triangel "vars hörn ligger i punkterna …" | 2024-01-09 u4, 2024-05-28 u4, 2025-01-14 u4 (drake), 2025-05-28 u4 |
| Linjär avbildning till standardtriangeln | 2024-05-28 u4b (även PS3a u8) |
| $\min$/$\max$ av koordinaterna integrerat | 2024-08-29 u4 ($\min\{x, y\}$), 2025-08-28 u5 ($\max\{x, y, z\}$) |
| Kurvintegral med potential längs en krånglig polynom- eller rationell kurva | 2024-01-09 u6, 2026-03-12 u6c (även PS4 u4) |
| Divergens + flöde genom öppen yta, sluten med lock (sista uppgiften) | 2024-01-09 u7, 2024-08-29 u7, 2025-03-13 u7, 2025-05-28 u7, 2025-08-28 u7, 2026-01-13 u7 |
| Parametriserad rotationsyta, $\hat N\,dS$ med positiv $z$-komponent, flöde | 2025-01-14 u7, 2026-03-12 u7, 2024-03-14 u7 (sadelyta), 2025-10-21 u7 (Sakkara) |

### Mellan Strömberg och M0055M-serien

| Strömberg | M0055M | Gemensamt | Bedömning |
|---|---|---|---|
| maj u1, aug u2, okt u1 (extremvärden) | 2024-03-14 u3, 2025-08-28 u2, 2026-03-12 u3 | Kompakt område och randundersökning. | Gemensam kursuppgiftstyp. Formuleringarna skiljer sig ("Bestäm det största och det minsta värde som funktionen … antar på området" mot "Bestäm maximi- och minimivärdet av funktionen …"). |
| maj u3c (kryssprodukt för vektor ortogonal mot två) | 2024-01-09 u1c, 2024-08-29 u1b, 2025-05-28 u1b | $\mathbf n \times \mathbf v$. | Gemensamt knep. |
| maj u6 (kon, Gauss) | 2026-01-13 u7 (kon, Gauss) | Samma yta och metod. | Gemensam idé. Ingen ordagrann likhet. |

## Iakttagelser

1. **Strömberg återanvänder formuleringar ordagrant** mellan sina tre tentor, men aldrig uppgifter. Varje tenta har nya funktioner och områden.
2. **M0055M-författaren återanvänder objekt** (funktioner, kurvor, områden) mellan tentor, och har en fast uppgiftsordning: uppg. 1 tangentplan eller gradient, uppg. 2–3 kritiska punkter eller extremvärden, …, uppg. 7 flöde eller Gauss.
3. **Fabricius seminarier** är delvis ordagranna kopior av M0055M-tentor. De speglar alltså M0055M-traditionen, inte Strömbergs tentor.
4. Inga ordagranna likheter mellan Strömbergs uppgifter och M0055M-tentorna. Gemensamt är bara kursens uppgiftstyper och vanliga knep.
