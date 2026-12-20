# Konverteringsfel

Här loggas avvikelser mellan en konverterad .md-fil och dess original-pdf. De konverterade filerna ändras inte. Där de avviker bygger fas 2 på originalet.

**Allvarlighetsgrad**

- **A**: påverkar matematiskt innehåll (siffror, tecken, villkor, svar)
- **B**: originaltexten är inte återgiven ordagrant, men matematiken stämmer (tyst rättelse, omskrivning)
- **C**: figurbeskrivning eller formatering

Fel i **originalen själva** loggas i `avvikelser.md`.

**Rättning** (från 2026-11-24, se PLAN.md fas 1): varje konverteringsfel rättas i .md-filen så att texten stämmer exakt med originalet. Det oförändrade läget finns i `backup_md_2026-11-20/`.

---

## Pilot (fas 1, 2026-11-20)

### `M0068M_maj_26.md` ↔ `tentor/M0068M_maj_26.pdf`

S. 1–2 (typsatta uppgifter): inga avvikelser. Uppgiftstext, siffror, villkor, poäng, ledningen och "Ingen av vektorerna … får vara nollvektorn" stämmer.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-1 | s. 3 | 1 (rand $\gamma_1$) | I löptexten står "$x^2 + 4y^2 = 4$" och "$f = 2 \cdot 4 - x = 8 - x$". En anmärkning säger att raden är "svårläst" och "ser närmast ut som" $=1$. | Fullt läsbart: "Längs $\gamma_1$ är $x^2+4y^2=1$ och därför är $f(x,y) = 2(x^2+4y^2) - x = 2\cdot1 - x = 2-x$". Konverteringen har ersatt originaltexten med den avsedda och beskrivit felet som en läsfråga. | B | rättad 2026-11-24 |
| KF-2 | s. 6 | 2b, $Q(h,k)$ i $(0,0)$ | "$6\left((h+\tfrac{k}{2})^2 - \tfrac{k^2}{4}\right) + 2k^2$" | "$6\left((h+\tfrac{k}{2})^2 - \tfrac{k^3}{4}\right) + 2k^2$" (exponenten 3, tydlig i 250 dpi). Tyst rättelse utan anmärkning. | B | rättad 2026-11-24 |
| KF-3 | s. 4 | 1, figur | "de **fyra** kandidatpunkterna markerade", men sedan räknas fem punkter upp | Fem röda punkter: $(0,1)$, $(0,-1)$, $(0,0)$, $(1/4,0)$, $(2,0)$ | C | rättad 2026-11-24 |

Övriga sidor (s. 5, 7–15) har inga avvikelser. Formler, gränser, tecken, figurbeskrivningar och svar stämmer. Anmärkningen om $262\pi/5$ på s. 11 återger originalet korrekt och rättar inte tyst.

### `2026-05-29 M0055M.md` ↔ `tentor/2026-05-29 M0055M.pdf`

Inga avvikelser.

- S. 1–2: systemrutorna, "Totalpoäng: 10" och den alternativa uppgift 6 för M0072M stämmer ordagrant.
- Rubriksidorna (s. 3, 6, 9, 12, 15, 18, "Question N Attached") stämmer.
- Uppgiftstexten (s. 4–5) är identisk tecken för tecken med `M0068M_maj_26.md` s. 1–2, som är kontrollerad visuellt. Textlagret i pdf:en är identiskt med `M0068M_maj_26.pdf` (fas 0).

### `tenta260312_losn.md` ↔ `tentor/tenta260312_losn.pdf`

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-4 | s. 4 | 6, figur | "den **börjar** i en punkt på positiva $x$-axeln … gör en ögla genom origo (där den **korsar sig själv nära $(0,0)$** …) och **slutar** i en punkt uppe till höger" | Figuren har inga riktningspilar, bara två ändpunkter markerade med prickar. Kurvan går genom origo, men den korsar sig själv vid ungefär $(1.8,\ 1)$, till höger om $y$-axeln. Beskrivningen hittar alltså på en orientering som inte finns i figuren. Den motsäger också lösningen (s. 9), där startpunkten är $(2,2)$ och slutpunkten $(4,0)$. Uppgift 6a går just ut på att bestämma orienteringen. | **A** | rättad 2026-11-24 |
| KF-5 | s. 1 | 1, bild | "Fotografi (**gråskala**)" | Färgfotografi | C | rättad 2026-11-24 |
| KF-6 | s. 6 | 1b | "Fisken börjar …", "kommer fisken att …" | "Fishen börjar …", "kommer fishen att …" (stavfel i originalet, två gånger). Tyst rättelse. | B | rättad 2026-11-24 |
| KF-7 | s. 7 | 3 | "Singulära punkter: saknas." Inga småskisser. | "Singulärapunkter: saknas" (hopskrivet). I marginalen finns tre små skisser av graferna till $g_1$ (sträcka), $g_2$ (båge) och $g_3$ (sträcka). De är inte beskrivna. | C | rättad 2026-11-24 |
| KF-8 | s. 10 | 7a | "(tredje komponenten $s \ge 0$, alltså plustecken)" | Ingen sådan mening. Originalet har bara en rödstreckad ring runt $s$ med pilen "$\geq 0$" och "$(+)$". Konverteringen har skrivit om anteckningen till löptext. | C | rättad 2026-11-24 |

