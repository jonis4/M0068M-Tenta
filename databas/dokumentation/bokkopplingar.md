# Bokkopplingar (Adams, *Calculus: A Complete Course*, 10:e uppl.)

**Metod (PLAN.md fas 5a):**
1. Relevanta avsnitt i `Boken.md` identifieras utifrån uppgiftstypen.
2. Avsnittens exempel och övningar genomsöks efter samma funktion, område, fält eller konstruktion.
3. Hela flervariabeldelen (kap. 12–17) genomsöks med grep på nyckeluttryck. Sökningen normaliserar bort mellanslag, `{}` och `$`.

Sidnummer är bokens tryckta sidor.

**Klassning:**
- `identisk`: samma uppgift
- `modifierad`: samma struktur, andra siffror eller funktion
- `liknande-ide`: samma idé i annan form
- `ingen-hittad`: inget hittat. **Det betyder inte att uppgiften är "egen".**

**Status:** pilot, 2026-11-25. Problemseminarierna (PS1–PS5) jämförs när fas 5 körs för resten.

---

## M0068M 2026-05-29

| Uppgift | Adams | Sida | Koppling | Vad som är gemensamt och vad som skiljer |
|---|---|---|---|---|
| u1 | 14.2 (extremvärden på begränsade områden), övningar | 779–783 | `ingen-hittad` | Inget exempel med halv ellipsskiva eller med $f$ som innehåller randens uttryck. Avsnittet har bara allmänna metodexempel (triangel, $x \ge 0$, $y \ge 0$). |
| u2 | 14.1, övn. 3: $f = x^3 + y^3 - 3xy$ | 777 | `liknande-ide` | Ett kubiskt polynom vars kritiska punkter består av en sadelpunkt och ett lokalt extremum. Tentan har en annan funktion, och deluppgift (a) med riktningsderivata saknar motsvarighet. |
| u3 | 12.3, Example (snittkurva mot den elliptiska cylindern $x^2 + 4y^2 = 4$); 13.7, Example (tangent till snittkurva) | 663; 750 | `liknande-ide` | Uttrycket $x^2 + 4y^2$ och tangenten till en kurva på en yta förekommer, men inte kurvan $(2t\cos\pi t, t\sin\pi t, 4t^2)$ eller kryssproduktsdelen (c). |
| u4 | 15.6, övn. 3 (halvklot $x^2 + y^2 + z^2 \le 4$, $z \ge 0$); 15.7, övn. om sfär ovanför planet $z = 1$ | 867; 882 | `liknande-ide` | En sfärisk del avskuren av ett plan, men ingen kalott med densiteten $z\sqrt{x^2 + y^2}$. |
| u5 | **17.3, Example 3**: $\oint (x - y^3)\,dx + (y^3 + x^3)\,dy$ över en kvartscirkelskiva | 949 | `modifierad` | Samma konstruktion: termerna $-y^3$ och $x^3$ ger efter Green en integrand i $x^2$ och $y^2$, och området är en cirkelsektor. Tentan har en $\pi/4$-sektor (inte $\pi/2$), de olika koefficienterna $2x^3$ och $-y^3$ (som ger $6x^2 + 3y^2$, alltså inte radiellt) och extratermerna $2x + \cos y$. |
| u6 | 17.4, Example (konens volym med divergenssatsen); 17.4, övn. 11 (flöde ut ur en konisk domän, fält med $(z + 1)\mathbf k$) | 954; 956 | `liknande-ide` | Kon och Gauss sats. Tentan har en öppen konyta som sluts med lock, och ett fält med "fula" komponenter som försvinner i divergensen. |

## M0055M 2026-03-12

