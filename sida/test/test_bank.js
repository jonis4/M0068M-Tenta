// Testar js/bank.js mot den riktiga datan (AI/backend.md §6). Kör: node sida/test/test_bank.js
"use strict";
const path = require("path");
const ROT = path.resolve(__dirname, "..", "..");
global.window = global;
require(path.join(ROT, "dist", "uppgiftsbank.js"));
try { require(path.join(ROT, "dist", "kursdata.js")); } catch (e) { /* valfri */ }
require(path.join(ROT, "sida", "js", "bank.js"));
const B = window.UPPGIFTSBANK, Bank = window.Bank;

let fel = 0;
const ok = (villkor, text) => { if (!villkor) { fel++; console.log("FEL  " + text); } else console.log("OK   " + text); };
const nara = (a, b) => Math.abs(a - b) < 1e-9;

// 1. Vikterna: summan av kapitelvikterna = Σ över uppgifter och deras kapitel, räknat på nytt här.
const v = Bank.kapitelVikter();
let forvantat = 0;
for (const u of Object.values(B.uppgifter)) for (const c of u.klassificering.kapitel)
  forvantat += (u.kategori === "stromberg" ? 3 : 1) * (c.roll === "huvud" ? 1 : 0.5);
const summa = Object.values(v).reduce((a, b) => a + b, 0);
ok(nara(summa, forvantat), `kapitelvikter summerar till ${summa} (väntat ${forvantat})`);

// 2. Varje kapitel har en ruta i en modul eller står på raden "Inga uppgifter", aldrig båda.
const iTreemap = Bank.modulgrupper().flatMap((g) => g.kapitel.map((k) => k.id));
const utan = Bank.kapitelUtanUppgifter();
ok(iTreemap.length + utan.length === B.taxonomi.kapitel.length && !iTreemap.some((k) => utan.includes(k)),
  `${iTreemap.length} kapitel i treemapen + ${utan.length} utan uppgifter (${utan.join(", ")}) = ${B.taxonomi.kapitel.length}`);
for (const kid of Object.keys(B.perKapitel)) {
  const p = B.perKapitel[kid];
  if ((p.huvud.length + p.ocksa.length > 0) !== iTreemap.includes(kid)) { ok(false, `perKapitel ${kid} och treemapen är oense`); }
}

// 3. Treemapen: ytorna är proportionella mot vikten, och rutorna täcker hela ytan utan överlapp.
const ruta = { x: 0, y: 0, b: 800, h: 500 };
const grupper = Bank.modulgrupper();
const g = Bank.treemap(grupper, ruta);
const totalVikt = grupper.reduce((s, x) => s + x.vikt, 0);
ok(g.length === grupper.length && g.every((r) => nara(r.b * r.h, (r.vikt / totalVikt) * 800 * 500)),
  `${g.length} modulrutor, ytan proportionell mot vikten`);
let alla = [];
for (const r of g) alla = alla.concat(Bank.treemap(r.kapitel, r));
ok(nara(alla.reduce((s, r) => s + r.b * r.h, 0), 800 * 500), `${alla.length} kapitelrutor täcker hela ytan`);
let overlapp = 0;
for (let i = 0; i < alla.length; i++) for (let j = i + 1; j < alla.length; j++) {
  const a = alla[i], b = alla[j];
  const ox = Math.min(a.x + a.b, b.x + b.b) - Math.max(a.x, b.x), oy = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
  if (ox > 1e-6 && oy > 1e-6) overlapp++;
}
ok(overlapp === 0, "inga rutor överlappar");
ok(alla.every((r) => r.x >= -1e-6 && r.y >= -1e-6 && r.x + r.b <= 800 + 1e-6 && r.y + r.h <= 500 + 1e-6), "alla rutor ligger inom ytan");

