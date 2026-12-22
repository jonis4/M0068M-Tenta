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
// Vektorfält som pilar med samma längd (bara riktningen visas). delar = komponenterna, som GeoGebra-uttryck i x, y(, z).
const falt2d = (namn, p, q, a, b, steg, l) => [
  `${namn}_1(x, y) = ${p}`, `${namn}_2(x, y) = ${q}`, `${namn}_n(x, y) = sqrt(${namn}_1(x, y)^2 + ${namn}_2(x, y)^2)`,
  `${namn} = Sequence(Sequence(Vector((u, v), (u + ${l} ${namn}_1(u, v) / ${namn}_n(u, v), v + ${l} ${namn}_2(u, v) / ${namn}_n(u, v))), u, ${a}, ${b}, ${steg}), v, ${a}, ${b}, ${steg})`,
  `ShowLabel(${namn}, false)`,
];
const falt3d = (namn, p, q, r, xy, z, l) => {
  const d = (k) => `${namn}_${k}(u, v, w) / ${namn}_n(u, v, w)`;
  return [
    `${namn}_1(x, y, z) = ${p}`, `${namn}_2(x, y, z) = ${q}`, `${namn}_3(x, y, z) = ${r}`,
    `${namn}_n(x, y, z) = sqrt(${namn}_1(x, y, z)^2 + ${namn}_2(x, y, z)^2 + ${namn}_3(x, y, z)^2)`,
    `${namn} = Sequence(Sequence(Sequence(Vector((u, v, w), (u + ${l} ${d(1)}, v + ${l} ${d(2)}, w + ${l} ${d(3)})), u, ${xy[0]}, ${xy[1]}, ${xy[2]}), v, ${xy[0]}, ${xy[1]}, ${xy[2]}), w, ${z[0]}, ${z[1]}, ${z[2]})`,
    `ShowLabel(${namn}, false)`,
  ];
};
const doljFalt = (namn, dim) => Array.from({ length: dim }, (_, i) => `${namn}_${i + 1}`).concat(`${namn}_n`, namn);
// Cirkelskiva/sektor i planet z = h (3D-räknaren fyller inte olikheter).
const skiva = (namn, r, h, t0 = "0", t1 = "2π") => `${namn} = Surface(u cos(v), u sin(v), ${h}, u, 0, ${r}, v, ${t0}, ${t1})`;
const vy3 = (a, b) => [`ZoomIn(${a}, ${b})`, "SetAxesRatio(1, 1, 1)"];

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
  // Tenta 29 maj u1: f och området K.
  "M0068M_2026-05-29_u1": { app: "3d", kommandon: [
    "f(x, y) = 2x^2 - x + 8y^2", "K = Surface(2u cos(v), u sin(v), 0, u, 0, 1, v, -π / 2, π / 2)", "ZoomIn(-3, -3, -1, 3, 3, 9)" ] },
  // Tenta 29 maj u2: f och punkten (1, −1).
  "M0068M_2026-05-29_u2": { app: "3d", kommandon: [
    "f(x, y) = 3x^2 + 3x y + y^2 + y^3", "P = (1, -1, 0)", "ZoomIn(-4, -4, -4, 4, 4, 8)" ] },
  // Tenta 29 maj u4: D: klotkalotten ovanför z = 2 (randytorna).
  "M0068M_2026-05-29_u4": { app: "3d", kommandon: [
    "K = Surface(sqrt(13) cos(v) cos(u), sqrt(13) cos(v) sin(u), sqrt(13) sin(v), u, 0, 2π, v, asin(2 / sqrt(13)), π / 2)",
    skiva("L", 3, 2), ...vy3("-5, -5, -1", "5, 5, 6") ] },
  // Tenta 29 maj u5: fältet och sektorn D med randen γ moturs.
  "M0068M_2026-05-29_u5": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "R_1", "R_2", "R_3", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "-y^3", "2x^3 + 2x + cos(y)", -1.4, 1.4, 0.2, 0.14),
    "D: x^2 + y^2 <= 1 && y >= 0 && y <= x", "SetLineThickness(D, 0)",
    "k_1 = Curve(t, 0, t, 0, 1)", "k_2 = Curve(cos(t), sin(t), t, 0, π / 4)", "k_3 = Curve(t, t, t, 0, 1 / sqrt(2))",
    "R_1 = Vector((0.45, 0), (0.65, 0))", "R_2 = Vector((cos(0.3), sin(0.3)), (cos(0.5), sin(0.5)))", "R_3 = Vector((0.45, 0.45), (0.3, 0.3))",
    "ShowLabel(D, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)",
    "ShowLabel(R_1, false)", "ShowLabel(R_2, false)", "ShowLabel(R_3, false)",
    "ZoomIn(-1.5, -1.5, 1.5, 1.5)", "SetAxesRatio(1, 1)" ] },
  // Tenta 29 maj u6: konytan Y och fältet F.
  "M0068M_2026-05-29_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), u, u, 0, 1, v, 0, 2π)",
    ...falt3d("F", "exp(y + z)", "4 exp(x z)", "z^2 + 2", [-1, 1, 0.5], [0, 1, 0.5], 0.25), ...vy3("-2, -2, -0.5", "2, 2, 2") ] },
  // Tenta 27 aug u1: de två ytorna.
  "M0068M_2026-08-27_u1": { app: "3d", kommandon: [
    "Y_1: z = 18 - 2x^2 - 5y^2", "Y_2: z = 2 + 2x^2 - y^2", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 5)" ] },
  // Tenta 27 aug u2: f och halvskivan K.
  "M0068M_2026-08-27_u2": { app: "3d", kommandon: [
    "f(x, y) = (x^2 + y^2)^2 + 32y", skiva("K", 3, 0, "π", "2π"), "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 20)" ] },
  // Tenta 27 aug u3: (a) området Ω, (b) kroppen D (kon och lock).
  "M0068M_2026-08-27_u3": { app: "3d", kommandon: [
    "Ω = Surface(u, 1 + v (4 / u - 1), 0, u, 1, 4, v, 0, 1)",
    "K = Surface(u cos(v), u sin(v), 2u, u, 0, 2, v, 0, 2π)", skiva("L", 2, 4), ...vy3("-3, -3, -1", "5, 5, 5") ] },
  // Tenta 27 aug u4: golvet, punkten P och Q och riktningen PQ.
  "M0068M_2026-08-27_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "k_4"], kommandon: [
    "golv: x >= 0 && x <= 6 && y >= 0 && y <= 5", "SetLineThickness(golv, 0)",
    "k_1 = Curve(t, 0, t, 0, 6)", "k_2 = Curve(6, t, t, 0, 5)", "k_3 = Curve(t, 5, t, 0, 6)", "k_4 = Curve(0, t, t, 0, 5)",
    "P = (4, 3)", "Q = (5, 5)", "v = Vector(P, Q)",
    "ShowLabel(golv, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)", "ShowLabel(k_4, false)",
    "ZoomIn(-1, -1, 7, 6)", "SetAxesRatio(1, 1)" ] },
  // Tenta 27 aug u6: helikoiden Y och fältet F.
  "M0068M_2026-08-27_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), v, u, 0, 2, v, 0, π)",
    ...falt3d("F", "z", "x", "x y", [-2, 2, 1], [0, 3, 1], 0.45), ...vy3("-3, -3, -0.5", "3, 3, 4") ] },
  // Tenta 20 okt u1: f och triangeln K.
  "M0068M_2026-10-20_u1": { app: "3d", kommandon: [
    "f(x, y) = x^2 (1 - y) + y^2", "K = Polygon((0, 0, 0), (2, 0, 0), (2, 2, 0))", "ZoomIn(-1, -1, -5, 3, 3, 5)" ] },
  // Tenta 20 okt u2: f och punkten (0, 1).
  "M0068M_2026-10-20_u2": { app: "3d", kommandon: [
    "f(x, y) = (4 - x^2 - y^2) exp(x + y)", "P = (0, 1, 0)", "ZoomIn(-3, -3, -5, 3, 3, 15)" ] },
  // Tenta 20 okt u3: (a) området mellan y = 2x och y = x², (b) kroppen D (paraboloid och lock).
  "M0068M_2026-10-20_u3": { app: "3d", kommandon: [
    "A = Surface(u, u^2 + v (2u - u^2), 0, u, 0, 2, v, 0, 1)",
    "K = Surface(u cos(v), u sin(v), u^2, u, 0, 1, v, 0, 2π)", skiva("L", 1, 1), ...vy3("-2, -2, -0.5", "3, 5, 2") ] },
  // Tenta 20 okt u4: halvsfären Y och fältet F.
  "M0068M_2026-10-20_u4": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(2 cos(v) cos(u), 2 cos(v) sin(u), 2 sin(v), u, 0, 2π, v, 0, π / 2)",
    ...falt3d("F", "x z", "y z - y", "z + 1", [-2, 2, 1], [0, 2, 1], 0.45), ...vy3("-3, -3, -0.5", "3, 3, 3.5") ] },
  // Tenta 20 okt u5: (b) rymdfältet G och (c) sträckan. (a) Det plana fältet F ligger dolt: slå på det i algebrafönstret.
  "M0068M_2026-10-20_u5": { app: "3d", dolda: ["F_1", "F_2", "F_n", "G_1", "G_2", "G_3", "G_n"], kommandon: [
    ...falt2d("F", "x sin(y) + y", "x^2 + cos(y^3)", -3, 3, 1, 0.6), "SetLayer(F, 1)", "HideLayer(1)", "SetVisibleInView(F_1, -1, false)", "SetVisibleInView(F_2, -1, false)", "SetVisibleInView(F_n, -1, false)",
    ...falt3d("G", "z cos(x z)", "2y", "x cos(x z)", [-2, 2, 1], [1, 5, 1], 0.45),
    "A = (1, -1, 3)", "B = (0, 2, 4)", "s = Segment(A, B)", ...vy3("-3, -3, -0.5", "3, 3, 6") ] },
  // Tenta 20 okt u6: fältet ur integranden. Kurvan γ är godtycklig och ritas inte.
  "M0068M_2026-10-20_u6": { app: "graphing", dolda: doljFalt("F", 2), kommandon: [
    ...falt2d("F", "x^3 cos(x) + x^2 y", "4x - x y^2", -4, 4, 0.5, 0.35), "ZoomIn(-4.5, -4.5, 4.5, 4.5)", "SetAxesRatio(1, 1)" ] },
};