| Uppgift | Adams | Sida | Koppling | Vad som är gemensamt och vad som skiljer |
|---|---|---|---|---|
| u1 | 13.7, Example 6 (tangentplan till nivåyta) | 749 | `ingen-hittad` | Bara den allmänna metoden. Ytan $x + y^3z = y + xz^2$ och berättelsedelen (b) hittades inte. |
| u2 | 13.5, Sats 2 (Eulers sats om homogena funktioner) | 726 | `liknande-ide` | En identitet av typen $\sum x_i f_i = \ldots$ via kedjeregeln. Tentan har $w = f(xz, yz)$ och $x w_x + y w_y = z w_z$, inte homogenitet i allmän form. |
| u3 | 14.2, övn. 6: $f = xy(1 - x - y)$ över triangeln $(0,0)$, $(1,0)$, $(0,1)$ | 783 | `liknande-ide` | Max och min av ett polynom över en triangel. Tentan har en annan funktion och en annan triangel. |
| u4 | **15.2, Example 3**: $I = \int_0^1 dx\int_{\sqrt x}^1 e^{y^3}\,dy = \frac{e - 1}{3}$ | 843 | `modifierad` | Samma integrand $e^{y^3}$, samma idé (byt integrationsordning eftersom primitiv saknas) och samma typ av gräns $y = \sqrt{x}$. Tentan skalar området till $\sqrt{x}/2 \le y \le 1$ ($0 \le x \le 4$), så svaret blir $4(e - 1)/3$, och lägger till en areadel (a). |
| u5 | 15.2, övn. 22 (volym under $z = 1 - y^2$ och ovanför $z = x^2$) | 845 | `liknande-ide` | Samma begränsande yta $z = 1 - y^2$. Tentan har ett annat andra villkor ($0 \le x \le 2 - y - z$) och en deluppgift om $y$-intervallet. |
| u6 | 16.2 och 16.4 (potentialer, kurvintegraler) | 896–912 | `ingen-hittad` | Kurvan $(4t^3 + 3t^2 - 3t, -4t^3 + t^2 + 3t)$ och potentialen $x\ln(1 + e^y)$ hittades inte. |
| u7 | **16.6, övn. 12**: flöde av $\mathbf F = yz\,\mathbf i - xz\,\mathbf j + (x^2 + y^2)\mathbf k$ uppåt genom $\mathbf r = e^u\cos v\,\mathbf i + e^u\sin v\,\mathbf j + u\,\mathbf k$ | 930 | `modifierad` | Samma struktur: en rotationsyta parametriserad med (radie, vinkel) och ett fält med rotationsdelen $\pm(yz, -xz)$, som inte ger något flöde. Tentan har profilen $z = 3e^{-s}$ (Adams: $r = e^u$, $z = u$), en annan tredjekomponent ($z$) och en berättelseinramning (tältduk, vind). Se även 16.6, övn. 11 (konen $u\cos v, u\sin v, u$). |

---

## Iakttagelser (pilot, preliminärt)

- **Tre `modifierad`-kopplingar** (M0068M u5, M0055M u4 och u7) visar att *både* Strömberg och M0055M-författaren bygger uppgifter genom att modifiera Adams exempel och övningar. Båda använder samma kapitel 15–17.
- Strömbergs modifiering av 17.3 Example 3 är **avsiktligt försvårad**: sektorvinkeln ändras och koefficienterna görs olika, så att integranden inte längre blir radiell. Dessutom läggs en "ful" term ($\cos y$) till som försvinner i Green.
- M0055M-författarens modifieringar är **skalningar** ($\sqrt x \to \sqrt x/2$) och **ompaketeringar** (en ny profilkurva, en berättelse).
- `ingen-hittad` gäller främst uppgifter med specifika funktioner (M0068M u1, M0055M u1 och u6). Kurs-PM och problemseminarier ska sökas igenom innan något dras av det.

---

## Övriga tentor och seminarier (fas 5, 2026-11-25)

Samma metod som i piloten, alltså relevanta avsnitt och normaliserad grep. Grep-steget är automatiserat (`adams_auto.py`): varje uppgifts formeluttryck med minst 9 tecken, som förekommer i högst 4 rader i kap. 12–17, räknas som specifik träff. Alla specifika träffar är granskade för hand. `ingen-hittad` anger de avsnitt som genomsökts.

