// Kursens moduler och tentadag ur dist/kursdata.js (kursverktygets kurs.json), för tidslinjen på Hem. Modulernas
// datum räknas ur föreläsningarna, men föreläsningarna visas inte (Jonatan 2026-12-19).
// Dagens datum kan sättas med window.PROTO_IDAG = "2026-12-01" (test).
(function () {
  "use strict";
  const K = window.KURSDATA || {};
  const DAG = 86400000;
  const VECKODAG = ["sön", "mån", "tis", "ons", "tor", "fre", "lör"];
  const MANAD = ["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep", "okt", "nov", "dec"];

  const datum = (s) => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d); };
  function idag() {
    if (window.PROTO_IDAG) return datum(window.PROTO_IDAG);
    const n = new Date(); return new Date(n.getFullYear(), n.getMonth(), n.getDate());
  }
  const dagar = (a, b) => Math.round((b - a) / DAG);
  const kort = (d) => d.getDate() + " " + MANAD[d.getMonth()];
  const medDag = (d) => VECKODAG[d.getDay()] + " " + kort(d);
  const modulNamn = new Map((K.moduler || []).map((m) => [m.id, m.namn]));
  const pass = (K.forelasningar || []).map((f) => Object.assign({}, f, { dag: datum(f.datum), modulnamn: modulNamn.get(f.modul) || f.modul }))
    .sort((a, b) => a.dag - b.dag || a.start.localeCompare(b.start));
  const tenta = K.kurs && K.kurs.tenta ? datum(K.kurs.tenta) : null;

  // Modulerna i den ordning de kommer, från första föreläsningen till dagen före nästa moduls (sista: till tentan).
  function moduler() {
    const ut = [];
    for (const p of pass) {
      const m = ut[ut.length - 1];
      if (m && m.id === p.modul) { m.pass.push(p); continue; }
      ut.push({ id: p.modul, namn: p.modulnamn, start: p.dag, pass: [p] });
    }
    ut.forEach((m, i) => { m.slut = ut[i + 1] ? ut[i + 1].start : (tenta || m.pass[m.pass.length - 1].dag); });
    return ut;
  }

  // Svenska helgdagar (lagen 1989:253) för tidslinjen (Jonatan 2026-12-20: "visa alla helger samt röda dagar").
  // Söndagar räknas som helg, inte som röd dag. Jul-, nyårs-, påsk- och midsommarafton är inga röda dagar enligt lagen;
  // de returneras som "afton" och visas som helg.
  function pask(ar) {   // påskdagen, anonym gregoriansk algoritm
    const a = ar % 19, b = Math.floor(ar / 100), c = ar % 100, d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25);
    const g = Math.floor((b - f + 1) / 3), hh = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4;
    const l = (32 + 2 * e + 2 * i - hh - k) % 7, m = Math.floor((a + 11 * hh + 22 * l) / 451);
    const man = Math.floor((hh + l - 7 * m + 114) / 31), dag = ((hh + l - 7 * m + 114) % 31) + 1;
    return new Date(ar, man - 1, dag);
  }
  const plus = (d, n) => new Date(d.getFullYear(), d.getMonth(), d.getDate() + n);
  const lordagMellan = (ar, man, fran) => { for (let n = 0; n < 7; n++) { const d = new Date(ar, man, fran + n); if (d.getDay() === 6) return d; } };
  const helgCache = new Map();
  function helgdagarAr(ar) {
    if (helgCache.has(ar)) return helgCache.get(ar);
    const p = pask(ar), mids = lordagMellan(ar, 5, 20), helgon = lordagMellan(ar, 9, 31);
    const lista = [
      [new Date(ar, 0, 1), "rod", "nyårsdagen"], [new Date(ar, 0, 6), "rod", "trettondedag jul"],
      [plus(p, -2), "rod", "långfredagen"], [plus(p, -1), "afton", "påskafton"], [p, "rod", "påskdagen"], [plus(p, 1), "rod", "annandag påsk"],
      [new Date(ar, 4, 1), "rod", "första maj"], [plus(p, 39), "rod", "Kristi himmelsfärds dag"], [plus(p, 49), "rod", "pingstdagen"],
      [new Date(ar, 5, 6), "rod", "nationaldagen"], [plus(mids, -1), "afton", "midsommarafton"], [mids, "rod", "midsommardagen"],
      [helgon, "rod", "alla helgons dag"], [new Date(ar, 11, 24), "afton", "julafton"], [new Date(ar, 11, 25), "rod", "juldagen"],
      [new Date(ar, 11, 26), "rod", "annandag jul"], [new Date(ar, 11, 31), "afton", "nyårsafton"],
    ];
    const ut = new Map(lista.map(([d, typ, namn]) => [d.getMonth() * 100 + d.getDate(), { typ, namn }]));
    helgCache.set(ar, ut); return ut;
  }
  // { typ: "rod" | "afton" | "helg" | "vardag", namn }
  function dagtyp(d) {
    const x = helgdagarAr(d.getFullYear()).get(d.getMonth() * 100 + d.getDate());
    if (x) return x;
    return d.getDay() === 0 || d.getDay() === 6 ? { typ: "helg", namn: d.getDay() === 6 ? "lördag" : "söndag" } : { typ: "vardag", namn: "" };
  }
  function vecka(d) {   // ISO-vecka
    const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
    t.setUTCDate(t.getUTCDate() + 4 - (t.getUTCDay() || 7));
    return Math.ceil(((t - Date.UTC(t.getUTCFullYear(), 0, 1)) / DAG + 1) / 7);
  }

  window.Kurs = { tenta, moduler, idag, dagar, kort, medDag, plus, dagtyp, vecka, finns: pass.length > 0 && !!tenta };
})();