// M0055M 2024 (S9)
// M0055M 2024 (S9, grupp A).
(function () {
  // Hjälpare: sträcka, plant område utan egen kant (2D), tyst etikett.
  const tyst = (...n) => n.map((k) => `ShowLabel(${k}, false)`);
  const str = (n, a, b) => `${n} = Curve(${a[0]} + t (${b[0] - a[0]}), ${a[1]} + t (${b[1] - a[1]}), t, 0, 1)`;
  const omr = (n, o) => [`${n}: ${o}`, `SetLineThickness(${n}, 0)`, `ShowLabel(${n}, false)`];
  const zoom2 = (a, b) => [`ZoomIn(${a}, ${b})`, "SetAxesRatio(1, 1)"];
  const zkomp = (r, k) => [`ZoomIn(-${r}, -${r}, -${r}, ${r}, ${r}, ${r})`, `SetAxesRatio(1, 1, ${k})`];
  // Kroppen x^2 <= y <= 1, 0 <= z <= 1 - y (randytorna).
  const kroppParabel = () => [
    "B = Surface(u, u^2 + v (1 - u^2), 0, u, -1, 1, v, 0, 1)",
    "T = Surface(u, u^2 + v (1 - u^2), (1 - v) (1 - u^2), u, -1, 1, v, 0, 1)",
    "S = Surface(u, u^2, v (1 - u^2), u, -1, 1, v, 0, 1)",
    "ZoomIn(-2, -1, -0.5, 2, 2, 2)", "SetAxesRatio(1, 1, 1)",
  ];
  // Linsen mellan sfärerna med centrum i origo och (0, 0, 1): två kalotter.
  const lins = () => [
    "U_1 = Surface(cos(v) cos(u), cos(v) sin(u), sin(v), u, 0, 2π, v, π / 6, π / 2)",
    "U_2 = Surface(cos(v) cos(u), cos(v) sin(u), 1 - sin(v), u, 0, 2π, v, π / 6, π / 2)",
  ];

  Object.assign(window.GEOGEBRA, {
    // Tenta 9 jan 2024 u2: ellipsen E, punkten (3, 1) och f som yta.
    "M0055M_2024-01-09_u2": { app: "3d", kommandon: [
      "E = Curve(sqrt(5) (cos(t) + sin(t)), sqrt(5) sin(t), 0, t, 0, 2π)", "P = (3, 1, 0)", "f(x, y) = 2x - y",
      "ZoomIn(-5, -5, -5, 5, 5, 5)", "SetAxesRatio(1, 1, 2)" ] },
    // u3: f.
    "M0055M_2024-01-09_u3": { app: "3d", kommandon: [ "f(x, y) = x y exp(-x - y)", "ZoomIn(-1, -1, -1, 4, 4, 1)", "SetAxesRatio(1, 1, 0.2)" ] },
    // u4: triangeln T.
    "M0055M_2024-01-09_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
      ...omr("T", "y >= 1 - x && y <= x / 2 + 1 && y >= 2x - 2"),
      str("k_1", [1, 0], [2, 2]), str("k_2", [2, 2], [0, 1]), str("k_3", [0, 1], [1, 0]), ...tyst("k_1", "k_2", "k_3"),
      "A = (1, 0)", "B = (2, 2)", "C = (0, 1)", ...zoom2("-1, -0.7", "3.3, 2.7") ] },
    // u5: området U (tetraedern).
    "M0055M_2024-01-09_u5": { app: "3d", kommandon: [
      "S_1 = Polygon((0, 0, 0), (0, 0, 1), (1, 0, 1))", "S_2 = Polygon((0, 0, 0), (0, 0, 1), (0, 1, 1))",
      "S_3 = Polygon((0, 0, 0), (1, 0, 1), (0, 1, 1))", "S_4 = Polygon((0, 0, 1), (1, 0, 1), (0, 1, 1))",
      "ZoomIn(-0.5, -0.5, -0.3, 1.5, 1.5, 1.5)", "SetAxesRatio(1, 1, 1)" ] },
    // u6: fältet F och kurvan C från t = 0, (1, 2), till t = 1, (3, 1).
    "M0055M_2024-01-09_u6": { app: "graphing", dolda: doljFalt("F", 2), kommandon: [
      ...falt2d("F", "3x^2 + y^2", "2x y", -0.5, 3.5, 0.25, 0.18),
      "C = Curve(3t (2t - 1) + (t - 1)^2, t (2t - 1) + 2(t - 1)^2, t, 0, 1)",
      ...zoom2("-0.8, -0.8", "3.8, 2.8") ] },
    // u7: ytan Y och fältet F.
    "M0055M_2024-01-09_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      "Y = Surface(u cos(v), u sin(v), 9 - u^2, u, 0, 3, v, 0, 2π)",
      ...falt3d("F", "z y^3", "x y", "y^2 + 2z", [-3, 3, 1.5], [0, 9, 3], 0.9),
      "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 2)" ] },
    // Tenta 14 mars 2024 u1: ellipsoiden och planet.
    "M0055M_2024-03-14_u1": { app: "3d", kommandon: [
      "E: x^2 + 9y^2 + 4z^2 = 17", "p: x - 8z = 0", "ZoomIn(-5, -5, -4, 5, 5, 4)", "SetAxesRatio(1, 1, 1)" ] },
    // u2: f.
    "M0055M_2024-03-14_u2": { app: "3d", kommandon: [ "f(x, y) = x + y + 4 / (x y^2)", ...zkomp(5, 4) ] },
    // u3: f och triangeln T.
    "M0055M_2024-03-14_u3": { app: "3d", kommandon: [
      "f(x, y) = x y - x - 3y", "T = Polygon((0, 0, 0), (5, 0, 0), (0, 5, 0))",
      "ZoomIn(-6, -6, -6, 6, 6, 6)", "SetAxesRatio(1, 1, 3)" ] },
    // u4: integrationsområdet, 1/2 <= x <= 1, 1 <= y <= 1/x.
    "M0055M_2024-03-14_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
      ...omr("D", "x >= 1 / 2 && x <= 1 && y >= 1 && y <= 1 / x"),
      str("k_1", [0.5, 1], [1, 1]), str("k_2", [0.5, 1], [0.5, 2]), "k_3 = Curve(t, 1 / t, t, 0.5, 1)",
      ...tyst("k_1", "k_2", "k_3"), ...zoom2("-0.3, -0.3", "1.8, 2.4") ] },
    // u5: halvklotet H med radien a (skjutreglage).
    "M0055M_2024-03-14_u5": { app: "3d", kommandon: [
      "a = Slider(0.5, 4, 0.1)", "SetValue(a, 2)",
      "H = Surface(a cos(v) cos(u), a cos(v) sin(u), a sin(v), u, 0, 2π, v, 0, π / 2)",
      "B = Surface(u cos(v), u sin(v), 0, u, 0, a, v, 0, 2π)",
      "ZoomIn(-3, -3, -1, 3, 3, 3)", "SetAxesRatio(1, 1, 1)" ] },
    // u6: ellipsen C (moturs) och fältet ur integranden.
    "M0055M_2024-03-14_u6": { app: "graphing", dolda: doljFalt("F", 2), kommandon: [
      ...falt2d("F", "x y", "(x + y)^2", -2, 4, 0.4, 0.28),
      "C = Curve(1 + 2cos(t), sin(t), t, 0, 2π)", "R = Vector((1.2, 1), (0.6, 1))", "ShowLabel(R, false)",
      ...zoom2("-2.2, -2.2", "4.2, 2.2") ] },
    // u7: parameterytan Y och fältet F.
    "M0055M_2024-03-14_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      "Y = Surface(u + v, u v, u - v, u, -1, 1, v, -1, 1)",
      ...falt3d("F", "-y", "x", "z", [-2, 2, 1], [-2, 2, 1], 0.45),
      "ZoomIn(-3, -3, -3, 3, 3, 3)", "SetAxesRatio(1, 1, 1)" ] },
    // Tenta 28 maj 2024 u1: f och punkten P.
    "M0055M_2024-05-28_u1": { app: "3d", kommandon: [
      "f(x, y) = (x - y) / (x y + 2)", "P = (1, -1, 0)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 1)" ] },
    // u3: f.
    "M0055M_2024-05-28_u3": { app: "3d", kommandon: [
      "f(x, y) = 2ln(x) + ln(y) - 4x - y", "ZoomIn(-0.5, -0.5, -8, 2.5, 3, 1)", "SetAxesRatio(1, 1, 3)" ] },
    // u4: (a) och (b) trianglarna.
    "M0055M_2024-05-28_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "m_1", "m_2", "m_3"], kommandon: [
      ...omr("T_1", "x >= 0 && y >= 0 && x + y <= 1"), ...omr("T_2", "y >= x / 4 && y <= 3x / 2 && x + y <= 5"),
      str("k_1", [0, 0], [1, 0]), str("k_2", [1, 0], [0, 1]), str("k_3", [0, 1], [0, 0]),
      str("m_1", [0, 0], [4, 1]), str("m_2", [4, 1], [2, 3]), str("m_3", [2, 3], [0, 0]),
      ...tyst("k_1", "k_2", "k_3", "m_1", "m_2", "m_3"),
      "O = (0, 0)", "A_1 = (1, 0)", "B_1 = (0, 1)", "A_2 = (4, 1)", "B_2 = (2, 3)",
      ...zoom2("-1, -0.8", "5, 3.8") ] },
    // u5: de två sfärerna, området U och skärningskurvan C.
    "M0055M_2024-05-28_u5": { app: "3d", kommandon: [
      "S_1: x^2 + y^2 + (z - 1)^2 = 1", "S_2: x^2 + y^2 + z^2 = 1", "C = Curve(sqrt(3) / 2 cos(t), sqrt(3) / 2 sin(t), 1 / 2, t, 0, 2π)",
      ...lins(), "ZoomIn(-2, -2, -1.3, 2, 2, 2.3)", "SetAxesRatio(1, 1, 1)" ] },
    // u6: fältet F och sträckan från (1, 0, 0) till (1, 1, 1).
    "M0055M_2024-05-28_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      ...falt3d("F", "exp(y + 2z)", "exp(y + 2z) x", "exp(y + 2z) 2x", [-1, 2, 0.75], [-0.5, 1.5, 0.5], 0.3),
      "A = (1, 0, 0)", "B = (1, 1, 1)", "s = Segment(A, B)", "ZoomIn(-2, -2, -1, 3, 3, 2)", "SetAxesRatio(1, 1, 1)" ] },
    // u7: ytan Y (z >= x^2), ytan z = x^2 och fältet F.
    "M0055M_2024-05-28_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      "Y = Surface(u cos(v), u sin(v), 2 - u^2 cos(v)^2 - 2 u^2 sin(v)^2, u, 0, 1, v, 0, 2π)",
      "Z = Surface(u cos(v), u sin(v), u^2 cos(v)^2, u, 0, 1, v, 0, 2π)",
      ...falt3d("F", "x", "y", "2z", [-1.5, 1.5, 0.75], [0, 2.4, 0.8], 0.3),
      "ZoomIn(-2, -2, -0.5, 2, 2, 3)", "SetAxesRatio(1, 1, 1)" ] },
    // Tenta 29 aug 2024 u1: ytan Y_1 (löst för y, två blad), planet Y_2, skärningskurvan C och punkten P.
    "M0055M_2024-08-29_u1": { app: "3d", kommandon: [
      "Y_1 = Surface(u, u v + sqrt(u^2 v^2 - u v^2 + 1), v, u, -3, 3, v, -2, 2)",
      "Y_3 = Surface(u, u v - sqrt(u^2 v^2 - u v^2 + 1), v, u, -3, 3, v, -2, 2)",
      "Y_2: y = 2z", "C_1 = Curve((4t^2 - 1) / (3t^2), 2t, t, t, 0.25, 2)", "C_2 = Curve((4t^2 - 1) / (3t^2), 2t, t, t, -2, -0.25)",
      "P = (1, 2, 1)", "ZoomIn(-4, -4, -3, 4, 4, 3)", "SetAxesRatio(1, 1, 1)" ] },
    // u2: f.
    "M0055M_2024-08-29_u2": { app: "3d", kommandon: [ "f(x, y) = 2x^3 + y^2 - 6x y", "ZoomIn(-5, -5, -5, 5, 5, 5)", "SetAxesRatio(1, 1, 8)" ] },
    // u3: f och bivillkorskurvan.
    "M0055M_2024-08-29_u3": { app: "3d", kommandon: [
      "f(x, y) = x + 4y",
      "C = Curve(sqrt(44 / 7) cos(t), 3 sqrt(44 / 7) cos(t) / 2 + sqrt(11) sin(t), 0, t, 0, 2π)",
      "ZoomIn(-6, -6, -6, 6, 6, 6)", "SetAxesRatio(1, 1, 3)" ] },
    // u4: f = min{x, y} och kvadraten ur gränserna.
    "M0055M_2024-08-29_u4": { app: "3d", kommandon: [
      "f(x, y) = If(x <= y, x, y)", "Q = Polygon((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))",
      "ZoomIn(-0.5, -0.5, -0.5, 1.5, 1.5, 1.5)", "SetAxesRatio(1, 1, 1)" ] },
    // u5: området U.
    "M0055M_2024-08-29_u5": { app: "3d", kommandon: kroppParabel() },
    // u6: kurvan C från (0, 0) till (2, 0) och fältet ur integranden.
    "M0055M_2024-08-29_u6": { app: "graphing", dolda: doljFalt("F", 2), kommandon: [
      ...falt2d("F", "y - 2x exp(y - x^2)", "x^2 + exp(y - x^2)", -0.6, 2.6, 0.2, 0.14),
      "C = Curve(t, 2t - t^2, t, 0, 2)", "R = Vector((0.9, 1), (1.1, 1))", "ShowLabel(R, false)",
      ...zoom2("-0.8, -0.6", "2.8, 1.8") ] },
    // u7: tetraedern T (Y är den sneda sidan) och fältet F.
    "M0055M_2024-08-29_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      "Y = Polygon((1, 0, 0), (0, 2, 0), (0, 0, 2))", "S_1 = Polygon((0, 0, 0), (1, 0, 0), (0, 2, 0))",
      "S_2 = Polygon((0, 0, 0), (1, 0, 0), (0, 0, 2))", "S_3 = Polygon((0, 0, 0), (0, 2, 0), (0, 0, 2))",
      ...falt3d("F", "z", "y - z", "x", [-0.5, 2, 0.8], [0, 2.4, 0.8], 0.3),
      "ZoomIn(-1, -1, -0.5, 3, 3, 3)", "SetAxesRatio(1, 1, 1)" ] },
    // Tenta 23 okt 2024 u1: ytan (löst för z) och punkten P.
    "M0055M_2024-10-23_u1": { app: "3d", kommandon: [
      "Y = Surface(u, v, exp((u - v - u ln(v)) / v), u, -1, 5, v, 0.5, 4)", "P = (2, 1, exp(1))",
      "ZoomIn(-2, -1, -1, 5, 5, 6)", "SetAxesRatio(1, 1, 1)" ] },
    // u2: f och punkten P.
    "M0055M_2024-10-23_u2": { app: "3d", kommandon: [
      "f(x, y) = sqrt(2x + 3y)", "P = (-1, 2, 0)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 1)" ] },
    // u3: f, punkterna (3, 4) och (−3, −4) och området D.
    "M0055M_2024-10-23_u3": { app: "3d", kommandon: [
      "f(x, y) = (3x + 4y) / (x^2 + y^2 + 25)", "P = (3, 4, 0)", "Q = (-3, -4, 0)", skiva("D", 10, 0),
      "ZoomIn(-12, -12, -12, 12, 12, 12)", "SetAxesRatio(1, 1, 0.1)" ] },
    // u4: cirkelskivan D.
    "M0055M_2024-10-23_u4": { app: "graphing", kommandon: [ "D: x^2 + y^2 <= 1", ...zoom2("-1.6, -1.4", "1.6, 1.4") ] },
    // u5: området U.
    "M0055M_2024-10-23_u5": { app: "3d", kommandon: kroppParabel() },
    // u6: kurvan C och fältet ur integranden (definierat för positiva x, y, z).
    "M0055M_2024-10-23_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      "F_1(x, y, z) = ln(z) - ln(y)", "F_2(x, y, z) = (ln(z) - ln(x)) / sqrt(x)", "F_3(x, y, z) = (ln(y) - ln(x)) / x",
      "F_n(x, y, z) = sqrt(F_1(x, y, z)^2 + F_2(x, y, z)^2 + F_3(x, y, z)^2)",
      "F = Sequence(Sequence(Sequence(Vector((u, v, w), (u + 1.2 F_1(u, v, w) / F_n(u, v, w), v + 1.2 F_2(u, v, w) / F_n(u, v, w), w + 1.2 F_3(u, v, w) / F_n(u, v, w))), u, 1, 5, 2), v, 1, 9, 2), w, 1, 16, 3)",
      "ShowLabel(F, false)", "C = Curve(t^2, t^3, t^4, t, 1, 2)",
      "ZoomIn(-10, -10, -10, 10, 10, 10)", "SetAxesRatio(1, 1, 2)" ] },
    // u7: området U (linsen) och fältet F.
    "M0055M_2024-10-23_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
      ...lins(),
      ...falt3d("F", "x z", "-x", "y^2", [-1.2, 1.2, 0.6], [-0.2, 1.4, 0.4], 0.25),
      "ZoomIn(-2, -2, -1, 2, 2, 2)", "SetAxesRatio(1, 1, 1)" ] },
  });
})();