// 4. Platsen på tentan: varje uppgift har exakt en plats 1–6 eller står utanför.
const pl = Bank.placeringar();
ok(Object.keys(pl).length === Object.keys(B.uppgifter).length, `${Object.keys(pl).length} uppgifter har en placering`);
const perGrund = {};
for (const p of Object.values(pl)) perGrund[p.grund] = (perGrund[p.grund] || 0) + 1;
ok(Object.values(pl).every((p) => p.plats === null || Bank.PLATSER.includes(p.plats)), "alla platser är 1–6 eller utanför: " + JSON.stringify(perGrund));
const summaPlatser = Bank.PLATSER.reduce((s, p) => s + Bank.platsUppgifter(p).length, 0) + Bank.platsUppgifter(null).length;
ok(summaPlatser === Object.keys(B.uppgifter).length, `platslistorna innehåller varje uppgift en gång (${summaPlatser})`);
ok(Object.values(B.uppgifter).filter((u) => u.kategori === "stromberg").every((u) => pl[u.id].plats === u.nummer), "Thomas uppgifter står på sitt nummer");
for (const p of Bank.PLATSER) console.log(`     plats ${p}: ${Bank.platsUppgifter(p).length} uppgifter · ${Bank.platsTyper(p).join(", ")}`);
console.log(`     utanför: ${Bank.platsUppgifter(null).join(", ") || "inga"}`);
// Platsens namn: bara typer som stått på platsen i minst två av Thomas tentor (räknat oberoende här).
{
  const fel = [];
  for (const p of Bank.PLATSER) {
    const tentor = {};
    for (const u of Object.values(Bank.data.uppgifter)) {
      if (u.kategori !== "stromberg" || u.alternativ_till || u.nummer !== p) continue;
      for (const t of u.klassificering.uppgiftstyper) if (t !== "annat") (tentor[t] = tentor[t] || new Set()).add(u.tillfalle);
    }
    const tillatna = Object.keys(tentor).filter((t) => tentor[t].size >= 2).map(Bank.typNamn);
    const namn = Bank.platsTyper(p, 99);
    if (namn.length !== tillatna.length || namn.some((n) => !tillatna.includes(n))) fel.push(p + ": " + namn.join("/") + " ≠ " + tillatna.join("/"));
  }
  ok(!fel.length, "platsens namn = typer som stått där i minst två av Thomas tentor" + (fel.length ? " " + fel.join("; ") : ""));
  ok(Bank.platsThomas(6).length === 3 && Bank.platsThomas(6).every((id) => !Bank.uppgift(id).alternativ_till), "plats 6 hos Thomas: tre uppgifter, inte M0072M-alternativet");
  // Platsens delar räknade oberoende: kärna = Thomas (ej alternativ), AI, eller typ hos Thomas på platsen i ≥2 tentor.
  const U = Bank.data.uppgifter, fel2 = [];
  let kopiorBort = 0;
  for (const p of Bank.PLATSER) {
    const d = Bank.platsDelar(p), alla = Bank.platsUppgifter(p);
    for (const id of alla) {
      const u = U[id];
      if (u.kopia && u.kopia.av) { kopiorBort++; if (d.karna.includes(id) || d.ocksa.includes(id)) fel2.push(id + " kopia visas"); continue; }
      const tentor = new Set(Object.values(U).filter((t) => t.kategori === "stromberg" && !t.alternativ_till && t.nummer === p
        && t.klassificering.uppgiftstyper.some((x) => x !== "annat" && u.klassificering.uppgiftstyper.includes(x))).map((t) => t.tillfalle));
      const karna = !u.alternativ_till && (u.kategori === "stromberg" || u.kategori === "ai-genererad" || tentor.size >= 2);
      if (karna !== d.karna.includes(id) || karna === d.ocksa.includes(id)) fel2.push(id + " på plats " + p);
    }
  }
  ok(!fel2.length, "platsens delar (kärna / kan också komma) stämmer på alla uppgifter" + (fel2.length ? ": " + fel2.join(", ") : ""));
  ok(kopiorBort === 5, "5 kopior på plats 1–6 visas inte (den sjätte står under Utanför): " + kopiorBort);
  ok(!Object.values(U).some((u) => u.kategori !== "stromberg" && u.kategori !== "ai-genererad" && u.klassificering.uppgiftstyper.every((t) => t === "annat") && Bank.plats(u.id).plats !== null),
    "ingen uppgift får plats bara genom typen annat");
  console.log("     kärna / kan också komma: " + Bank.PLATSER.map((p) => p + ": " + Bank.platsDelar(p).karna.length + "/" + Bank.platsDelar(p).ocksa.length).join(", "));
}

