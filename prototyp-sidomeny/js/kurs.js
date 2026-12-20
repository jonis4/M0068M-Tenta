// Kursens datum ur dist/kursdata.js (kursverktygets kurs.json): föreläsningarna och tentadagen.
// Används av Hem (tidslinjen, schemarutan) och Schema. Dagens datum kan sättas med window.PROTO_IDAG = "2026-12-01" (test).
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
  function vecka(d) {   // ISO-vecka
    const t = new Date(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()));
    const n = t.getUTCDay() || 7;
    t.setUTCDate(t.getUTCDate() + 4 - n);
    const ar = new Date(Date.UTC(t.getUTCFullYear(), 0, 1));
    return Math.ceil(((t - ar) / DAG + 1) / 7);
  }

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
  // Pass som inte har varit (dagens räknas som kommande).
  const kommande = () => { const i = idag(); return pass.filter((p) => p.dag >= i); };

  window.Kurs = { pass, tenta, moduler, kommande, idag, dagar, kort, medDag, vecka, finns: pass.length > 0 && !!tenta };
})();
