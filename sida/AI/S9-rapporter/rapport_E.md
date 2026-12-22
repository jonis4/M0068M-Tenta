# Grupp E (PS3b, PS4, PS5): rapport

Figurer: 11 av 11 (fig_E.py). GeoGebra: 20 av 20 uppgifter (ggb_E.js), 0 misslyckade definitioner, inga utelämnade.

## Kontrollerat
- Figurerna sedda i kontaktark, ljust och mörkt, mot PDF-sidorna (90 dpi).
- GeoGebra: alla 20 sedda i skärmbild.

## Avvikelser och val
- PS3b u6 (skålen): originalets figur är inte skalenlig (öppningen ca 1,4 gånger botten). Min följer olikheterna (kvot 1,12), med z ritad dubbelt så hög för att skålen ska synas.
- PS3b u3 (konen): ritad med samma skala på alla axlar, alltså lägre än originalets.
- PS3b u5 i GeoGebra: kroppen och kurvan C, som i uppgiftens figur (C:s parametrisering är uträknad).
- PS4 u2: A och B är skjutreglage som börjar på 1. Fältet beror på z fast texten skriver F(x, y).
- PS4 u1 (fem fält), PS5 u1 (tre), PS5 u2 (två): (a) visas, övriga slås på i algebrafönstret.
- PS5 u4: s begränsad till 2. PS5 u8: ytan Y är med (uppgiftens kommentar C = ∂Y).

## FEL ATT RÄTTA I DET SOM REDAN LIGGER I REPOT
- kommandon.js, M0068M_2026-10-20_u5: det plana fältet F döljs med SetVisibleInView(F, -1, false). Då går det INTE att slå på med cirkeln i algebrafönstret (provat med musklick).
  Rätta till "SetLayer(F, 1)", "HideLayer(1)" i stället (provat: cirkeln slår på och av). Raderna för F_1, F_2, F_n kan stå kvar.

## Ihopslagning
ggb_E.js är en IIFE med egna hjälpare och kan läggas sist i kommandon.js som den är (använder falt2d, falt3d, skiva, vy3).