S. 2, 3, 5, 8 och 9 har inga avvikelser. Uppgiftstexter, poäng ("Totalpoäng: 3/3/4/5/5/5/5"), villkor, orienteringsangivelser ("positiv $z$-komponent"), tipset och alla formler i lösningarna stämmer. Den dubbla "(b)" i uppgift 6 är korrekt återgiven, med en anmärkning.

**Tysta rättelser:** konverteringen säger själv att "uppenbara skrivfel utan betydelse för resultatet har rättats tyst". Två sådana hittades vid sidjämförelsen, KF-6 och KF-7. Inga tysta rättelser av matematiskt innehåll hittades.

---

## Fas 1, resten (från 2026-11-24)

### `M0068M_tenta.md` ↔ `tentor/M0068M_tenta.pdf`

Inga avvikelser. Alla 3 sidor är jämförda visuellt.

### `M0055M.md` ↔ `tentor/M0055M.pdf`

Försättsblad (s. 1) och mallsida (s. 2) stämmer. S. 3–5 har samma textlager som `M0068M_tenta.pdf`, och .md-texten är identisk med `M0068M_tenta.md`. Det enda undantaget är KF-9.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-9 | s. 5 | 6a | "rotationsparaboloid" | "rotionsparaboloid" (stavfel i originalet). Tyst rättelse. | B | rättad 2026-11-24 |

### `scan_strom_2026-09-16-10-53-54.md` ↔ `tentor/scan_strom_2026-09-16-10-53-54.pdf`

Alla 11 handskrivna sidor är jämförda. Formler, gränser, tecken, tabeller och svar stämmer. Inga tysta rättelser av matematiskt innehåll hittades. På s. 4, uppg. 3a, är "$-8\cos 8$" skrivet så att den sista 8:an liknar ett θ. Konverteringens tolkning $\cos 8$ är den enda som är matematiskt rimlig och lämnas orörd.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-10 | s. 10 | 6b | "$(\text{tredje komponenten } r > 0)$" inskrivet i formeln | Ingen sådan text. $r$ är streckat inringat med pilen "$>0$". Konverteringen har skrivit om markeringen till löptext. | C | rättad 2026-11-24 |
| KF-11 | s. 2 | 2, figur | Texten "Radie 3" i figuren saknas | Figuren har texten "Radie 3" | C | rättad 2026-11-24 |

### `M0068M_tenta-1.md` ↔ `tentor/M0068M_tenta-1.pdf`

Inga avvikelser. Båda sidorna är jämförda visuellt, inklusive figuren i uppg. 6.

### `M0055M_okt_26.md` ↔ `tentor/M0055M_okt_26.pdf`

Försättsbladet (s. 1) och mallsidan (s. 2) stämmer. S. 3–4 har samma textlager som `M0068M_tenta-1.pdf`, och .md-texten är identisk.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-12 | s. 1 | försättsblad | "Kurskod: M0068M, M0055M" | "M0068M M0055M" (utan komma) | C | rättad 2026-11-24 |

### `M0068M_tentamen_2026-10-20_losningsforslag.md` ↔ `tentor/M0068M_tentamen_2026-10-20_losningsforslag.pdf`

Inga avvikelser. Alla 12 maskinskrivna sidor är jämförda mot textlagret: text, formler, gränser, svar och fotnoten på s. 11. Dokumentet har inga figurer, bara ramar runt svaren.

### `M0055M 260113.md` ↔ `tentor/M0055M 260113.pdf`

Inga avvikelser. Alla 5 sidor är jämförda visuellt: uppgiftstexter, poäng, villkor, orienteringen i uppg. 7b och figurerna. Figurbeskrivningen i uppg. 4 anger hörnens koordinater som härledda ur olikheten, vilket är korrekt markerat.

### `tenta240109_losn.md` ↔ `tentor/tenta240109_losn.pdf`

