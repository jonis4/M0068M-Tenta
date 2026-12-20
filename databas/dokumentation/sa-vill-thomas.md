# Så vill Thomas ha det

*Skriven 2026-12-19 ur Thomas lösningsförslag, granskad och godkänd av Jonatan 2026-12-19.*

**Vad det här är:** så här ställer Thomas Strömberg själv upp sina lösningar, avläst ur hans lösningsförslag till tentorna **maj** (2026-05-29) och **aug** (2026-08-27). Varje punkt säger var den syns.

**Vad det inte är:** en rättningsmall. Hur poängen delas ut finns inte i underlaget. Lösningsförslaget till **okt** (2026-10-20) är troligen skrivet av John Fabricius (`forfattare.md`), så det används inte här. Även Thomas lösningar har fel, se AV-1 till AV-3 (`avvikelser.md`), så räkna själv och kontrollera.

Förkortningar: *maj u1* = `M0068M_2026-05-29_u1`, *aug u2* = `M0068M_2026-08-27_u2`, osv.

---

## Allmänt
Typer: alla

- **Rita.** Nästan varje lösning har en handritad figur: området, kroppen, randen med namn och orientering, eller ett beroendeträd (maj u1, u3–u6, aug u2–u6).
- **Kolumnvektorer i hakparenteser** och streck över vektorer: $\bar F = \begin{bmatrix} P \\ Q \end{bmatrix}$, $\bar n$, $\hat N$ (maj u2, u3, u6, aug u5, u6).
- **Ekvationssystem som kedjor av $\iff$**, med systemet inom klammer (maj u1, u2, u4, aug u2).
- **Exakta svar**, inga decimaler: $\tfrac{2\pi(13\sqrt{13}-35)}{3}$, $-6\cos 8 + \sin 8 - \sin 2$ (maj u4a, aug u3a). Se också examinatorprofilen §4.
- **Enheter** på volym och massa: "v.e." och "m.e." (maj u4, aug u1).
- **Hjälpräkningar** ställs efter huvudkedjan med "för att …" (maj u4a: substitutionen, aug u6c: tre hjälpintegraler).
- **Delsvar markeras:** inramade med $\boxed{\ }$ (aug u4b, aug u5b) eller som en avslutande svarsrad (maj u1, aug u2).

## Största och minsta värde på kompakt område
Typer: `extremvarden-kompakt-omrade`

- Rita området och markera det, till exempel $K$ (maj u1, aug u2).
- Tre numrerade steg med rubrik: **1. Inre kritiska punkter**, **2. Singulära punkter** (här: "saknas"), **3. Randen** (maj u1: 1–3, aug u2: i–iii).
- Lös $f_1 = 0,\ f_2 = 0$ som ett system och säg att punkten ligger i det inre: "Detta är en inre punkt" (maj u1, aug u2).
- Dela randen i namngivna delar $\partial K = \gamma_1 \cup \gamma_2$ och rita dem (maj u1, aug u2).
- På varje randdel: sätt in randens ekvation så att $f$ blir en funktion av en variabel, och ange var den är störst och minst (maj u1: $f = 8 - x$ på ellipsbågen, aug u2: $f = x^4$ och $f = 81 + 32y$).
- Samla **alla intressanta punkter i en tabell** med $f$-värdena, och markera störst och minst (maj u1, aug u2: "← minst", "← störst").
- Svaret anger både värdet och punkten: $f(\pm 3, 0) = 81$ (aug u2).

## Riktningsderivata och kritiska punkter
Typer: `riktningsderivata-gradient`, `kritiska-punkter-klassificering`

- Räkna alla första- och andraderivator först, innan deluppgifterna: $f_1, f_2, f_{11}, f_{12}, f_{22}$ (maj u2).
- Skriv ut regeln: $D_{\bar u} f = \nabla f \cdot \bar u$ för enhetsvektorer $\bar u$ (maj u2a, aug u4c).
- Minsta riktningsderivata: $\bar u = -\nabla f / \lVert \nabla f \rVert$, värdet $-\lVert \nabla f \rVert$ (maj u2a).
- Kritiska punkter: $\nabla f = \bar 0$ löst som en $\iff$-kedja till en lista med punkter (maj u2b).
- **Klassificera med den kvadratiska formen** $Q(h,k) = f_{11}h^2 + 2f_{12}hk + f_{22}k^2$ i varje punkt, och **kvadratkomplettera**. Tecknet på varje term markeras med en klammer under ($+$ eller $-$) (maj u2b).
- Slutsatsen skrivs ut: "$Q$ är positivt definit och därför är $(0,0)$ en lokal minimipunkt". För indefinit form: ge två värden med olika tecken, t.ex. $Q(1,0) = 6 > 0$ och $Q(-1,2) = -2 < 0$ (maj u2b).

## Kurva på en yta, normal och tangent
Typer: `kurvor-ytor-parametrisering`, `tangentplan-normal-linjar-approximation`

- Visa att kurvan ligger på ytan genom att sätta in parametriseringen i ytans ekvation och förenkla till en identitet (maj u3a).
- För att hitta parametervärdet för en punkt: skriv systemet med numrerade ekvationer (1), (2), (3), lös den enklaste och pröva varje kandidat mot de andra. Avsluta med *Slutsats* (maj u3b).
- Normal: skriv ytan som $f(x,y,z) = 0$ och ta $\bar n = \nabla f(P)$. Tangent: $\bar v = \bar r'(t_0)$ (maj u3b).
- Kontrollera: $\bar n \cdot \bar v = 0$ (maj u3b). Tredje vektorn via kryssprodukt $\bar n \times \bar v$, med en figur som visar alla tre (maj u3c).