// M0055M 2025 (S9)
// M0055M 2025 (grupp B).
// Sträckor/kurvor i 2D-räknaren utan etiketter, och fält med olika x- och y-intervall.
const b_utanNamn = (namn) => namn.map((n) => `ShowLabel(${n}, false)`);
const b_falt2d = (namn, p, q, xs, ys, l) => [
  `${namn}_1(x, y) = ${p}`, `${namn}_2(x, y) = ${q}`, `${namn}_n(x, y) = sqrt(${namn}_1(x, y)^2 + ${namn}_2(x, y)^2)`,
  `${namn} = Sequence(Sequence(Vector((u, v), (u + ${l} ${namn}_1(u, v) / ${namn}_n(u, v), v + ${l} ${namn}_2(u, v) / ${namn}_n(u, v))), u, ${xs[0]}, ${xs[1]}, ${xs[2]}), v, ${ys[0]}, ${ys[1]}, ${ys[2]})`,
  `ShowLabel(${namn}, false)`,
];
Object.assign(window.GEOGEBRA, {
  // 14 jan 2025 u1: kurvan C och punkten P.
  "M0055M_2025-01-14_u1": { app: "graphing", kommandon: [
    "C: 4x^2 - 3x y + y^2 = 11", "P = (2, 5)", "ZoomIn(-5, -6, 5, 7)", "SetAxesRatio(1, 1)" ] },
  // u3: f.
  "M0055M_2025-01-14_u3": { app: "3d", kommandon: [
    "f(x, y) = ln(x + y) + x^2 - y", "ZoomIn(-3, -3, -5, 3, 3, 5)" ] },
  // u4: fyrhörningen U med hörnen O, A, B, C.
  "M0055M_2025-01-14_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "k_4"], kommandon: [
    "U: y >= abs(x) && y <= 3 - 2abs(x)", "SetLineThickness(U, 0)",
    "k_1 = Curve(t, t, t, 0, 1)", "k_2 = Curve(t, 3 - 2t, t, 0, 1)", "k_3 = Curve(t, 3 + 2t, t, -1, 0)", "k_4 = Curve(t, -t, t, -1, 0)",
    "O = (0, 0)", "A = (1, 1)", "B = (0, 3)", "C = (-1, 1)",
    ...b_utanNamn(["U", "k_1", "k_2", "k_3", "k_4"]), "ZoomIn(-3, -1, 3, 4)", "SetAxesRatio(1, 1)" ] },
  // u5: de två paraboloiderna (kapade vid skärningen) och skärningskurvan C.
  "M0055M_2025-01-14_u5": { app: "3d", kommandon: [
    "Y_1 = Surface(2u cos(v), sqrt(2) u sin(v), (2u cos(v))^2 + 3 (sqrt(2) u sin(v))^2, u, 0, 1, v, 0, 2π)",
    "Y_2 = Surface(2u cos(v), sqrt(2) u sin(v), 8 - (2u cos(v))^2 - (sqrt(2) u sin(v))^2, u, 0, 1, v, 0, 2π)",
    "C = Curve(2cos(t), sqrt(2) sin(t), 4cos(t)^2 + 6sin(t)^2, t, 0, 2π)", "ZoomIn(-4, -4, -1, 4, 4, 9)", "SetAxesRatio(1, 1, 1)" ] },
  // u6: fältet F (bara y > 0) och den räta linjen från (1, 1, 1) till (5, 2, 3).
  "M0055M_2025-01-14_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    ...falt3d("F", "2x ln(y) - y z", "x^2 / y - x z", "-x y", [1, 5, 1], [1, 3, 1], 0.45),
    "A = (1, 1, 1)", "B = (5, 2, 3)", "C = Segment(A, B)", ...vy3("-1, -1, -1", "6, 6, 4") ] },
  // u7: ytan Y, hela enhetssfären och fältet c k (skjutreglage för c).
  "M0055M_2025-01-14_u7": { app: "3d", kommandon: [
    "Y = Surface(sin(u) cos(v), sin(u) sin(v), cos(u), u, 0, π / 3, v, 0, 2π)",
    "S: x^2 + y^2 + z^2 = 1", "SetFilling(S, 0.05)",
    "c = Slider(-2, 2, 0.1)", "SetValue(c, 1)",
    "F = Sequence(Sequence(Sequence(Vector((u, v, w), (u, v, w + 0.3c)), u, -1, 1, 1), v, -1, 1, 1), w, -1, 1, 1)",
    "ShowLabel(F, false)", ...vy3("-1.7, -1.7, -1.5", "1.7, 1.7, 2") ] },

  // 13 mars 2025 u2: f och punkten P.
  "M0055M_2025-03-13_u2": { app: "3d", kommandon: [
    "f(x, y) = ln(x + y) + x^2 - y", "P = (-1/2, 3/2, 0)", "ZoomIn(-3, -3, -5, 3, 3, 5)" ] },
  // u3: f = x^2 och bivillkorskurvan 17x^2 + 12xy + 8y^2 = 100 (ritad i xy-planet, parametriserad).
  "M0055M_2025-03-13_u3": { app: "3d", kommandon: [
    "f(x, y) = x^2", "C = Curve(2cos(t) + 2sin(t), sin(t) - 4cos(t), 0, t, 0, 2π)",
    "ZoomIn(-6, -6, -6, 6, 6, 6)", "SetAxesRatio(1, 1, 3)" ] },
  // u4: området U mellan 4/(x + 1) och 7 − 2x, som i figuren (−1/2 ≤ x ≤ 3).
  "M0055M_2025-03-13_u4": { app: "graphing", dolda: ["k_1", "k_2"], kommandon: [
    "U: y >= 4 / (x + 1) && y <= 7 - 2x && x >= -0.5 && x <= 3", "SetLineThickness(U, 0)",
    "k_1 = Curve(t, 4 / (t + 1), t, -0.5, 3)", "k_2 = Curve(t, 7 - 2t, t, -0.5, 3)",
    ...b_utanNamn(["U", "k_1", "k_2"]), "ZoomIn(-2, -1, 5, 10)" ] },
  // u5: kroppen U (begränsningsytorna) och tvärsnittet D(z) med skjutreglage för z (här h).
  "M0055M_2025-03-13_u5": { app: "3d", kommandon: [
    "S_1 = Polygon((1, 1, 1), (1, 1, 2), (1, 2, 3), (1, 3, 3))",
    "S_2 = Polygon((1, 1, 1), (1, 1, 2), (2, 1, 3), (3, 1, 3))",
    "S_3 = Polygon((1, 1, 1), (3, 1, 3), (3, 3, 3))",
    "S_4 = Polygon((1, 1, 1), (1, 3, 3), (3, 3, 3))",
    "S_5 = Polygon((1, 1, 2), (2, 1, 3), (1, 2, 3))",
    "S_6 = Polygon((2, 1, 3), (3, 1, 3), (3, 3, 3), (1, 3, 3), (1, 2, 3))",
    "h = Slider(1, 3, 0.05)", "SetValue(h, 2.5)",
    "D = Polygon((Max(1, h - 1), 1, h), (h, 1, h), (h, h, h), (1, h, h), (1, Max(1, h - 1), h))",
    "SetColor(D, \"Red\")", "SetFilling(D, 0.7)", ...vy3("-0.5, -0.5, -0.5", "4, 4, 4") ] },
  // u6: triangeln C (moturs) och fältet ur integranden.
  "M0055M_2025-03-13_u6": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "R_1", "R_2", "R_3", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "x y", "x^2 + 3x", -2, 2, 0.25, 0.17),
    "A = (-1, 0)", "B = (0, -1)", "P = (1, 1)",
    "k_1 = Curve(-1 + t, -t, t, 0, 1)", "k_2 = Curve(t, -1 + 2t, t, 0, 1)", "k_3 = Curve(1 - 2t, 1 - t, t, 0, 1)",
    "R_1 = Vector((-0.55, -0.45), (-0.45, -0.55))", "R_2 = Vector((0.45, -0.1), (0.55, 0.1))", "R_3 = Vector((0.1, 0.55), (-0.1, 0.45))",
    ...b_utanNamn(["k_1", "k_2", "k_3", "R_1", "R_2", "R_3"]), "ZoomIn(-2.1, -2.1, 2.1, 2.1)", "SetAxesRatio(1, 1)" ] },
  // u7: paraboloidstycket Y och fältet F.
  "M0055M_2025-03-13_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), (1 - u^2) / 2, u, 0, 1, v, 0, 2π)",
    ...falt3d("F", "z", "0", "x^2 + 2z", [-1, 1, 0.5], [0, 1, 0.5], 0.25), ...vy3("-1.7, -1.7, -0.5", "1.7, 1.7, 1.7") ] },

  // 28 maj 2025 u1: ellipsoiden, punkten P, planet och skärningskurvan C.
  "M0055M_2025-05-28_u1": { app: "3d", kommandon: [
    "E: x^2 + 3y^2 + 3z^2 = 10", "P = (2, 1, -1)", "p: x + 2y + 4z = 0", "C = IntersectConic(E, p)",
    "SetColor(C, \"Red\")", "SetLineThickness(C, 8)", "SetFilling(p, 0.15)", ...vy3("-4, -4, -3", "4, 4, 3") ] },
  // u2: f.
  "M0055M_2025-05-28_u2": { app: "3d", kommandon: [
    "f(x, y) = x^3 + x^2 + 4x y - 2y^2", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 3)" ] },
  // u3: f = x + y och bivillkoret x^2 + 4y^2 = 4.
  "M0055M_2025-05-28_u3": { app: "3d", kommandon: [
    "f(x, y) = x + y", "C = Curve(2cos(t), sin(t), 0, t, 0, 2π)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 1)" ] },
  // u4: triangeln T.
  "M0055M_2025-05-28_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
    "T: y <= 1 - x && y <= 2x + 1 && y >= (x - 1) / 2", "SetLineThickness(T, 0)",
    "k_1 = Curve(t, 1 - t, t, 0, 1)", "k_2 = Curve(t, 2t + 1, t, -1, 0)", "k_3 = Curve(t, (t - 1) / 2, t, -1, 1)",
    "A = (1, 0)", "B = (0, 1)", "C = (-1, -1)",
    ...b_utanNamn(["T", "k_1", "k_2", "k_3"]), "ZoomIn(-2.5, -2, 2.5, 2)", "SetAxesRatio(1, 1)" ] },
  // u5: tältets basyta med radien a (skjutreglage). Tältet självt har ingen ekvation i texten.
  "M0055M_2025-05-28_u5": { app: "3d", kommandon: [
    "a = Slider(0.5, 3, 0.1)", "SetValue(a, 1)", skiva("B", "a", 0), ...vy3("-3.2, -3.2, -1", "3.2, 3.2, 3") ] },
  // u6: kurvan C (från t = 0 till t = 1) och fältet ur integranden i (b).
  "M0055M_2025-05-28_u6": { app: "graphing", dolda: ["R", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "2x / (x^2 + y^2)", "2y / (x^2 + y^2)", -1.15, 4.1, 0.33, 0.22),
    "C = Curve(t^2 - 3t + 3, 2t^2 - t + 1, t, 0, 1)", "SetLineThickness(C, 7)",
    "R = Vector(C(0.55), C(0.55) + (-1.9, 1.2) / sqrt(5.05) 0.3)",
    "A = C(0)", "B = C(1)", "ShowLabel(R, false)", "ZoomIn(-1.2, -1.2, 4.2, 4.2)", "SetAxesRatio(1, 1)" ] },
  // u7: halvsfären Y och fältet F.
  "M0055M_2025-05-28_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(cos(v) cos(u), cos(v) sin(u), sin(v), u, 0, 2π, v, 0, π / 2)",
    ...falt3d("F", "x^3", "y^3 sin(z)", "3y^2 cos(z)", [-1.5, 1.5, 0.75], [0, 1.5, 0.5], 0.3), ...vy3("-2.2, -2.2, -0.5", "2.2, 2.2, 2.2") ] },

  // 28 aug 2025 u1: hyperboloiden, punkten P och planet.
  "M0055M_2025-08-28_u1": { app: "3d", kommandon: [
    "H: x^2 + 4y^2 - z^2 = 4", "P = (1, 1, 1)", "p: 2x + 2y + z = 5", "SetFilling(p, 0.2)", ...vy3("-5, -5, -4", "5, 5, 4") ] },
  // u2: f och rektangeln R.
  "M0055M_2025-08-28_u2": { app: "3d", kommandon: [
    "f(x, y) = x + 2y - x y", "R = Polygon((0, 0, 0), (3, 0, 0), (3, 2, 0), (0, 2, 0))", "ZoomIn(-1, -1, -2, 4, 4, 4)", "SetAxesRatio(1, 1, 1)" ] },
  // u4: integrationsområdet 0 ≤ y ≤ 1, y ≤ x ≤ 1.
  "M0055M_2025-08-28_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
    "T: y >= 0 && y <= x && x <= 1", "SetLineThickness(T, 0)",
    "k_1 = Curve(t, 0, t, 0, 1)", "k_2 = Curve(1, t, t, 0, 1)", "k_3 = Curve(t, t, t, 0, 1)",
    ...b_utanNamn(["T", "k_1", "k_2", "k_3"]), "ZoomIn(-0.5, -0.4, 1.8, 1.4)", "SetAxesRatio(1, 1)" ] },
  // u5: (a) området 0 ≤ x, y ≤ z ≤ 1, (b) enhetskuben.
  "M0055M_2025-08-28_u5": { app: "3d", kommandon: [
    "S_1 = Polygon((0, 0, 0), (1, 0, 1), (1, 1, 1))", "S_2 = Polygon((0, 0, 0), (1, 1, 1), (0, 1, 1))",
    "S_3 = Polygon((0, 0, 0), (0, 0, 1), (1, 0, 1))", "S_4 = Polygon((0, 0, 0), (0, 0, 1), (0, 1, 1))",
    "S_5 = Polygon((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))",
    "K = Surface(u, v, 0, u, 0, 1, v, 0, 1)", "K_1 = Surface(1, u, v, u, 0, 1, v, 0, 1)", "K_2 = Surface(u, 1, v, u, 0, 1, v, 0, 1)",
    "K_3 = Surface(0, u, v, u, 0, 1, v, 0, 1)", "K_4 = Surface(u, 0, v, u, 0, 1, v, 0, 1)", "K_5 = Surface(u, v, 1, u, 0, 1, v, 0, 1)",
    "SetFilling(K, 0.08)", "SetFilling(K_1, 0.08)", "SetFilling(K_2, 0.08)", "SetFilling(K_3, 0.08)", "SetFilling(K_4, 0.08)", "SetFilling(K_5, 0.08)",
    ...vy3("-0.5, -0.5, -0.3", "1.6, 1.6, 1.5") ] },
  // u6: cirkeln C (moturs) och fältet ur integranden.
  "M0055M_2025-08-28_u6": { app: "graphing", dolda: ["R", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "2x^2 y", "(x - y)^3", -1.8, 1.8, 0.25, 0.17),
    "C = Curve(cos(t), sin(t), t, 0, 2π)", "SetLineThickness(C, 7)", "R = Vector((0.08, 1), (-0.14, 1))", "ShowLabel(R, false)",
    "ZoomIn(-1.9, -1.9, 1.9, 1.9)", "SetAxesRatio(1, 1)" ] },
  // u7: tetraedern U och fältet F.
  "M0055M_2025-08-28_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "S_1 = Polygon((0, 0, 0), (0, 0, 1), (1, 0, 1))", "S_2 = Polygon((0, 0, 0), (0, 0, 1), (0, 1, 1))",
    "S_3 = Polygon((0, 0, 0), (1, 0, 1), (0, 1, 1))", "S_4 = Polygon((0, 0, 1), (1, 0, 1), (0, 1, 1))",
    ...falt3d("F", "2 (x + y) exp(z)", "3 (y + z) exp(z)", "4 exp(x + y)", [0, 1, 0.5], [0, 1, 0.5], 0.2), ...vy3("-0.4, -0.4, -0.3", "1.5, 1.5, 1.5") ] },

  // 21 okt 2025 u2: f.
  "M0055M_2025-10-21_u2": { app: "3d", kommandon: [
    "f(x, y) = x y + 2x - ln(x^2 y)", "ZoomIn(-5, -5, -8, 5, 5, 8)" ] },
  // u3: f och punkten (0, 0).
  "M0055M_2025-10-21_u3": { app: "3d", kommandon: [
    "f(x, y) = cos(2x + y) + sin(x y)", "P = (0, 0, 0)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 1)" ] },
  // u4: integrationsområdet 0 ≤ x ≤ 2, x^2 ≤ y ≤ 4.
  "M0055M_2025-10-21_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
    "D: x >= 0 && x <= 2 && y >= x^2 && y <= 4", "SetLineThickness(D, 0)",
    "k_1 = Curve(t, t^2, t, 0, 2)", "k_2 = Curve(t, 4, t, 0, 2)", "k_3 = Curve(0, t, t, 0, 4)",
    ...b_utanNamn(["D", "k_1", "k_2", "k_3"]), "ZoomIn(-2, -1, 4, 5)", "SetAxesRatio(1, 1)" ] },
  // u5: kroppen U: paraboloiden, planet z = 0 och cylindern (randytorna).
  "M0055M_2025-10-21_u5": { app: "3d", kommandon: [
    "Y = Surface(u cos(v), u sin(v), u^2, u, 0, 2, v, 0, 2π)", skiva("B", 2, 0),
    "M = Surface(2cos(u), 2sin(u), v, u, 0, 2π, v, 0, 4)", "SetFilling(M, 0.2)", ...vy3("-3.5, -3.5, -1", "3.5, 3.5, 5") ] },
  // u6: kurvan C (t växande) och fältets riktning (exp-faktorn är positiv och gemensam, så den ändrar inte riktningen).
  "M0055M_2025-10-21_u6": { app: "graphing", dolda: ["R_1", "R_2", "R_3", ...doljFalt("F", 2)], kommandon: [
    ...b_falt2d("F", "2x - y", "-x", [-5, 8, 0.75], [-5, 9, 0.75], 0.5),
    "C = Curve(t^2 - 3, 2t + 1, t, -2, 3)", "SetLineThickness(C, 7)",
    "R_1 = Vector(C(-1.2), C(-1.2) + (-1.2, 1) / sqrt(2.44) 0.8)", "R_2 = Vector(C(0.5), C(0.5) + (0.5, 1) / sqrt(1.25) 0.8)",
    "R_3 = Vector(C(2), C(2) + (2, 1) / sqrt(5) 0.8)", "A = C(-2)", "B = C(3)",
    ...b_utanNamn(["R_1", "R_2", "R_3"]), "ZoomIn(-6, -5.5, 9, 9.5)", "SetAxesRatio(1, 1)" ] },
  // u7: ytan Y (u^2 + v^2 ≤ 1, här polärt) och fältet z k (pilens längd följer z).
  "M0055M_2025-10-21_u7": { app: "3d", kommandon: [
    "Y = Surface(u cos(v) - (u sin(v))^2 / 2, u sin(v) + (u cos(v))^2 / 2, u^2 cos(v) sin(v), u, 0, 1, v, 0, 2π)",
    "F = Sequence(Sequence(Sequence(Vector((u, v, w), (u, v, w + 0.4w)), u, -1.5, 1.5, 0.75), v, -1.5, 1.5, 0.75), w, -0.75, 0.75, 0.75)",
    "ShowLabel(F, false)", ...vy3("-2, -2, -1.5", "2, 2, 1.5") ] },
});