Alla 14 sidor är jämförda visuellt: 6 digitala uppgiftssidor och 8 handskrivna lösningssidor. Formler, gränser, tecken, figurer och svar stämmer. Figurbeskrivningen i uppg. 5 anger att hörnen är härledda ur olikheterna, vilket är korrekt markerat.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-13 | s. 5 | 6, figur | "Kurvan $C$ … **startar** uppe till vänster …" | Figuren har inga riktningspilar, bara två markerade ändpunkter och etiketten $C$ med en pil som pekar på kurvan. Orienteringen framgår bara av texten ($t$ från 0 till 1). Beskrivningen läser in en riktning som inte finns i figuren. Den råkar dock stämma med parametriseringen. | C | rättad 2026-11-24 |
| KF-14 | s. 11 | 5b | "så kan $z$ variera mellan planen" | "så kan z varierar mellan planen" (grammatiskt fel i originalet). Tyst rättelse. | B | rättad 2026-11-24 |

### `tenta240314_svar.md` ↔ `tentor/tenta240314_svar.pdf`

Inga avvikelser. Alla 6 sidor är jämförda visuellt: uppgiftstexter, poäng, villkor, orienteringen i uppg. 7a, figurerna och svarssidan s. 6.

### `tenta240528_losn.md` ↔ `tentor/tenta240528_losn.pdf`

Alla 13 sidor är jämförda visuellt: 5 digitala och 8 handskrivna. Formler, gränser, tecken och svar stämmer. Originalets stavning "sentrum" (s. 10) är korrekt bevarad.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-15 | s. 2 | 4, figur | Vänster triangel "ljusgrå", höger "mörkgrå" | Vänster rosa, höger blå | C | rättad 2026-11-24 |
| KF-16 | s. 3 | 5, figur | Överlappet "är mörkare" | Sfärerna är grå, överlappet blått och skärningscirkeln röd | C | rättad 2026-11-24 |
| KF-17 | s. 12 | 7a | "$(\text{tredje komponenten positiv!})$" inskrivet i formeln | $1$ är streckat inringat med pilen "positiv!". Omskrivet till löptext. | C | rättad 2026-11-24 |

### `tenta240829_losn.md` ↔ `tentor/tenta240829_losn.pdf`

Alla 10 sidor är jämförda visuellt: 4 digitala och 6 handskrivna. Formler, gränser, tecken, figurer och svar stämmer.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-18 | s. 4 | 7b, kommentar | "det sammanlagda flödet" | "det sammanlagd flödet" (grammatiskt fel i originalet). Tyst rättelse. | B | rättad 2026-11-24 |
| KF-19 | s. 10 | 7c | "$(+)\begin{pmatrix}2\1\1\end{pmatrix}$" | "$(\pm)$" (författarens notation: plus över ett understruket minus) med pilen "pekar bort från T". | C | rättad 2026-11-24 |

### `tenta241023_svar.md` ↔ `tentor/tenta241023_svar.pdf`

