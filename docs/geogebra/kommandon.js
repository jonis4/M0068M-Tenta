// GeoGebra per uppgift (S9, AI/S9-plan.md). Knappen Öppna i GeoGebra öppnar geogebra.html?u=<uppgift> i en ny flik:
// vanliga GeoGebra med det som står i uppgiften inritat, inget annat (Jonatan 2026-12-20: "det ska va precis det
// verktyget GeoGebra är"). Inga ledtrådar och ingen spärr mot svaret ("det är redan fusk att öppna GeoGebra").
// Databasen ändras inte; varje rad är skriven ur uppgiftstexten och kontrollerad.
//   app       "3d" (3D-räknaren) eller "graphing" (2D)
//   dolda     hjälpobjekt som ritas men inte listas i algebrafönstret
//   kommandon GeoGebra-kommandon i ordning, som i inmatningsfältet
// Att tänka på (fas 0):
//   - i är den imaginära enheten: använd inte i (eller e, x, y, z) som variabel.
//   - UnitVector och Segment fungerar inte i 2D-räknaren: normera för hand, rita sträckor som Curve.
//   - En olikhet ritar hela randkurvorna: rita ränderna för sig och sätt olikhetens linjetjocklek till 0.
//   - Avsluta med ZoomIn och SetAxesRatio(1, 1[, 1]), annars blir cirklar ellipser.
// Uppgifter som saknas här har ingen GeoGebra-knapp.
window.GEOGEBRA = {
  // Thomas 29 maj 2026 u3: ytan Y, kurvan γ (uppgiften: alla t; här −1,5 ≤ t ≤ 1,5), punkten (2, 0, 4).
  "M0068M_2026-05-29_u3": {
    app: "3d",
    kommandon: [
      "Y: z = x^2 + 4y^2",
      "γ = Curve(2t cos(π t), t sin(π t), 4t^2, t, -1.5, 1.5)",
      "P = (2, 0, 4)",
      "ZoomIn(-3, -3, 0, 3, 3, 10)",
      "SetAxesRatio(1, 1, 1)",
    ],
  },
  // Seminarium PS3a u6: området D: 1 ≤ x² + y² ≤ 4, y ≥ 0 (ränderna ritade för sig).
  "M0068M_seminarie_PS3a_u6": {
    app: "graphing",
    dolda: ["k_1", "k_2", "s_1", "s_2"],
    kommandon: [
      "D: x^2 + y^2 >= 1 && x^2 + y^2 <= 4 && y >= 0",
      "SetLineThickness(D, 0)",
      "k_1 = Curve(2cos(t), 2sin(t), t, 0, π)",
      "k_2 = Curve(cos(t), sin(t), t, 0, π)",
      "s_1 = Curve(t, 0, t, 1, 2)",
      "s_2 = Curve(t, 0, t, -2, -1)",
      "ShowLabel(D, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(s_1, false)", "ShowLabel(s_2, false)",
      "ZoomIn(-3, -1, 3, 3)",
      "SetAxesRatio(1, 1)",
    ],
  },
  // Thomas 27 aug 2026 u5: vektorfältet F (pilar med samma längd) och bågen γ: x² + y² = 4, y ≤ 0, moturs
  // (från (−2, 0) via (0, −2) till (2, 0)); pilen R visar riktningen.
  "M0068M_2026-08-27_u5": {
    app: "graphing",
    dolda: ["P", "Q", "N", "F"],
    kommandon: [
      "P(x, y) = sin(y) + 2x y + y^2",
      "Q(x, y) = x cos(y) + x^2 + 2y^2",
      "N(x, y) = sqrt(P(x, y)^2 + Q(x, y)^2)",
      "F = Sequence(Sequence(Vector((u, v), (u + 0.35 P(u, v) / N(u, v), v + 0.35 Q(u, v) / N(u, v))), u, -3, 3, 0.5), v, -3, 3, 0.5)",
      "γ = Curve(2cos(t), 2sin(t), t, π, 2π)",
      "R = Vector(γ(1.5π), γ(1.5π) + (0.4, 0))",
      "ShowLabel(F, false)", "ShowLabel(R, false)",
      "ZoomIn(-3.3, -3.3, 3.3, 3.3)",
      "SetAxesRatio(1, 1)",
    ],
  },
};