// M0055M 2026 (S9)
Object.assign(window.GEOGEBRA, {
  // ---- M0055M 13 jan 2026 ----
  "M0055M_2026-01-13_u1": { app: "3d", kommandon: [
    "f(x, y) = 20 - 3x^2 y^2", "P = (1, -2, 0)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 6)" ] },
  "M0055M_2026-01-13_u2": { app: "3d", kommandon: [
    "f(x, y) = 4x y - 2y^2 - x^4", "ZoomIn(-3, -3, -3, 3, 3, 3)", "SetAxesRatio(1, 1, 2)" ] },
  // Bivillkoret (målfunktionen har tre variabler och ingen graf).
  "M0055M_2026-01-13_u3": { app: "3d", kommandon: [
    "K: x^2 + y^2 + z^2 = 9", ...vy3("-4, -4, -4", "4, 4, 4") ] },
  "M0055M_2026-01-13_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
    "T: y >= abs(x) && y <= (x + 4) / 3", "SetLineThickness(T, 0)",
    "k_1 = Curve(t, -t, t, -1, 0)", "k_2 = Curve(t, t, t, 0, 2)", "k_3 = Curve(t, (t + 4) / 3, t, -1, 2)",
    "ShowLabel(T, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)",
    "ZoomIn(-2, -0.5, 3, 3)", "SetAxesRatio(1, 1)" ] },
  "M0055M_2026-01-13_u5": { app: "3d", kommandon: [
    "Y_1 = Surface(u, v sqrt(u), u, u, 0, 1, v, 0, 1)",
    "Y_2 = Surface(u, v sqrt(u), 1, u, 0, 1, v, 0, 1)",
    "Y_3 = Surface(u, sqrt(u), u + v (1 - u), u, 0, 1, v, 0, 1)",
    "Y_4 = Surface(u, 0, u + v (1 - u), u, 0, 1, v, 0, 1)",
    ...vy3("-0.3, -0.3, -0.2", "1.4, 1.4, 1.3") ] },
  "M0055M_2026-01-13_u6": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "k_4", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "-y", "x", -1.6, 1.6, 0.4, 0.22),
    "A = (1, 0)", "B = (0, 1)", "D = (-1, 0)", "E = (0, -1)",
    "k_1 = Curve(1 - t, t, t, 0, 1)", "k_2 = Curve(-t, 1 - t, t, 0, 1)", "k_3 = Curve(-1 + t, -t, t, 0, 1)", "k_4 = Curve(t, -1 + t, t, 0, 1)",
    "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)", "ShowLabel(k_4, false)",
    "ZoomIn(-1.8, -1.8, 1.8, 1.8)", "SetAxesRatio(1, 1)" ] },
  "M0055M_2026-01-13_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), u, u, 0, 2, v, 0, 2π)",
    ...falt3d("F", "x exp(-z)", "y z", "exp(-z)", [-2, 2, 1], [0, 2, 1], 0.45), ...vy3("-3, -3, -0.5", "3, 3, 3") ] },
  // ---- M0055M 12 mars 2026 (u2: kedjeregeln med okänd f, ingen knapp) ----
  "M0055M_2026-03-12_u1": { app: "3d", kommandon: [
    // Nätet utlöst för x (GeoGebra ritar inte den implicita fjärdegradsytan); delat där z = ±1.
    "Y_1 = Surface((u - u^3 v) / (1 - v^2), u, v, u, -2, 2, v, -4, -1.2)", "Y_2 = Surface((u - u^3 v) / (1 - v^2), u, v, u, -2, 2, v, -0.85, 0.85)", "Y_3 = Surface((u - u^3 v) / (1 - v^2), u, v, u, -2, 2, v, 1.2, 4)", "P = (1, -1, -2)", "L = Curve(t, 1 - 2t, -2, t, -2, 3)",
    ...vy3("-4, -4, -4", "4, 4, 4") ] },
  "M0055M_2026-03-12_u3": { app: "3d", kommandon: [
    "f(x, y) = 1 + x y - 2x + y", "T = Polygon((-2, 1, 0), (2, 1, 0), (-2, 5, 0))",
    "ZoomIn(-6, -6, -6, 6, 6, 6)", "SetAxesRatio(1, 1, 2)" ] },
  "M0055M_2026-03-12_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3"], kommandon: [
    "D: y >= sqrt(x) / 2 && y <= 1 && x >= 0", "SetLineThickness(D, 0)",
    "k_1 = Curve(t^2, t / 2, t, 0, 2)", "k_2 = Curve(t, 1, t, 0, 4)", "k_3 = Curve(0, t, t, 0, 1)",
    "ShowLabel(D, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)",
    "ZoomIn(-0.5, -0.5, 4.5, 2)" ] },
  "M0055M_2026-03-12_u5": { app: "3d", kommandon: [
    "Y_1 = Surface(v (2 - u - (1 - u^2)), u, 1 - u^2, u, -1, 1, v, 0, 1)",
    "Y_2 = Surface(v (2 - u), u, 0, u, -1, 1, v, 0, 1)",
    "Y_3 = Surface(0, u, v (1 - u^2), u, -1, 1, v, 0, 1)",
    "Y_4 = Surface(2 - u - v (1 - u^2), u, v (1 - u^2), u, -1, 1, v, 0, 1)",
    ...vy3("-1, -2, -0.5", "4, 2, 2") ] },
  "M0055M_2026-03-12_u6": { app: "graphing", kommandon: [
    "C = Curve(4t^3 + 3t^2 - 3t, -4t^3 + t^2 + 3t, t, -1, 1)",
    "ZoomIn(-1.5, -1.5, 4.5, 3)", "SetAxesRatio(1, 1)" ] },
  "M0055M_2026-03-12_u7": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), 3 exp(-u), u, 0, 1, v, 0, 2π)",
    ...falt3d("F", "-y z", "x z", "z", [-1.5, 1.5, 0.75], [0.5, 3.5, 1], 0.35), ...vy3("-2.5, -2.5, -0.5", "2.5, 2.5, 4") ] },
  // ---- AI-tenta A ----
  "AI_A_u1": { app: "3d", kommandon: [
    "f(x, y) = 4x^2 + y^2 - 6y", "K = Surface(2u cos(v), 4u sin(v), 0, u, 0, 1, v, 0, π)",
    "ZoomIn(-5, -5, -5, 5, 5, 5)", "SetAxesRatio(1, 1, 3)" ] },
  "AI_A_u2": { app: "3d", kommandon: [
    "f(x, y) = x^3 - 3x^2 + 3x y - y^2", "P = (2, 1, 0)", "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 2)" ] },
  "AI_A_u3": { app: "3d", kommandon: [
    "Ω = Surface((u + v) / 3, (2u - v) / 3, 0, u, 0, 2, v, 0, 3)",
    "K = Surface(u cos(v), u sin(v), u, u, 0, 2, v, 0, 2π)",
    "L = Surface(u cos(v), u sin(v), sqrt(8 - u^2), u, 0, 2, v, 0, 2π)",
    ...vy3("-3, -3, -1", "3, 3, 3.5") ] },
  "AI_A_u4": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), 4 - u^2, u, 0, 2, v, 0, 2π)",
    ...falt3d("F", "x^3 + exp(y z)", "y^3 + cos(x z)", "2 - z", [-2, 2, 1], [0, 4, 1], 0.45), ...vy3("-3, -3, -0.5", "3, 3, 5") ] },
  // a är en okänd konstant: skjutreglage.
  "AI_A_u5": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "a = Slider(-5, 5, 1)", "SetValue(a, 1)",
    ...falt3d("F", "2x y + z^3", "x^2 + a z", "3x z^2 + 2y", [-2, 2, 1], [-1, 2, 1], 0.45),
    "γ = Curve(1 + t, t^2, sin(π t / 2), t, 0, 1)", "A = (1, 0, 0)", "B = (2, 1, 1)", ...vy3("-3, -3, -2", "3, 3, 3") ] },
  "AI_A_u6": { app: "graphing", dolda: ["k_1", "k_2", "s_1", "s_2", "R_1", "R_2", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "exp(x^2) - 2x^2 y", "2x + x y^2 + cos(y^3)", -2.5, 2.5, 0.35, 0.24),
    "D: x^2 + y^2 >= 1 && x^2 + y^2 <= 4 && y >= 0", "SetLineThickness(D, 0)",
    "k_1 = Curve(2cos(t), 2sin(t), t, 0, π)", "k_2 = Curve(cos(t), sin(t), t, 0, π)",
    "s_1 = Curve(t, 0, t, 1, 2)", "s_2 = Curve(t, 0, t, -2, -1)",
    "R_1 = Vector((2cos(1.45), 2sin(1.45)), (2cos(1.65), 2sin(1.65)))", "R_2 = Vector((cos(1.75), sin(1.75)), (cos(1.4), sin(1.4)))",
    "ShowLabel(D, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(s_1, false)", "ShowLabel(s_2, false)",
    "ShowLabel(R_1, false)", "ShowLabel(R_2, false)",
    "ZoomIn(-2.8, -1.2, 2.8, 2.8)", "SetAxesRatio(1, 1)" ] },
  // ---- AI-tenta B ----
  "AI_B_u1": { app: "3d", kommandon: [
    "f(x, y) = 3x^2 - 2x y + y^2 - 2x - 2y", "K = Polygon((0, 0, 0), (3, 3, 0), (0, 3, 0))",
    "ZoomIn(-4, -4, -4, 4, 4, 4)", "SetAxesRatio(1, 1, 3)" ] },
  "AI_B_u2": { app: "3d", kommandon: [
    "f(x, y) = (x^2 + y^2) exp(-x)", "P = (1, 2, 0)", ...vy3("-3, -4, -1", "5, 4, 7") ] },
  "AI_B_u3": { app: "3d", kommandon: [
    "f(x, y) = x y", "γ = Curve(cos(t) + sqrt(3) sin(t), cos(t) - sqrt(3) sin(t), 0, t, 0, 2π)",
    ...vy3("-3, -3, -3", "3, 3, 3") ] },
  "AI_B_u4": { app: "3d", kommandon: [
    "Y_1 = Surface(u cos(v), u sin(v), u^2 / 3, u, 0, 3, v, 0, 2π)",
    "Y_2 = Surface(u cos(v), u sin(v), sqrt(18 - u^2), u, 0, 3, v, 0, 2π)",
    ...vy3("-4, -4, -1", "4, 4, 5") ] },
  "AI_B_u5": { app: "graphing", dolda: ["R", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "y cos(x) - y^3", "sin(x) + x^3 + 2x", -4, 4, 0.5, 0.35),
    "γ = Curve(3cos(t), 3sin(t), t, 0, π)", "R = Vector((3cos(1.5), 3sin(1.5)), (3cos(1.65), 3sin(1.65)))", "ShowLabel(R, false)",
    "ZoomIn(-4.3, -4.3, 4.3, 4.3)", "SetAxesRatio(1, 1)" ] },
  "AI_B_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), 4 - u^2, u, 0, 2, v, 0, 2π)",
    ...falt3d("F", "x z", "y", "1", [-2, 2, 1], [0, 4, 1], 0.45), ...vy3("-3, -3, -0.5", "3, 3, 5") ] },
  // ---- AI-tenta C (u2: okänd höjdfunktion, bara punkten P går att rita: ingen knapp) ----
  "AI_C_u1": { app: "3d", kommandon: [
    "f(x, y) = x y^2 + x^2 - 3x", skiva("K", 2, 0, "-π / 2", "π / 2"), ...vy3("-3, -3, -3", "3, 3, 5") ] },
  "AI_C_u3": { app: "3d", kommandon: [
    "Ω = Surface(u, v π / (2u), 0, u, 1, 2, v, 0, 1)",
    "Y_1 = Surface(u cos(v), u sin(v), u^2, u, 0, 2, v, 0, 2π)",
    "Y_2 = Surface(u cos(v), u sin(v), 8 - u^2, u, 0, 2, v, 0, 2π)",
    "ZoomIn(-3.5, -3.5, -3.5, 3.5, 3.5, 3.5)", "SetAxesRatio(1, 1, 2)" ] },
  "AI_C_u4": { app: "graphing", dolda: ["k_1", "k_2", "k_3", "R_1", "R_2", "R_3", ...doljFalt("F", 2)], kommandon: [
    ...falt2d("F", "x^2 exp(x) - y^3", "2x^3 + x + y sin(y)", -2.5, 2.5, 0.35, 0.24),
    "D: x^2 + y^2 <= 4 && x >= 0 && y >= x", "SetLineThickness(D, 0)",
    "k_1 = Curve(t, t, t, 0, sqrt(2))", "k_2 = Curve(2cos(t), 2sin(t), t, π / 4, π / 2)", "k_3 = Curve(0, t, t, 0, 2)",
    "R_1 = Vector((0.65, 0.65), (0.85, 0.85))", "R_2 = Vector((2cos(1.1), 2sin(1.1)), (2cos(1.25), 2sin(1.25)))", "R_3 = Vector((0, 1.15), (0, 0.85))",
    "ShowLabel(D, false)", "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)",
    "ShowLabel(R_1, false)", "ShowLabel(R_2, false)", "ShowLabel(R_3, false)",
    "ZoomIn(-2.6, -1.5, 2.6, 2.8)", "SetAxesRatio(1, 1)" ] },
  "AI_C_u5": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y = Surface(u cos(v), u sin(v), 3 - u, u, 0, 3, v, 0, 2π)",
    ...falt3d("F", "y exp(z)", "x^2 + sin(z)", "z^2 + 1", [-3, 3, 1.5], [0, 3, 1], 0.5), ...vy3("-4, -4, -0.5", "4, 4, 4") ] },
  "AI_C_u6": { app: "3d", dolda: doljFalt("F", 3), kommandon: [
    "Y_1 = Surface(2cos(u), 2sin(u), v, u, 0, 2π, v, 0, 6)", "Y_2: y + z = 3",
    "γ = Curve(2cos(t), 2sin(t), 3 - 2sin(t), t, 0, 2π)",
    ...falt3d("F", "exp(x^2) + z", "3x + sin(y^3)", "2y + cos(z)", [-2, 2, 2], [1, 5, 2], 0.5), ...vy3("-4, -4, -0.5", "4, 4, 6") ] },
});