| Uppgift | Adams | Koppling | Kommentar |
|---|---|---|---|
| M0055M_2024-01-09_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-01-09_u2 | 13.7, 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-01-09_u3 | 14.1 Example (s. 776): f = xy e^{-(x²+y²)/2} | `liknande-ide` | Produkt av ett polynom och en exponentialfunktion. Klassificering. |
| M0055M_2024-01-09_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-01-09_u5 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-01-09_u6 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-01-09_u7 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-03-14_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-03-14_u2 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-03-14_u3 | 14.2 övn. 6 (s. 783): max/min över en triangel | `liknande-ide` | Polynom över en triangel med hörn på axlarna. |
| M0055M_2024-03-14_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-03-14_u5 | 15.6 övn. 3 (s. 867): integral över halvklotet x² + y² + z² ≤ 4, z ≥ 0 | `liknande-ide` | Samma område med en annan integrand. |
| M0055M_2024-03-14_u6 | 16.4, 17.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-03-14_u7 | 16.5, 16.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u1 | 13.7, 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u2 | 13.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u3 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u4 | 15.2, 15.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u5 | 12.3, 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u6 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-05-28_u7 | 16.6 övn. 9 (s. 930): flöde av x i + y j uppåt genom z = 2 - x² - 2y²; 16.3 Example (s. 904): snittkurvan mellan z = x² och z = 2 - x² - 2y² | `modifierad` | Samma ytor. Tentan kombinerar Adams paraboloid med villkoret $z \ge x^2$ från exemplet i 16.3, och tar fältet $(x, y, 2z)$. |
| M0055M_2024-08-29_u1 | 12.3, 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-08-29_u2 | 14.1 övn. 3 (s. 777): f = x³ + y³ - 3xy | `liknande-ide` | Kubiskt polynom med $xy$-term. |
| M0055M_2024-08-29_u3 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-08-29_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-08-29_u5 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-08-29_u6 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-08-29_u7 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u2 | 13.7, 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u3 | 14.1, 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u4 | 15.2, 15.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u5 | 15.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u6 | 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2024-10-23_u7 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u2 | 13.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u3 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u5 | 15.5, 15.6, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u6 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-01-14_u7 | 15.6, 16.5, 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u2 | 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u3 | 14.3 Example (s. 786–787): närmaste och avlägsnaste punkt på kurvan 17x² + 12xy + 8y² = 100 | `modifierad` | Samma bivillkorskurva. Adams har målfunktionen $x^2 + y^2$ (avstånd), tentan har $x^2$. |
| M0055M_2025-03-13_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u5 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u6 | 16.4, 17.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-03-13_u7 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u1 | 12.3, 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u2 | 14.1 övn. 3 (s. 777) | `liknande-ide` | Kubiskt polynom med $xy$-term. |
| M0055M_2025-05-28_u3 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u5 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u6 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-05-28_u7 | 15.6, 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u2 | 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u3 | 13.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u5 | 15.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u6 | 15.4, 16.4, 17.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-08-28_u7 | 15.5, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u2 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u3 | 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u4 | 15.2 Example 3 (s. 843): byte av integrationsordning för e^{y³} | `liknande-ide` | Samma idé ($e^{y^2}$ i stället för $e^{y^3}$, med faktorn $x$ som behövs). |
| M0055M_2025-10-21_u5 | 15.5, 15.6, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u6 | 12.3, 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2025-10-21_u7 | 16.5, 16.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2026-01-13_u1 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2026-01-13_u2 | 14.1 övn. 4 (s. 777): f = x⁴ + y⁴ - 4xy | `liknande-ide` | Ett fjärdegradspolynom med $xy$-term. |
| M0055M_2026-01-13_u3 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2026-01-13_u4 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2026-01-13_u5 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0055M_2026-01-13_u6 | 17.3 (s. 948–949): area = ½∮(x dy - y dx) | `liknande-ide` | Samma idé: $\oint -y\,dx + x\,dy = 2 \cdot$ area. |
| M0055M_2026-01-13_u7 | 17.4 Example (s. 954), övn. 11 (s. 956): kon och divergenssatsen | `liknande-ide` | Samma idé som M0068M 2026-05-29 u6. |
| M0068M_2026-08-27_u1 | 15.2, 15.4, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-08-27_u2 | 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-08-27_u3 | 15.2, 15.5, 15.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-08-27_u4 | 13.5, 13.7, 15.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-08-27_u5 | 17.4 övn. 1 (s. 951): Green över randen till en halvskiva | `liknande-ide` | Halvskiva och Green. Tentan har en öppen båge som sluts. |
| M0068M_2026-08-27_u6 | 15.6, 16.5, 16.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-10-20_u1 | 14.2 övn. 6 (s. 783) | `liknande-ide` | Polynom över en triangel. |
| M0068M_2026-10-20_u2 | 13.7, 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-10-20_u3 | 15.2, 15.5, 15.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-10-20_u4 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-10-20_u5 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_2026-10-20_u6 | 16.4, 17.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u1 | 12.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u10 | 13.5 (s. 728): ∂z/∂θ = -r sin θ ∂z/∂x + r cos θ ∂z/∂y | `identisk` | Samma härledning, där kedjeregeln ger polära derivator. |
| M0068M_seminarie_PS1_u11 | 13.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u12 | 13.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u2 | 12.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u3 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u4 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u5 | 12.3, 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u6 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u7 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u8 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS1_u9 | 13.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u1 | 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u10 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u11 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u12 | 14.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u2 | 13.9: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u3 | 14.1 övn. 4 (s. 777) | `liknande-ide` | Identisk med M0055M 2026-01-13 u2. |
| M0068M_seminarie_PS2_u4 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u5 | 14.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u6 | 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u7 | 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS2_u8 | 14.2 övn. 6 (s. 783): f = xy(1 - x - y) | `liknande-ide` | Polynom över en triangel. |
| M0068M_seminarie_PS2_u9 | 14.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u1 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u2 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u3 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u4 | 15.2 Example 3 (s. 843) | `liknande-ide` | Samma idé, med $x\cos(y^2)$. |
| M0068M_seminarie_PS3a_u5 | 15.2, 15.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u6 | 15.2, 15.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u7 | 15.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3a_u8 | 15.2, 15.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3b_u1 | 15.5, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3b_u2 | 15.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3b_u3 | 16.6 övn. 4 (s. 930): flöde ut ur konen 0 ≤ z ≤ 1 - √(x² + y²) | `liknande-ide` | Samma kon. Adams frågar efter flöde, seminariet efter en trippelintegral. |
| M0068M_seminarie_PS3b_u4 | 15.6 övn. 3 (s. 867) | `liknande-ide` | Halvklot. Integranden $z\sqrt{x^2 + y^2}$ är densamma som i M0068M maj u4b. |
| M0068M_seminarie_PS3b_u5 | 15.5, 15.6, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS3b_u6 | 15.5, 15.6, 15.7: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u1 | 16.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u2 | 16.2: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u3 | 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u4 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u5 | 16.2, 16.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS4_u6 | 16.4, 17.3: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u1 | 17.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u2 | 16.2, 17.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u3 | 17.1: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u4 | 16.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u5 | 16.5, 16.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u6 | 15.6, 16.6: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u7 | 16.6, 17.4: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |
| M0068M_seminarie_PS5_u8 | 16.4, 17.5: inget motsvarande exempel eller övning hittat | `ingen-hittad` |  |

**Fördelning (dessa 141 uppgifter):** `identisk` 1, `ingen-hittad` 122, `liknande-ide` 16, `modifierad` 2.

**Iakttagelser:**
- Inga M0068M-uppgifter från augusti eller oktober är `identisk` eller `modifierad` mot Adams. Strömbergs uppgifter har bara gemensam idé med boken, utom maj u5 (17.3 Ex. 3).
- M0055M-författaren tar konkreta kurvor och ytor direkt ur Adams exempel ($17x^2 + 12xy + 8y^2 = 100$; $z = 2 - x^2 - 2y^2$ med $z = x^2$; $e^{y^3}$ i piloten).
- Fabricius seminarieuppgifter bygger främst på M0055M-tentor (se `inbordes-likheter.md`), mer sällan direkt på Adams.
