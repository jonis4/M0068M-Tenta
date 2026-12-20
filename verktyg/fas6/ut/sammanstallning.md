# Fas 6: sammanställning av steg 5 och 6/9 (genererad av verktyg/fas6/sammanstall.py)

## Steg 5, visuell kontroll

Uppgifter med resultat: 81 av 81. Saknas: 0. Utanför uppdraget: 0.

- text: OK 78, FYND 3
- poang: OK 80, FYND 1
- svar: OK 80, FYND 1

Uppgifter med minst ett FYND (5):
- M0055M_2025-01-14_u7 (M0055M_2025-01-14.md): text → **anmarkning**: Originalet har "del del", konverteringen har rättat det tyst. Intern anmärkning (Fas 6) tillagd. Uppgiftstexten står kvar som i den konverterade källan.
- M0055M_2025-03-13_u1 (M0055M_2025-03-13.md): svar → **rattat**: officiellt_md för b har nu hela ledet med (7, −6, 4) · (1/3)(2, −2, 1) = 10. Ändrat i verktyg/fas4/M0055M_2025-03-13.py (00:12, efter agentens rapport).
- M0055M_2026-03-12_u6 (M0055M_2026-03-12.md): text → **motiverat**: "(1,8; 1)" står i den konverterade källan och kopieras ordagrant till text_md, ingress_md och figurankaret. Rätt värde (9/4, 3/4) finns i beskrivning_md och i korrekt_md för a, och felet är dokumenterat i anmärkningen från fas 4.
- M0068M_seminarie_PS1_u1 (M0068M_seminarie_PS1.md): text → **rattat**: Beslut F1: figuren är beskriven mot pdf-sidan (110 och 250 dpi) och tillagd i figurer[] som u1 med ankare null. Anmärkningen säger att den saknas i konverteringen.
- M0068M_seminarie_PS4_u5 (M0068M_seminarie_PS4.md): poang → **anmarkning**: "(5 p)" är kvar från M0055M 2025-05-28 u6. Seminarieuppgifter har ingen poäng, så poang står kvar som null. Intern anmärkning (Fas 6) tillagd.

## Steg 6 och 9, andra granskningen

Uppgifter med resultat: 173 av 173. Saknas: 0. Utanför uppdraget: 0.

- svar: OK 170, FYND 3
- kapitel: OK 162, FYND 11
- titel: OK 173, FYND 0

Uppgifter med minst ett FYND (14):
- AI_A_u3 (AI_A.md): kapitel → **rattat**: Beslut F2: 15.4 gäller nu bara (a) (jacobian); 15.6 tillagt för (b) (z innerst, sedan cylindriska koordinater).
- AI_A_u4 (AI_A.md): kapitel → **rattat**: Beslut F2: 15.4 ersatt med 15.6.
- AI_B_u4 (AI_B.md): kapitel → **rattat**: Beslut F2: 15.4 ersatt med 15.6.
- M0055M_2024-01-09_u4 (M0055M_2024-01-09.md): kapitel → **motiverat**: Beslut F4: ingen 15.4. Variabelbytet antyds bara i en kommentar och genomförs inte, och ett också-kapitel kräver att metoden används i källan.
- M0055M_2024-10-23_u7 (M0055M_2024-10-23.md): svar → **rattat**: (a) officiellt_md var avklippt vid en sidmarkering; nu tre utdrag: meningen, formeln och "förutsatt att …". (b) intern anmärkning (Fas 6) om att delintegralerna står i omvänd ordning (13π/192 och 9π/64, omräknat med sympy). Summan 5π/24 är rätt, så status stammer och inget AV-nummer.
- M0055M_2025-03-13_u1 (M0055M_2025-03-13.md): svar → **rattat**: Samma som visuellt:M0055M_2025-03-13_u1: officiellt_md för b har nu hela ledet.
- M0055M_2025-03-13_u7 (M0055M_2025-03-13.md): kapitel → **motiverat**: Beslut F4: 16.6 står kvar som huvud. Flöde räknas direkt både i (b) och för den tillagda ytan i (c); Gauss sats (17.4) används bara i (c).
- M0055M_2025-05-28_u5 (M0055M_2025-05-28.md): kapitel → **rattat**: 15.7 borttaget (ren volym, praxisregeln). Kvar: 15.5 huvud.
- M0055M_2025-08-28_u3 (M0055M_2025-08-28.md): svar → **rattat**: korrekt_md för b har nu definitionen u = e^x cos y, v = e^x sin y.
- M0068M_2026-08-27_u1 (M0068M_2026-08-27.md): kapitel → **rattat**: Beslut F3: huvudkapitlet är metoden: 15.4 huvud, 15.2 också. kapitel_kursverktyget står kvar ordagrant.
- M0068M_2026-08-27_u3 (M0068M_2026-08-27.md): kapitel → **rattat**: Kapitelmotiveringen för 15.2 säger nu 1 ≤ x ≤ 4/y.
- M0068M_2026-08-27_u5 (M0068M_2026-08-27.md): kapitel → **rattat**: Beslut F3: 17.3 huvud för (b), 16.4 också för (b). kapitel_kursverktyget står kvar ordagrant.
- M0068M_seminarie_PS1_u2 (M0068M_seminarie_PS1.md): kapitel → **rattat**: Beslut F4: 8.2 (Parametric Curves) i stället för 12.3, eftersom kurvan är plan. Figuren är tillagd enligt F1.
- M0068M_seminarie_PS3a_u7 (M0068M_seminarie_PS3a.md): kapitel → **motiverat**: Beslut F4: ingen 15.1. Symmetriargument används i många uppgifter och får inget eget kapitel, precis som andra allmänna egenskaper hos integralen.

## Åtgärder

FYND: 19. rattat: 13, anmarkning: 2, motiverat: 4