// Seminarier PS1, PS2, PS3a (S9)

// Seminarierna PS1, PS2, PS3a (S9, grupp D). PS1 u9–u12 har ingen knapp (okända funktioner).
const d_doljetikett = (...n) => n.map((k) => `ShowLabel(${k}, false)`);
// 2D-område med ränder som egna kurvor (en olikhet ritar annars hela randkurvorna).
const d_omr = (namn, villkor, rander, zoom) => ({
  app: "graphing",
  dolda: rander.map((_, i) => `k_${i + 1}`),
  kommandon: [
    `${namn}: ${villkor}`, `SetLineThickness(${namn}, 0)`,
    ...rander.map((r, i) => `k_${i + 1} = Curve(${r[0]}, ${r[1]}, t, ${r[2]}, ${r[3]})`),
    ...d_doljetikett(namn, ...rander.map((_, i) => `k_${i + 1}`)),
    `ZoomIn(${zoom})`, "SetAxesRatio(1, 1)",
  ],
});
const d_3d = (...kommandon) => ({ app: "3d", kommandon });
// Ruta och hopträngd (k > 1) z-axel.
const d_ztryck = (halva, k) => [`ZoomIn(${-halva}, ${-halva}, ${-halva}, ${halva}, ${halva}, ${halva})`, `SetAxesRatio(1, 1, ${k})`];