// 5. Andelen: 0 utan status, 1 när allt är gjort själv, 1/3 när allt är gjort med hjälp.
const ids = B.perKapitel["15.5"].huvud.concat(B.perKapitel["15.5"].ocksa);
ok(Bank.andel(ids, () => null) === 0 && Bank.andel(ids, () => "sjalv") === 1 && nara(Bank.andel(ids, () => "hjalp"), 1 / 3),
  "andel: 0 / 1 / 1/3");

// 6. Visningsregeln och kursdatan.
const vr = B.meta.visningsrattelser[0];
ok(Bank.visa(B.uppgifter[vr.uppgift].uppgift.deluppgifter[0], "text") === B.uppgifter[vr.uppgift].uppgift.deluppgifter[0].text_visning_md, "visa() väljer _visning_md");
if (window.KURSDATA) ok(Bank.iBoken("13.9") && Bank.iBoken("13.9").sida > 0, "I boken: 13.9 s. " + (Bank.iBoken("13.9") || {}).sida);

// 7. Uppgiftstexten visas hel, och ingen uppgiftstext får lösa ** efter renderingen (fetstil som inte matchar).
global.katex = require(path.join(ROT, "sida", "vendor", "katex", "katex.min.js"));
require(path.join(ROT, "sida", "js", "text.js"));
const utanMatte = (h) => h.replace(/<span class="katex[\s\S]*?<\/annotation>/g, "");
const losaStjarnor = Object.values(B.uppgifter).filter((u) => utanMatte(window.Format.formatera(Bank.uppgiftText(u), null, u.id)).includes("**")).map((u) => u.id);
ok(Object.values(B.uppgifter).every((u) => Bank.uppgiftText(u) === u.uppgift.text_md) && losaStjarnor.length === 0,
  "uppgiftstexterna visas hela, inga lösa ** efter renderingen" + (losaStjarnor.length ? ": " + losaStjarnor.join(", ") : ""));

// 8. Så vill Thomas ha det: rätt avsnitt per typ, inget för typer utan avsnitt.
const rub = (id) => Bank.thomasAvsnitt(B.uppgifter[id]).map((a) => a.rubrik);
ok(JSON.stringify(rub("M0068M_2026-05-29_u1")) === JSON.stringify(["Allmänt", "Största och minsta värde på kompakt område"]), "Thomas-avsnitt maj u1: " + rub("M0068M_2026-05-29_u1").join(" + "));
const lagrange = Object.values(B.uppgifter).find((u) => u.klassificering.uppgiftstyper.length === 1 && u.klassificering.uppgiftstyper[0] === "lagrange-bivillkor");
ok(lagrange && rub(lagrange.id).length === 0, "Thomas-avsnitt saknas för en ren Lagrange-uppgift (" + (lagrange && lagrange.id) + ")");
const medAvsnitt = Object.values(B.uppgifter).filter((u) => Bank.thomasAvsnitt(u).length).length;
console.log(`     ${medAvsnitt} av ${Object.keys(B.uppgifter).length} uppgifter får rutan Så vill Thomas ha det`);


// ---------- Tentaläget ----------
{
  // Slumpa: en uppgift per plats ur kärnan; ej gjorda före gjorda med hjälp före gjorda själv.
  let fro = 1; const rnd = () => { fro = (fro * 16807) % 2147483647; return (fro - 1) / 2147483646; };
  const ingen = () => null;
  let felS = [];
  for (let n = 0; n < 200; n++) {
    const t = Bank.slumpaTenta(ingen, rnd);
    t.forEach((id, i) => { if (!Bank.platsDelar(i + 1).karna.includes(id)) felS.push(id + " plats " + (i + 1)); });
    if (t.length !== 6 || new Set(t).size !== 6) felS.push("längd " + t.length);
  }
  ok(!felS.length, "slumpad tenta: 6 olika uppgifter, var och en ur sin plats kärna (200 dragningar)" + (felS.length ? " " + felS.slice(0, 3).join(", ") : ""));
  // Allt på plats 1 utom en gjort själv, en med hjälp: den ogjorda väljs alltid.
  const k1 = Bank.platsDelar(1).karna, ogjord = k1[0], hjalp = k1[1];
  const st = (id) => (id === ogjord ? null : id === hjalp ? "hjalp" : "sjalv");
  ok(Array.from({ length: 50 }, () => Bank.slumpaTenta(st, rnd)[0]).every((id) => id === ogjord), "slumpad tenta: den enda ogjorda uppgiften på plats 1 väljs alltid");
  const st2 = (id) => (id === hjalp ? "hjalp" : "sjalv");
  ok(Array.from({ length: 50 }, () => Bank.slumpaTenta(st2, rnd)[0]).every((id) => id === hjalp), "slumpad tenta: allt gjort, då väljs den gjorda med hjälp före de gjorda själv");
  const sjalvAllt = () => "sjalv";
  ok(Bank.slumpaTenta(sjalvAllt, rnd).every(Boolean), "slumpad tenta: allt gjort själv ger ändå en uppgift per plats");
  // Betyg ur aug-tentans gränser (3 från 14, 4 från 20, 5 från 25).
  const g = Bank.tillfalle("M0068M_2026-08-27").betygsgranser;
  ok(Bank.betyg(13.5, g) === "U" && Bank.betyg(14, g) === "3" && Bank.betyg(19.5, g) === "3" && Bank.betyg(20, g) === "4" && Bank.betyg(25, g) === "5" && Bank.betyg(30, g) === "5",
    "betyg: 13,5 U · 14 3 · 19,5 3 · 20 4 · 25 5 · 30 5");
  ok(Bank.betyg(20, []) === null && Bank.betyg(20, null) === null, "betyg: inga gränser ger inget betyg");
  ok(Bank.thomasGranser().map((t) => t.id).join(",") === "M0068M_2026-08-27,M0068M_2026-10-20" || Bank.thomasGranser().map((t) => t.id).sort().join(",") === "M0068M_2026-08-27,M0068M_2026-10-20",
    "Thomas tentor med betygsgränser: aug och okt (maj saknar dem)");
}

// ---------- Inte klarad (beslut 2026-12-19): 0 poäng, räknas för sig, övas först ----------
{
  const ids = Bank.platsDelar(2).karna.slice(0, 6);
  ok(Bank.andel(ids, () => "inteklarad") === 0, "inte klarad ger 0 poäng (andel 0)");
  const st = (id) => ["inteklarad", "hjalp", "sjalv", null, "inteklarad", "okänd"][ids.indexOf(id)];
  const r = Bank.rakna(ids, st);
  ok(r.inteklarad === 2 && r.hjalp === 1 && r.sjalv === 1 && r.ej === 2, "rakna: 2 inte klarade, 1 med hjälp, 1 själv, 2 ej gjorda (okänd status räknas som ej gjord): " + JSON.stringify(r));
  ok(Bank.forstAttOva(ids, st) === ids[0], "öva först: den första inte klarade");
  ok(Bank.forstAttOva(ids, (id) => (id === ids[3] ? null : "sjalv")) === ids[3], "öva först: utan inte klarade, den ej gjorda");
  ok(Bank.forstAttOva(ids, (id) => (id === ids[2] ? "hjalp" : "sjalv")) === ids[2], "öva först: allt gjort, den med hjälp före själv");
  ok(Bank.forstAttOva(ids, () => "sjalv") === ids[0] && Bank.forstAttOva([], () => null) === null, "öva först: allt själv ger den första, tom lista ger null");
  let fro = 7; const rnd = () => { fro = (fro * 16807) % 2147483647; return (fro - 1) / 2147483646; };
  const k1 = Bank.platsDelar(1).karna;
  const st2 = (id) => (id === k1[2] ? "inteklarad" : id === k1[3] ? null : "sjalv");
  ok(Array.from({ length: 50 }, () => Bank.slumpaTenta(st2, rnd)[0]).every((id) => id === k1[2]), "slumpad tenta: den inte klarade väljs före den ej gjorda (ordning A)");
  ok(Object.keys(Bank.STATUSNAMN).join(",") === "inteklarad,hjalp,sjalv", "knapparnas ordning: Inte klarad, Gjord med hjälp, Gjord själv (tangent 1 2 3)");
}
console.log(fel ? `\n${fel} FEL` : "\nAlla test OK");
process.exit(fel ? 1 : 0);
