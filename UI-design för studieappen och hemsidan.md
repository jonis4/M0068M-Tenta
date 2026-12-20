# UI-design för studieappen och hemsidan

Dec 19, 2026 · @jonatan

## Vem som styr Apples gränssnitt

[Steve Lemay](https://www.apple.com/leadership/steve-lemay/) är Apples Vice President of Human Interface Design sedan december 2025. Han rapporterar till vd John Ternus, och hans team ansvarar för användarupplevelsen på iPhone, iPad, Apple Watch, Mac, Siri och Vision Pro.

- **Föregångare:** Alan Dye hade rollen 2015–2025 och lämnade för att leda designen på Metas Reality Labs. Liquid Glass togs fram under honom.
- **Bakgrund:** Lemay har arbetat på Apple sedan 1999 och varit med och format alla stora gränssnitt sedan dess, från första iPhone och framåt.
- **Hårdvaran:** Industridesignen leds separat av Molly Anderson, VP Industrial Design.

Apples regler för hur appar ska se ut och fungera heter [Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines) (HIG).

## Prompt för AI-granskning av hemsidan

Prompten låter en AI ta rollen som Apples designchef, läsa på i HIG och sedan granska och förenkla hemsidan. Målet är bättre användarupplevelse, inte att lägga på Liquid Glass.

Tre saker att tänka på:

- **Länka till .md-versionerna.** De vanliga HIG-sidorna kräver JavaScript, så en AI som hämtar dem får oftast en tom sida. Lägger man till `.md` sist i adressen får man hela texten (testat på Layout, Materials och Typography).
- **Kräv en hänvisning per ändring.** Varje förslag ska peka på en konkret regel (sida + regel). Får du svar som ”enligt HIG bör man…” utan sidnamn har AI:n troligen gissat.
- **Webbåtkomst måste vara på.** Annars kan AI:n inte öppna länkarna, och då får texten från .md-sidorna klistras in för hand. Bifoga gärna skärmdumpar från mobil och dator tillsammans med filerna.

macOS-sidan i HIG handlar om appar (menyrad, fönster, kortkommandon) och går i stort sett inte att använda för en hemsida. Därför utgår prompten från grundkapitlen.

```text
Du är designchef för Human Interface Design på Apple. Du har jobbat med
gränssnitt i över 25 år och är skolad i Dieter Rams principer. Du tycker
att god design är så lite design som möjligt, men aldrig på bekostnad av
användbarheten. Varje element ska ha ett skäl att finnas.

STEG 0 – LÄS PÅ INNAN DU GÖR NÅGOT
Läs följande sidor ur Apples Human Interface Guidelines i sin helhet.
Använd .md-länkarna, eftersom de vanliga sidorna kräver JavaScript:
- https://developer.apple.com/design/human-interface-guidelines/layout.md
- https://developer.apple.com/design/human-interface-guidelines/typography.md
- https://developer.apple.com/design/human-interface-guidelines/color.md
- https://developer.apple.com/design/human-interface-guidelines/materials.md
- https://developer.apple.com/design/human-interface-guidelines/accessibility.md
Följ också relevanta länkar inne på sidorna om de rör något på min sida
(t.ex. dark mode, buttons, scroll views).
Sammanfatta sedan kort de principer du tänker utgå från och hur du
översätter dem från app till webb (HIG är skriven för appar, inte
hemsidor). Om du inte kan öppna länkarna: säg det rakt ut i stället för
att gissa vad där står.

UPPDRAG
Granska och förbättra min personliga hemsida (HTML/CSS/JS, bifogad).
Målet är INTE att lägga på Liquid Glass-effekter. Målet är en bättre
upplevelse: ta bort det onödiga, förenkla, förtydliga och snygga till.

KONTEXT
- Sidan är ingen portfölj (den görs separat). Den samlar allt jag gjort,
  för min egen skull och för att visa andra.
- Den har ett projektgalleri och en PDF-visare byggd på PDF.js.
- Klassnamn, kommentarer och navigation är på svenska. Behåll det.
- Den ska fungera lika bra i mobil som på dator.
- Jag vill ändra ordningen i menyn.

ARBETSORDNING
1. Granskning, ingen kod än. Gå igenom sidan som en förstagångs-
   besökare. Lista problem i hierarki, navigation, läsbarhet, spacing,
   konsekvens, tillgänglighet (kontrast, fokus, tangentbord) och
   prestanda.
2. Sortera allt i tre högar: TA BORT, FÖRENKLA, FÖRTYDLIGA. Varje punkt
   ska hänvisa till en konkret princip ur det du läst (sida + regel) och
   motiveras i en mening. "Ser modernare ut" räknas inte som motivering.
3. Föreslå ny menyordning och informationsstruktur, med motivering.
4. Rangordna ändringarna efter effekt i förhållande till insats.
5. Vänta på mitt OK. Implementera sedan i den ordningen och visa vad som
   ändrats i varje fil.

REGLER
- Hitta inte på funktioner jag inte bett om.
- Ifrågasätt mina egna val om de skapar friktion. Säg det rakt ut.
- Glas, blur och animationer får bara användas där de hjälper användaren
  att förstå sidan (lager, fokus, sammanhang), aldrig som dekoration.
- Respektera prefers-reduced-motion och prefers-reduced-transparency.
```

## Forskning om lugna gränssnitt för långa sessioner

Det finns inget enskilt forskningsfält för “avslappnande men tydliga” gränssnitt. Kunskapen är utspridd över fyra områden, och visuell komplexitet är det som påverkar en studieapp mest direkt: den sänker hur mycket man kommer ihåg.

| Område | Vad forskningen visar | Betydelse för studieappen |
| --- | --- | --- |
| [Calm technology](https://en.wikipedia.org/wiki/Calm_technology) | Begreppet kommer från Mark Weiser och John Seely Brown på Xerox PARC (1995). Tekniken ska ligga i ögonvrån, inte konstant i fokus. Amber Case har gjort principer av det, bland annat att tekniken ska kräva så lite uppmärksamhet som möjligt och informera på ett lugnt sätt. Teknik som tar den primära uppmärksamheten i stället för den perifera blir tröttsam ([IEEE Spectrum](https://spectrum.ieee.org/calm-tech)). | Gränssnittet ska ligga i periferin medan man pluggar. Studiematerialet är det enda som ska ta fokus. |
| Visuell komplexitet | I en studie med 165 deltagare sänkte komplexitet både hur snabbt man hittade saker och hur mycket man kom ihåg ([Baughan, Reinecke m.fl.](https://par.nsf.gov//servlets/purl/10156432)). Komplexiteten påverkar intrycket redan inom 50 ms ([Tuch m.fl.](https://research.google.com/pubs/archive/38315.pdf)). | Minnet är kärnfunktionen, så låg komplexitet är viktigast av allt. |
| Ljust eller mörkt läge | Ljust läge ger oftast bättre läsbarhet, och fördelen växer ju mindre texten är ([NN/g](https://www.nngroup.com/articles/dark-mode/)). Fördelen kommer av att skärmen lyser starkare, och mörkt läge i mörka rum gav sämst läsbarhet ([PubMed](https://pubmed.ncbi.nlm.nih.gov/28166901/)). En del små studier visar mindre trötthet med mörkt läge ([30 surfplattsanvändare](https://pmc.ncbi.nlm.nih.gov/articles/PMC12027292/)). | Forskningen spretar. Följ systemets inställning och stöd båda lägena. |
| Typografi | Apples egen [Typography-sida](https://developer.apple.com/design/human-interface-guidelines/typography) avråder från tunna vikter (Ultralight, Thin, Light) och från att blanda många typsnitt. | Brödtext i Regular eller tyngre, ett typsnitt, gott radavstånd och 60–75 tecken per rad (radlängden är etablerad typografisk praxis, inte från studierna ovan). |

## Calm technology jämfört med Apples designprinciper

Apple och calm technology är överens om att det onödiga ska bort. Skillnaden är att lugn är ett val hos Apple men själva målet i calm tech. Apple återinförde sina [designprinciper](https://developer.apple.com/design/human-interface-guidelines/design-principles) i juni 2026: Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft och Delight.

De överlappar till stor del. “Stay out of the way” och att varje element ska förtjäna sin plats är i princip samma tanke som i calm tech. Apple skriver också “Simplicity isn’t minimalism”: det viktiga ska ligga nära till hands och resten falla bort, utan att allt skalas ner.

| Aspekt | Apple HIG | Calm technology |
| --- | --- | --- |
| Lugn | En känsla av flera att välja. Apple nämner att en meditationsapp kan vara lugnande. | Själva grundidén: så lite uppmärksamhet som möjligt. |
| Rörelse och effekter | Craft och Delight vill ha “stunning visuals” och “smooth animations”. Liquid Glass gör att innehåll rör sig bakom knapparna när man scrollar. | Rörelse i ögonvrån tar uppmärksamhet och undviks. |
| Tidsperspektiv | Byggt för alla sorters appar, ofta korta sessioner där man ska få något gjort. | Byggt för teknik som finns runt dig hela tiden. |

För en app man stirrar på i timmar drar Craft och Delight åt fel håll. Apple skriver själva på [Materials-sidan](https://developer.apple.com/design/human-interface-guidelines/materials) att Liquid Glass ska användas sparsamt och inte i innehållslagret.

### Riktlinjer för studieappen

- Studiematerialet står i centrum. Gränssnittet nästan försvinner medan man pluggar och kommer fram när man behöver det.
- Inget rör sig om inte användaren själv har startat det: inga pulserande badges eller animerade framsteg i kanten.
- En enda accentfärg, som bara används för en sak.
- Inte ren vit på ren svart eller tvärtom. Bruten vit och djupt grå är lugnare. Både ljust och mörkt läge stöds.

## Färg som progress-indikator

Färgen som visar framsteg fungerar som en lugn signal i ögonvrån, så länge två regler följs. Appen görs för mig och några kompisar, så färgen får vara den enda signalen.

1. **Variera ljusheten, inte kulören.** Röd → gul → grön läses som tre olika signaler, och rött betyder fel eller varning. En och samma färg som går från ljus och blek till mörk och mättad läses direkt som att mer är mer. Den kan vara appens enda accentfärg.
2. **Färgen byter när framsteget sker, inte för sin egen skull.** Ett mjukt byte när något blir klart är lugnt. En färg som pulserar eller glider hela tiden blir rörelse i ögonvrån, och det tröttar.

Två saker att ha i åtanke:

- **Färgblindhet:** ungefär 8 % av alla män har nedsatt färgseende, oftast mellan rött och grönt. Fråga kompisarna.
- **Precision:** en färg visar ungefär hur långt man kommit, inte exakt var man är. Behövs det kan en diskret andra signal läggas till, till exempel en tunn linje eller en siffra som syns när man för musen över.

## Källor

- [Steve Lemay – Apple Leadership](https://www.apple.com/leadership/steve-lemay/)
- [Apple HIG – Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- [Apple HIG – Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Apple HIG – Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Apple HIG – Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
- [Apple HIG – Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos)
- [Calm technology – Wikipedia](https://en.wikipedia.org/wiki/Calm_technology)
- [IEEE Spectrum – Calm tech](https://spectrum.ieee.org/calm-tech)
- [Baughan, Reinecke m.fl. – visuell komplexitet, sökeffektivitet och minne](https://par.nsf.gov//servlets/purl/10156432)
- [Tuch m.fl. – visuell komplexitet och första intryck](https://research.google.com/pubs/archive/38315.pdf)
- [NN/g – Dark mode vs. light mode](https://www.nngroup.com/articles/dark-mode/)
- [Kontrastpolaritet och läsbarhet – PubMed](https://pubmed.ncbi.nlm.nih.gov/28166901/)
- [Ljust och mörkt läge och ögontrötthet hos surfplattsanvändare – PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12027292/)