Object.assign(window.GEOGEBRA, {
  "M0068M_seminarie_PS1_u1": { app: "graphing", kommandon: [
    "C = Curve(t^3 - 4t, t^2, t, -3, 3)", "P = (3, 1)", "ZoomIn(-7, -1, 7, 8)", "SetAxesRatio(1, 1)" ] },
  "M0068M_seminarie_PS1_u2": { app: "graphing", kommandon: [
    "E: (2x - 1)^2 + 6y^2 = 3", "ZoomIn(-1, -1.3, 2, 1.3)", "SetAxesRatio(1, 1)" ] },
  "M0068M_seminarie_PS1_u3": { app: "graphing", kommandon: [
    "N: 3x^2 + x y + y^2 = 3", "P = (-1, 1)", "ZoomIn(-2.5, -2.5, 2.5, 2.5)", "SetAxesRatio(1, 1)" ] },
  // Ytan (z^2 + xy)^2 = x^2 + z^3 ritas inte som ekvation av GeoGebra. Utlöst: y = (-z^2 ± sqrt(x^2 + z^3)) / x,
  // två blad för x < 0 och x > 0.
  "M0068M_seminarie_PS1_u4": d_3d(
    ...[["1", "+", "0.05", "3"], ["2", "+", "-3", "-0.05"], ["3", "-", "0.05", "3"], ["4", "-", "-3", "-0.05"]].map(([n, tecken, a, b]) =>
      `Y_${n} = Surface(u, (-v^2 ${tecken} sqrt(u^2 + v^3)) / u, v, u, ${a}, ${b}, v, -2, 4)`),
    "P = (1, -1, 2)", "ZoomIn(-3, -3, -2, 3, 3, 4)"),
  // C: skärningen mellan sfären och sadelytan, parametriserad i polära koordinater.
  "M0068M_seminarie_PS1_u5": d_3d(
    "S: x^2 + y^2 + z^2 = 2", "Y: z = x^2 - y^2",
    "C = Curve(sqrt(4 / (sqrt(1 + 8 cos(2t)^2) + 1)) cos(t), sqrt(4 / (sqrt(1 + 8 cos(2t)^2) + 1)) sin(t), 4 cos(2t) / (sqrt(1 + 8 cos(2t)^2) + 1), t, 0, 2π)",
    "P = (1, -1, 0)", "ZoomIn(-2, -2, -2, 2, 2, 2)", "SetAxesRatio(1, 1, 1)"),
  // Konstanten C är ett skjutreglage.
  "M0068M_seminarie_PS1_u6": d_3d("Y: z = x^2 - y^2", "C = Slider(-30, 30, 0.5)", "SetValue(C, 0)", "p: 6x - 4y - z = C",
    ...d_ztryck(5, 4)),
  "M0068M_seminarie_PS1_u7": d_3d("T(x, y) = 5x^3 - 6x y", "P = (2, 2, 0)", ...d_ztryck(3, 12)),
  "M0068M_seminarie_PS1_u8": d_3d("f(x, y) = x^2 / (1 + x y)", "P = (1, 1, 0)", "v = Vector(P, (2, 0, 0))", "ZoomIn(-3, -3, -2, 3, 3, 4)"),
  "M0068M_seminarie_PS2_u1": d_3d("f(x, y) = atan(y / x)", "P = (1, sqrt(3), 0)", "ZoomIn(-3, -3, -3, 3, 3, 3)"),
  "M0068M_seminarie_PS2_u2": d_3d("f(x, y) = ln(x + y) + x^2 - y", "P = (-1 / 2, 3 / 2, 0)", "ZoomIn(-3, -3, -4, 3, 3, 4)"),
  "M0068M_seminarie_PS2_u3": d_3d("f(x, y) = 4x y - 2y^2 - x^4", "ZoomIn(-3, -3, -4, 3, 3, 4)"),
  "M0068M_seminarie_PS2_u4": d_3d("f(x, y) = ln(x + y) + x^2 - y", "ZoomIn(-3, -3, -4, 3, 3, 4)"),
  "M0068M_seminarie_PS2_u5": d_3d("f(x, y) = (x^2 + y) exp(-x^2 - 4y^2)", "ZoomIn(-2.5, -2.5, -2.5, 2.5, 2.5, 2.5)", "SetAxesRatio(1, 1, 0.2)"),
  "M0068M_seminarie_PS2_u6": d_3d("T(x, y) = 5x y + 20", "c = Curve(2cos(t), 2sin(t), 0, t, 0, 2π)", ...d_ztryck(4, 9)),
  "M0068M_seminarie_PS2_u7": d_3d("f(x, y) = x^2 + 4y", "E = Curve(2cos(t), sqrt(3) sin(t), 0, t, 0, 2π)", ...d_ztryck(4, 3)),
  "M0068M_seminarie_PS2_u8": d_3d("f(x, y) = y (1 - 3x y)", "T = Polygon((0, 0, 0), (1, 0, 0), (1, 1, 0))", "ZoomIn(-2, -2, -2, 2, 2, 2)"),
  "M0068M_seminarie_PS2_u9": d_3d("f(x, y) = x^3 - x y + y^2 / 2", "U = Surface(u, u^2 + v (1 - u^2), 0, u, -1, 1, v, 0, 1)", "ZoomIn(-2, -2, -2, 2, 2, 2)"),
  // Bivillkorsellipsen x^2 + 3xy + 4y^2 = 4, parametriserad så att den ligger i xy-planet.
  "M0068M_seminarie_PS2_u10": d_3d("f(x, y) = x + 3y", "E = Curve(2cos(t) - 3 sin(t) / sqrt(1.75), 2 sin(t) / sqrt(1.75), 0, t, 0, 2π)", ...d_ztryck(4, 2)),
  // Kurvan x^3 - 3xy + y^3 = 0 med x, y >= 0 (slingan), parametriserad.
  "M0068M_seminarie_PS2_u11": { app: "graphing", kommandon: [
    "C = Curve(3 sin(t) cos(t)^2 / (cos(t)^3 + sin(t)^3), 3 sin(t)^2 cos(t) / (cos(t)^3 + sin(t)^3), t, 0, π / 2)",
    "ZoomIn(-0.5, -0.5, 2.2, 2.2)", "SetAxesRatio(1, 1)" ] },
  // Bara bivillkoret: f har tre variabler och har ingen graf.
  "M0068M_seminarie_PS2_u12": d_3d("E: x^2 / 4 + y^2 + z^2 = 4", "ZoomIn(-5, -5, -3, 5, 5, 3)", "SetAxesRatio(1, 1, 1)"),
  "M0068M_seminarie_PS3a_u1": { app: "graphing", kommandon: [
    "p: y = x^2", "l: y = x + 2", "U: y >= x^2 && y <= x + 2", "SetLineThickness(U, 0)", "ShowLabel(U, false)",
    "ZoomIn(-3, -1, 4, 5)", "SetAxesRatio(1, 1)" ] },
  // Bara originalfigurens område (x > -1); olikheten håller annars också för alla x < -1.
  "M0068M_seminarie_PS3a_u2": d_omr("U", "y >= 4 / (x + 1) && y <= 7 - 2x && x > -1",
    [["t", "4 / (t + 1)", "-0.5", "3"], ["t", "7 - 2t", "-0.5", "3"]], "-4, -1, 7, 10"),
  "M0068M_seminarie_PS3a_u3": d_omr("T", "y >= 0 && y >= 2x && y <= x + 1",
    [["t", "0", "-1", "0"], ["t", "2t", "0", "1"], ["t", "t + 1", "-1", "1"]], "-2, -0.6, 2, 2.6"),
  "M0068M_seminarie_PS3a_u4": d_omr("U", "x >= 0 && y >= x^2 && y <= 9",
    [["t", "t^2", "0", "3"], ["t", "9", "0", "3"], ["0", "t", "0", "9"]], "-4, -1, 7, 10"),
  "M0068M_seminarie_PS3a_u5": d_omr("D", "x^2 + y^2 <= 9 && x >= 0 && y >= 0",
    [["3cos(t)", "3sin(t)", "0", "π / 2"], ["t", "0", "0", "3"], ["0", "t", "0", "3"]], "-1, -1, 4, 4"),
  "M0068M_seminarie_PS3a_u7": d_omr("Q", "y <= 1 - x && y <= 1 + x && y >= x - 1 && y >= -x - 1",
    [["t", "1 - t", "0", "1"], ["t", "1 + t", "-1", "0"], ["t", "-1 - t", "-1", "0"], ["t", "t - 1", "0", "1"]], "-1.6, -1.4, 1.6, 1.4"),
  "M0068M_seminarie_PS3a_u8": d_omr("T", "y >= 1.5x && y >= -2x && y <= (x + 7) / 3",
    [["t", "1.5t", "0", "2"], ["t", "-2t", "-1", "0"], ["t", "(t + 7) / 3", "-1", "2"]], "-2, -0.6, 3, 3.6"),
});