## Kedjeregeln
Typer: `kedjeregeln`

- Rita ett **beroendeträd** ($T$ → $x, y$ → $r, \theta$) (aug u4a).
- Skriv kedjeregeln fullt ut, $\frac{\partial T}{\partial r} = \frac{\partial T}{\partial x}\frac{\partial x}{\partial r} + \frac{\partial T}{\partial y}\frac{\partial y}{\partial r}$, numrera formlerna (1) och (2), och uttryck dem sedan i $x$ och $y$ (aug u4a).
- Använd de numrerade formlerna i nästa deluppgift och rama in svaren **med enhet**, t.ex. $^\circ\mathrm{C/m}$ (aug u4b, u4c).
- Riktningsvektorn $\overrightarrow{PQ}$ normeras till $\hat v$ innan den används (aug u4c).

## Multipelintegraler, volym och massa
Typer: `dubbelintegral`, `trippelintegral`, `polara-koordinater`, `cylindriska-koordinater`, `volym-massa-tillampning`

- Börja med **skärningen** mellan ytorna som ett system, och namnge projektionen på $xy$-planet, t.ex. $E: x^2 + y^2 \le 3^2$ (maj u4, aug u1, aug u3b).
- Avgör vilken yta som ligger överst genom att pröva en inre punkt, t.ex. $(0,0)$ (aug u1).
- Skriv volymen som $\iiint dV = \iint_E \left( \int dz \right) dA$ och integrera $z$ innerst (maj u4a, aug u1, aug u3b).
- Polära koordinater: gränserna skrivs under integraltecknet, $\iint_{0 \le r \le 3,\ 0 \le \theta \le 2\pi}$, och $r\,dr\,d\theta$ står med (maj u4, aug u1, aug u3b).
- Substitution visas i en hakparentes: $\left[ u = 13 - r^2,\ du = -2r\,dr \right]$ (maj u4a).
- **Symmetri:** en udda term stryks med motivering, "udda i $x$ … $D$ ligger spegelsymmetriskt kring planet $x = 0$", så att integralen av den är $0$ (aug u3b).
- Itererad integral över ett område som inte är en skiva: rita området och skriv gränserna ut, $\int_{y=1}^{y=4} \int_{x=1}^{x=4/y}$ (aug u3a).

## Kurvintegraler, Greens sats och konservativa fält
Typer: `kurvintegral`, `greens-sats`, `konservativt-falt-potential`

- Skriv $\bar F = \begin{bmatrix} P \\ Q \end{bmatrix}$ och räkna $\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$ explicit (aug u5a, maj u5).
- Konservativt? Är uttrycket inte konstant $0$ skrivs det ut: "vilket *inte* är konstant $= 0$. Därför är $\bar F$ *inte* konservativt" (aug u5a).
- Green: skriv $\gamma = \partial D$, rita $D$ med randen moturs, och byt till polära koordinater med gränserna under integraltecknet (maj u5, aug u5b).
- **Kurvan är inte sluten:** slut den med en sträcka $\sigma$, skriv Greens sats för $\gamma + \sigma$, och dela vänsterledet i "söks!" och $\int_\sigma$ (aug u5b).
- $\int_\sigma$ räknas separat, med en hakparentes som säger vad som gäller på $\sigma$: "$y = 0$, orientering från höger till vänster, $dy = 0$" (aug u5b).

## Flödesintegraler och Gauss sats
Typer: `flodesintegral`, `gauss-sats`, `parametriserad-yta`

- **Slut ytan** med ett lock eller en botten, namnge kroppen ($K$) och skriv $\partial K = Y \cup L$ med utåtriktad normal (maj u6).
- Skriv Gauss sats med den sökta integralen markerad ("söks") och lös ut den: $(\ast)\ \iint_Y = (1) - (2)$. Räkna (1) och (2) var för sig under egna rubriker (maj u6).
- Divergensen skrivs som $\nabla \cdot \bar F$ med kolumnvektorer (maj u6).
- Normalen på en graf: $\hat N\,dS = \pm \begin{bmatrix} -\partial z/\partial x \\ -\partial z/\partial y \\ 1 \end{bmatrix} dx\,dy$, och tecknet väljs efter orienteringen (maj u6).
- Parametriserad yta: $\hat N\,dS = \pm\left( \frac{\partial \bar R}{\partial r} \times \frac{\partial \bar R}{\partial \theta} \right) dr\,d\theta$. Motivera tecknet: "Orienteringen är den rätta för att tredjekomponenten är $> 0$" (aug u6b).
- Känn igen ytan med namn innan du räknar ("Ytan är en helikoid") och rita den (aug u6a).

---

## Underlag
- Lösningsförslagen till maj och aug i databasen (`losning.text_md` för `M0068M_2026-05-29_u1`–`u6` och `M0068M_2026-08-27_u1`–`u6`), transkriberade ur `M0068M_maj_26` s. 3–15 och `scan_strom_2026-09-16-10-53-54` s. 1–11.
- Författare: `forfattare.md` (maj och aug: troligen Strömberg, medel; okt: troligen Fabricius, medel).
- Typerna: databasens `klassificering.uppgiftstyper`. En uppgift visar de avsnitt där någon av dess typer står. Typer utan avsnitt här (t.ex. Lagrange) får ingen ruta, eftersom Thomas inte har någon lösning av den typen.
