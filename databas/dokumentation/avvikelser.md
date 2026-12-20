# Avvikelser

Här loggas fel i **originalen**, alltså i uppgifter eller officiella lösningar. Inget skrivs över. I fas 3 läggs avvikelser mellan den officiella lösningen och omräkningen till.

Konverteringsfel finns i `konverteringsfel.md`.

| # | Källa | Uppg. | Står i originalet | Bör vara | Påverkar svaret? | Upptäckt | Status |
|---|---|---|---|---|---|---|---|
| AV-1 | `M0068M_maj_26.pdf` s. 11 (handskriven lösning) | 4b | $m = \frac{\pi(405-243)}{5} = \frac{262\pi}{5}$ m.e. | $405 - 243 = 162$, så $m = \frac{162\pi}{5}$ | **ja** | `_INDEX.md`/`PLAN.md`, bekräftad visuellt i fas 1 | **bekräftad i fas 3** (2026-11-25): `verifiering/M0068M_2026-05-29_u4.py` ger $162\pi/5$ både symboliskt (skivning i $z$-led) och numeriskt (scipy). Rätt svar: $162\pi/5$. Säkerhet: hög. |
| AV-2 | `M0068M_maj_26.pdf` s. 3 (handskriven lösning) | 1 | "Längs $\gamma_1$ är $x^2+4y^2=1$ … $f = 2\cdot1 - x = 2-x$" | $x^2+4y^2=4$, $f = 8-x$ | nej. Tabellen på s. 4 ($f(2,0)=6$, $f(0,\pm1)=8$) och svaret bygger på det rätta uttrycket. | fas 1 | skrivfel |
| AV-3 | `M0068M_maj_26.pdf` s. 6 (handskriven lösning) | 2b | $6\left((h+\frac k2)^2 - \frac{k^3}{4}\right) + 2k^2$ | $\frac{k^2}{4}$ | nej. Nästa rad, $6(h+\frac k2)^2 + \frac12 k^2$, är rätt. | fas 1 | skrivfel |
| AV-4 | `tenta260312_losn.pdf` s. 4 (uppgiften) | 6 | Två deluppgifter är märkta "(b)" | Den andra ska vara (c) | nej | konverteringen och fas 1 | numreringsfel i uppgiften. Lösningen använder (c). |
| AV-5 | `tenta260312_losn.pdf` s. 6 (handskriven lösning) | 1b | "Fishen" (två gånger) | "Fisken" | nej | fas 1 | stavfel |
| AV-6 | `M0055M.pdf` s. 5 (uppgiften, LTU-arkivets kopia) | 6a | "rotionsparaboloid" | "rotationsparaboloid" | nej | fas 0/1 | stavfel. Rätt i klassrumskopian `M0068M_tenta.pdf`. |
| AV-7 | `tenta241023_svar.pdf` s. 7 (svar) | 6 | $\int_{t=1}^{2}\left(F_1\frac{dx}{dt} + F_2\frac{dy}{dt} + F_3\frac{dy}{dt}\right)dt$ | $F_3\frac{dz}{dt}$ | nej. Nästa rad räknar med $dz/dt = 4t^3$. | fas 1 | skrivfel |
| AV-8 | `tenta250114_losn.pdf` s. 8 (handskriven lösning) | 3 | $f_{xx} = -\frac{1}{(x+y^2)} + 2$ | $-\frac{1}{(x+y)^2} + 2$ | nej. Hessianen räknar rätt. | fas 1 | skrivfel |
| AV-9 | `tenta250114_losn.pdf` s. 9 (handskriven lösning) | 5a | $z = x^2 + 3x^2$ (två gånger) | $z = x^2 + 3y^2$ | nej. Nästa steg räknar rätt. | fas 1 | skrivfel |
| AV-10 | `tenta250114_losn.pdf` s. 12 (handskriven lösning) | 7b | $(0,0,c)\cdot(\ldots) = \cos s$ | $c\cos s$ | nej. Nästa rad räknar med $c$. | fas 1 | skrivfel |
| AV-11 | `tenta250313_svar.pdf` s. 6 (svar) | 5 | "Om $1 \le z \le 2$ $D(z)$ så är …", "triangel triangel", samt $\int (z-1)^2\,dx$ och $\int (z-2)^2\,dx$ | utan överflödigt $D(z)$, ett "triangel", $dz$ | nej | fas 1 | skrivfel |
| AV-12 | `tenta250828_losn.pdf` s. 11 (handskriven lösning) | 7 | $\bar F = \ldots + 4e^{x+y}\hat{\jmath}$ | $\hat{k}$ | nej. Divergensen räknas rätt. | fas 1 | skrivfel |
| AV-13 | `PS2_svar.pdf` (Fabricius) | 3, 10 | "Klassificiering", "Änpunkter" | klassificering, ändpunkter | nej | fas 1 | stavfel |
| AV-14 | `PS4; sammanfattning….pdf`, `PS5; sammanfattning….pdf` (Fabricius) | fotnot, referenser | "irrotanellt", "vekfältets", "Cristopher Essex" | irrotationellt, vektorfältets, Christopher | nej | fas 1 | stavfel |
| AV-15 | `PS1_svar.pdf` (Fabricius) | 12 | sista raden: $f_1 + 6f_{11} + \ldots$ | $f_2 + \ldots$ | ja (slutsvaret) | `_INDEX.md`, bevarat i fas 1 | **PS1 u12: bekräftad i fas 3 (testfunktioner), rätt är f₂** (2026-11-25), säkerhet hög |
| AV-16 | `PS2_svar.pdf` (Fabricius) | 8 | "$g_2(1/3)$" | $g_3(1/3)$ | nej | `_INDEX.md` | tryckfel |
| AV-17 | `PS2_svar.pdf` (Fabricius) | 10 | min och max anges med samma punkt | max i $(-1/\sqrt7, 3/\sqrt7)$ | ja | `_INDEX.md` | **PS2 u10: bekräftad i fas 3, maxpunkten är (-1/√7, 3/√7)** (2026-11-25), säkerhet hög |
| AV-18 | `PS2_svar.pdf` (Fabricius) | 12 | "$4z^2 = 16 \iff x = \pm 2$" | $z = \pm 2$ | nej | `_INDEX.md` | tryckfel |
| AV-19 | `PS3a_svar.pdf` (Fabricius) | 8 | $2(2u - v) + (3u + 2v) = 4u$, svar $14/3$ | $7u$, svar $49/6$ | **ja** | `_INDEX.md`, bevarat i fas 1 | **PS3a u8: bekräftad i fas 3 (affin parametrisering), rätt är 49/6** (2026-11-25), säkerhet hög |
| AV-20 | `PS3b_svar.pdf` (Fabricius) | 3 | radie $\sqrt{1-z}$ | $1 - z$ | nej (arean i nästa rad stämmer) | `_INDEX.md` | skrivfel |
| AV-21 | `PS3b_svar.pdf` (Fabricius) | 5a | "$3y^3$" | $3y^2$ | nej | `_INDEX.md` | tryckfel |
| AV-22 | `PS3b_svar.pdf` (Fabricius) | 6 | $x = 3u$, $y = 4v$ | $x = 4u$, $y = 3v$ | nej (Jacobianen blir densamma) | `_INDEX.md` | ska verifieras i fas 3 |
| AV-23 | `PS5.pdf` och `PS5; sammanfattning….pdf` (Fabricius) | 8 | "$\mathbf F(x, y, x)$" | $\mathbf F(x, y, z)$ | nej | `_INDEX.md` | tryckfel i uppgiften |