Uppgiftssidorna (s. 1–5) är jämförda visuellt och svarssidorna (s. 6–8) mot textlagret. Uppgiftstexter, poäng, gränser och svar stämmer.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-20 | s. 2 | 3, figur | "Konturplot i gråskala" | Konturplot i färg, där rött är maximum och blått minimum | C | rättad 2026-11-24 |
| KF-21 | s. 7 | 6, svar | "$F_3\frac{dz}{dt}$" | "$F_3\frac{dy}{dt}$" (skrivfel i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-22 | s. 5 | 7, figur | Överlappet "är mörkare" | Sfärerna är grå, överlappet blått och skärningscirkeln röd | C | rättad 2026-11-24 |

### `tenta250114_losn.md` ↔ `tentor/tenta250114_losn.pdf`

Alla 13 sidor är jämförda visuellt: 5 digitala och 8 handskrivna, med oklara ställen i 200 dpi. Konverteringen säger att den har rättat "uppenbara skrivfel" i tysthet. Tre sådana hittades och är nu återställda med anmärkning (KF-24–26). Den befintliga anmärkningen om "En normalvektor $\bar v$" i uppg. 1b stämmer med originalet.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-23 | s. 3, s. 5 | 5 och 7, figurer | Kurvan $C$ saknar färg- och stilangivelse. Kalotten "är mörkare". | $C$ är ritad streckad i rött. Kalotten är blå på en grå sfär. | C | rättad 2026-11-24 |
| KF-24 | s. 8 | 3 | "$f_{xx} = -\frac{1}{(x+y)^2} + 2$" | "$-\frac{1}{(x+y^2)} + 2$" (felplacerad exponent i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-25 | s. 9 | 5a, även figur | "$z = x^2 + 3y^2$" | "$z = x^2 + 3x^2$" i både ekvationssystemet och figuretiketten (skrivfel i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-26 | s. 12 | 7b | Under klammern: "$= c\cos s$" | "$= \cos s$" ($c$ saknas i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-27 | s. 12 | 7a | "($z$-komponenten skall vara $>0$, alltså plustecken.)" | Ingen sådan mening. $z$ är streckat inringat med pilen "Skall vara $>0$", och under $\sin s$ står "$\geq 0$". Omskrivet till löptext. | C | rättad 2026-11-24 |

### `tenta250313_svar.md` ↔ `tentor/tenta250313_svar.pdf`

Uppgiftssidorna (s. 1–5) är jämförda visuellt och svarssidorna (s. 6–7) mot textlagret. Uppgiftstexter, poäng och svar stämmer.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-28 | s. 6 | 5a/5b, svar | Ren text och "$dz$" | "Om $1 \le z \le 2$ $D(z)$ så är …", "en triangel triangel" och "$dx$" i stället för $dz$ i 5(b) (skrivfel i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-29 | s. 2–3 | 4 och 5, figurer | Kurvor och streckade linjer namngivna som om figuren hade etiketter | Figuren i uppg. 4 saknar axlar och kurvetiketter. De streckade linjerna i uppg. 5 är omärkta. Namnen är tolkningar utifrån texten. | C | rättad 2026-11-24 (markerat som tolkning) |

### `tenta250528_losn.md` ↔ `tentor/tenta250528_losn.pdf`

Alla 11 sidor är jämförda visuellt: 5 digitala och 6 handskrivna. Formler, gränser, tecken, figurer och svar stämmer. Konverteringen säger att den har rättat i tysthet, men inga sådana rättelser hittades i den här filen.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-30 | s. 4 | 6, figur | Ändpunkterna anges med koordinater och $t$-värden som om de stod i figuren | Figuren har inga etiketter, koordinater eller pilar. Koordinaterna följer bara av parametriseringen. | C | rättad 2026-11-24 (markerat som härlett) |

### `tenta250828_losn.md` ↔ `tentor/tenta250828_losn.pdf`

Alla 11 sidor är jämförda visuellt: 3 digitala och 8 handskrivna. Formler, gränser, tecken, figurer och svar stämmer, med ett undantag (KF-31). Datumet i det handskrivna sidhuvudet är "2025-08-28".

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-31 | s. 11 | 7 | "$+ 4e^{x+y}\hat{k}$" | "$+ 4e^{x+y}\hat{\jmath}$" (skrivfel i originalet, bekräftat i 220 dpi). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |

### `tenta251021_svar.md` ↔ `tentor/tenta251021_svar.pdf`

Uppgiftssidorna (s. 1–4) är jämförda visuellt och svarssidorna (s. 5–6) mot textlagret. Uppgiftstexter, poäng och svar stämmer. Den befintliga anmärkningen om "$\nabla f(1,0,2)$" stämmer med originalet. Riktningspilarna i figuren till uppg. 6 finns i originalet.

| # | Sida | Uppg. | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-32 | s. 3 | 6, figur | Koordinater och $t$-värden angivna som om de stod i figuren | Figuren saknar koordinater. Värdena följer av parametriseringen. | C | rättad 2026-11-24 (markerat som härlett) |

### Problemseminarier PS1–PS5 (12 filer) ↔ `Övningar/*.pdf`

**Metod:** alla 12 filer är maskinskrivna med fullständigt textlager.
1. Ordförrådet (alla ord med minst 4 bokstäver) och siffrorna jämfördes automatiskt mellan pdf och .md.
2. Varje avvikelse som flaggades granskades i sitt sammanhang.
3. Figurbeskrivningar med påståenden om riktning eller färg kontrollerades mot figurerna.

De kvarvarande sifferskillnaderna förklaras av sidnummer i sidfoten och av ihopskrivna tecken i textlagret.

| # | Fil | Var | Konverteringen | Originalet | Grad | Status |
|---|---|---|---|---|---|---|
| KF-33 | `PS2_svar` | uppg. 3, uppg. 10 | "Klassificering", "Ändpunkter" | "Klassificiering", "Änpunkter" (stavfel i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-34 | `PS4; sammanfattning…` | fotnot, referenser | "irrotationellt", "vektorfältets", "Christopher" | "irrota-nellt", "vek-fältets", "Cristopher" (stavfel i originalet). Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-35 | `PS5; sammanfattning…` | referenser | "Christopher Essex" | "Cristopher Essex". Tyst rättelse. | B | rättad 2026-11-24, anmärkning tillagd |
| KF-36 | `PS2` | uppg. 6, figur | "Konturplot (gråskala) … mörkt i båda ändar" | Konturplot i färg, från blått (negativt) till rött (positivt) | C | rättad 2026-11-24 |
| KF-37 | `PS4; sammanfattning…` | uppg. 4, figur | Ändpunkternas koordinater och $t$-värden som om de stod i figuren | Figuren saknar koordinater och pilar | C | rättad 2026-11-24 (markerat som härlett) |

Övrigt: `PS3b_svar` uppg. 6 med variabelbytet $x = 3u$, $y = 4v$ återger originalet korrekt. Felet är känt från `_INDEX.md` och hör till `avvikelser.md`, där det verifieras i fas 3.