// Seminarier PS3b, PS4, PS5 (S9)
(() => {
// Seminarierna PS3b, PS4, PS5 (S9, grupp E).
const dolj = (...n) => n.map((k) => `SetVisibleInView(${k}, -1, false)`);
const lagdolj = (n) => [`SetLayer(${n}, 1)`, "HideLayer(1)"];   // dolt, men går att slå på med cirkeln i algebrafönstret
const delar2 = (n) => [`${n}_1`, `${n}_2`, `${n}_n`];                 // hjälpfunktioner i x, y ritas annars som ytor i 3D
const delar3 = (n) => [`${n}_1`, `${n}_2`, `${n}_3`, `${n}_n`];
const f2 = (n, p, q, visa) => [...falt2d(n, p, q, -3, 3, 0.75, 0.45), ...dolj(...delar2(n)), ...(visa ? [] : lagdolj(n))];
const f3 = (n, p, q, r, visa, xy = [-2, 2, 1], z = [-2, 2, 1]) => [...falt3d(n, p, q, r, xy, z, 0.45), ...(visa ? [] : lagdolj(n))];
const sfar = (namn, r, v0) => `${namn} = Surface(${r} cos(v) cos(u), ${r} cos(v) sin(u), ${r} sin(v), u, 0, 2π, v, ${v0}, π / 2)`;

Object.assign(window.GEOGEBRA, {
  // PS3b 1: U: 0 ≤ x ≤ y ≤ z ≤ 1.
  "M0068M_seminarie_PS3b_u1": { app: "3d", kommandon: [
    "U = Pyramid((0, 0, 0), (0, 1, 1), (1, 1, 1), (0, 0, 1))", ...vy3("-0.5, -0.5, -0.3", "1.6, 1.6, 1.5") ] },
  // PS3b 2: tetraedern T.
  "M0068M_seminarie_PS3b_u2": { app: "3d", kommandon: [
    "A = (1, 0, 0)", "B = (0, 1, 0)", "C = (0, -1, 0)", "D = (0, 0, 1)", "T = Pyramid(A, B, C, D)", ...vy3("-1.5, -1.5, -0.3", "1.5, 1.5, 1.5") ] },
  // PS3b 3: konen K (mantel och bottenskiva).
  "M0068M_seminarie_PS3b_u3": { app: "3d", kommandon: [
    "K = Surface(u cos(v), u sin(v), 1 - u, u, 0, 1, v, 0, 2π)", skiva("L", 1, 0), ...vy3("-1.6, -1.6, -0.4", "1.6, 1.6, 1.5") ] },
  // PS3b 4: halvklotet H (halvsfär och bottenskiva).
  "M0068M_seminarie_PS3b_u4": { app: "3d", kommandon: [
    sfar("H", 1, "0"), skiva("L", 1, 0), ...vy3("-1.6, -1.6, -0.4", "1.6, 1.6, 1.6") ] },
  // PS3b 5: kroppen mellan paraboloiderna och skärningskurvan C, som i uppgiftens figur.
  "M0068M_seminarie_PS3b_u5": { app: "3d", kommandon: [
    "P_1 = Surface(2u cos(v), sqrt(2) u sin(v), (2u cos(v))^2 + 3 (sqrt(2) u sin(v))^2, u, 0, 1, v, 0, 2π)",
    "P_2 = Surface(2u cos(v), sqrt(2) u sin(v), 8 - (2u cos(v))^2 - (sqrt(2) u sin(v))^2, u, 0, 1, v, 0, 2π)",
    "C = Curve(2cos(t), sqrt(2) sin(t), 4 + 2 sin(t)^2, t, 0, 2π)", ...vy3("-3, -3, -0.5", "3, 3, 8.5") ] },
  // PS3b 6: skålen S (botten och sida; öppen upptill).
  "M0068M_seminarie_PS3b_u6": { app: "3d", kommandon: [
    "S = Surface(4 sqrt(1 + u^2 / 4) cos(v), 3 sqrt(1 + u^2 / 4) sin(v), u, u, 0, 1, v, 0, 2π)",
    "L = Surface(4u cos(v), 3u sin(v), 0, u, 0, 1, v, 0, 2π)", ...vy3("-5.5, -5.5, -1", "5.5, 5.5, 3") ] },
  // PS4 1: fälten (a)–(e). (a) visas; de andra slås på i algebrafönstret.
  "M0068M_seminarie_PS4_u1": { app: "3d", dolda: [...["F_a", "F_b", "F_c"].flatMap(delar2), ...["F_d", "F_e"].flatMap(delar3)], kommandon: [
    ...f2("F_a", "2x y", "x^2 - y^2", true),
    ...f2("F_b", "1 + x y", "x^2", false),
    ...f2("F_c", "(1 + x y) exp(x y)", "x^2 exp(x y)", false),
    ...f3("F_d", "2x y / (x^2 + exp(z))", "ln(x^2 + exp(z))", "y exp(z) / (x^2 + exp(z))", false),
    ...f3("F_e", "2x z", "-3y x", "z y", false),
    ...vy3("-4, -4, -3", "4, 4, 3") ] },
  // PS4 2: fältet med konstanterna A och B som skjutreglage (börjar på 1).
  "M0068M_seminarie_PS4_u2": { app: "3d", dolda: delar3("F"), kommandon: [
    "A = Slider(-5, 5, 0.5)", "B = Slider(-5, 5, 0.5)", "SetValue(A, 1)", "SetValue(B, 1)",
    ...f3("F", "A x y - z^3", "x^2", "B x z^2", true), ...vy3("-3, -3, -3", "3, 3, 3") ] },
  // PS4 3: fältet (i tipset) och sträckan C från (−1, 0) till (1, 3).
  "M0068M_seminarie_PS4_u3": { app: "graphing", dolda: [...delar2("F"), "R"], kommandon: [
    ...falt2d("F", "y^2", "x y + y", -3, 4, 0.5, 0.33),
    "C = Curve(-1 + 2t, 3t, t, 0, 1)", "R = Vector(C(0.45), C(0.58))", "ShowLabel(R, false)",
    "ZoomIn(-3, -1.5, 3, 4)", "SetAxesRatio(1, 1)" ] },
  // PS4 4: kurvan C (0 ≤ t ≤ 2) och fältet.
  "M0068M_seminarie_PS4_u4": { app: "graphing", dolda: [...delar2("F"), "R"], kommandon: [
    ...falt2d("F", "(1 + x y) exp(x y)", "x^2 exp(x y)", -2, 3, 0.25, 0.17),
    "C = Curve((t^2 + t - 1) / (t^2 + 1), (t^3 - t) / (t + 1), t, 0, 2)", "R = Vector(C(1.4), C(1.55))", "ShowLabel(R, false)",
    "ZoomIn(-1.8, -0.8, 2.2, 2.6)", "SetAxesRatio(1, 1)" ] },
  // PS4 5: kurvan C (från t = 0 till t = 1) och fältet ur integranden i (b).
  "M0068M_seminarie_PS4_u5": { app: "graphing", dolda: [...delar2("F"), "R"], kommandon: [
    ...falt2d("F", "2x / (x^2 + y^2)", "2y / (x^2 + y^2)", -0.25, 4, 0.5, 0.33),
    "C = Curve(t^2 - 3t + 3, 2t^2 - t + 1, t, 0, 1)", "R = Vector(C(0.45), C(0.56))", "ShowLabel(R, false)",
    "ZoomIn(-0.5, -0.5, 4, 3.5)", "SetAxesRatio(1, 1)" ] },
  // PS4 6: triangeln C (moturs) och fältet ur integranden.
  "M0068M_seminarie_PS4_u6": { app: "graphing", dolda: [...delar2("F"), "k_1", "k_2", "k_3", "R_1", "R_2", "R_3"], kommandon: [
    ...falt2d("F", "x - y", "x + y", -3, 2, 0.5, 0.33),
    "k_1 = Curve(t, 3t, t, 0, 1)", "k_2 = Curve(1 - 3t, 3 - 2t, t, 0, 1)", "k_3 = Curve(-2 + 2t, 1 - t, t, 0, 1)",
    "R_1 = Vector(k_1(0.45), k_1(0.58))", "R_2 = Vector(k_2(0.45), k_2(0.55))", "R_3 = Vector(k_3(0.45), k_3(0.6))",
    "ShowLabel(k_1, false)", "ShowLabel(k_2, false)", "ShowLabel(k_3, false)",
    "ShowLabel(R_1, false)", "ShowLabel(R_2, false)", "ShowLabel(R_3, false)",
    "ZoomIn(-3, -0.8, 2.5, 3.6)", "SetAxesRatio(1, 1)" ] },
  // PS5 1: fälten (a)–(c). (a) visas; de andra slås på i algebrafönstret.
  "M0068M_seminarie_PS5_u1": { app: "3d", dolda: ["F_a", "F_b", "F_c"].flatMap(delar3), kommandon: [
    ...f3("F_a", "2x z", "-3y x", "z y", true),
    ...f3("F_b", "exp(x) cos(y)", "-exp(x) sin(y)", "z exp(x)", false),
    ...f3("F_c", "y exp(z)", "y exp(z) / (x^2 + exp(z))", "-ln(x^2 + exp(z))", false),
    ...vy3("-3, -3, -3", "3, 3, 3") ] },
  // PS5 2: fälten (a) och (b). (a) visas.
  "M0068M_seminarie_PS5_u2": { app: "3d", dolda: ["F_a", "F_b"].flatMap(delar3), kommandon: [
    ...f3("F_a", "y - 2z", "2x - 3z", "4y + 3x", true),
    ...f3("F_b", "exp(y + 2z)", "x exp(y + 2z)", "2x exp(y + 2z)", false),
    ...vy3("-3, -3, -3", "3, 3, 3") ] },
  // PS5 3: fältet F.
  "M0068M_seminarie_PS5_u3": { app: "3d", dolda: delar3("F"), kommandon: [
    ...f3("F", "0", "x - 3z", "y", true), ...vy3("-3, -3, -3", "3, 3, 3") ] },
  // PS5 4: paraboloiden Y (s ≤ 2).
  "M0068M_seminarie_PS5_u4": { app: "3d", kommandon: [
    "Y = Surface(s cos(t), s sin(t), s^2, s, 0, 2, t, 0, 2π)", ...vy3("-3, -3, -0.5", "3, 3, 4.5") ] },
  // PS5 5: sadelytan Y över enhetsskivan.
  "M0068M_seminarie_PS5_u5": { app: "3d", kommandon: [
    "Y = Surface(u cos(v), u sin(v), u^2 cos(v) sin(v), u, 0, 1, v, 0, 2π)", ...vy3("-1.5, -1.5, -1", "1.5, 1.5, 1") ] },
  // PS5 6: halvsfären och fältet.
  "M0068M_seminarie_PS5_u6": { app: "3d", dolda: delar3("F"), kommandon: [
    sfar("Y", 1, "0"), ...f3("F", "x", "-z", "y", true, [-1.5, 1.5, 0.75], [0, 1.5, 0.75]), ...vy3("-2, -2, -0.5", "2, 2, 2") ] },
  // PS5 7: sfären och fältet.
  "M0068M_seminarie_PS5_u7": { app: "3d", dolda: delar3("F"), kommandon: [
    sfar("Y", 2, "-π / 2"), ...f3("F", "x^3", "-y^2 z", "y z^2 - 2x^2 z", true, [-3, 3, 1.5], [-3, 3, 1.5]), ...vy3("-4, -4, -3.5", "4, 4, 3.5") ] },
  // PS5 8: fältet, kurvan C (moturs sett uppifrån) och ytan Y som C är rand till.
  "M0068M_seminarie_PS5_u8": { app: "3d", dolda: [...delar3("F"), "R"], kommandon: [
    "Y = Surface(u cos(v), u sin(v), u^2 cos(v) sin(v), u, 0, 1, v, 0, 2π)",
    "C = Curve(cos(t), sin(t), cos(t) sin(t), t, 0, 2π)", "R = Vector(C(5.3), C(5.6))", "ShowLabel(R, false)",
    ...f3("F", "x z + y", "-(x + y z)", "y^2 - x^2", true, [-1.5, 1.5, 0.75], [-1, 1, 1]), ...vy3("-2, -2, -1.5", "2, 2, 1.5") ] },
});
})();
