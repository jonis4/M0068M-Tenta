// Härledningar ur uppgiftsdatan (AI/backend.md §4). Ren logik utan DOM, så att den går att testa i Node
// (test/test_bank.js). Datan ändras aldrig, allt räknas fram när det behövs.
(function (global) {
  "use strict";

  const B = global.UPPGIFTSBANK;
  const K = global.KURSDATA || null;   // saknas den visas inte "I boken"

  // ---------- Konstanter (beslut 2026-12-19) ----------
  // Treemapen: hur mycket en uppgift väger för sitt kapitel.
  const VIKT_KATEGORI = { stromberg: 3 };   // alla andra kategorier: 1
  const VIKT_ROLL = { huvud: 1, ocksa: 0.5 };
  // Den enda statusskalan på sidan: ej gjord 0, inte klarad 0, med hjälp 1, själv 3.
  // "Inte klarad" (beslut 2026-12-19) ger inga poäng: ett misslyckat försök gör en inte mer redo,
  // men det syns för sig och sådana uppgifter väljs först när man övar.
  // Ordningen här är knapparnas ordning och tangenterna 1 2 3.
  const POANG_STATUS = { inteklarad: 0, hjalp: 1, sjalv: 3 };
  const MAX_POANG = 3;
  const STATUSNAMN = { inteklarad: "Inte klarad", hjalp: "Gjord med hjälp", sjalv: "Gjord själv" };
  const PLATSER = [1, 2, 3, 4, 5, 6];

  const uppgift = (id) => B.uppgifter[id];
  const tillfalle = (id) => B.tillfallen[id];
  const kategori = (id) => B.kategorier.find((k) => k.id === id);

  // Visningsregeln: <fält>_visning_md om det finns, annars <fält>_md.
  function visa(obj, falt) {
    if (!obj) return null;
    const v = obj[falt + "_visning_md"];
    return v != null ? v : obj[falt + "_md"];
  }

  // Uppgiftstexten som den visas: hela text_md. Databasens visningsrättelser på deluppgifter
  // (text_visning_md) gäller deluppgiftens text visad för sig, utan markören; i hela texten står
  // fetstilen redan rätt (**a) dubbelintegralen**), och en rättelse här skulle förstöra den.
  const uppgiftText = (u) => u.uppgift.text_md;

  // "Så vill Thomas ha det" (databas/dokumentation/sa-vill-thomas.md): avsnitten för uppgiftens typer.
  // Varje avsnitt börjar med "## Rubrik" och raden "Typer: `id`, …". Allmänt tas med när minst ett
  // typavsnitt passar. Inget passar: tom lista, och rutan visas inte (layout.md §5).
  let _thomas = null;
  function lasThomas() {
    if (!_thomas) {
      const d = B.dokumentation.find((x) => x.id === "sa-vill-thomas");
      _thomas = !d ? [] : d.text_markdown.split(/^## /m).slice(1).map((del) => {
        const rader = del.replace(/\n---\s*$/, "").trim().split("\n");
        const typrad = rader.find((r) => r.startsWith("Typer:"));
        if (!typrad) return null;
        return { rubrik: rader[0].trim(), typer: typrad === "Typer: alla" ? "alla" : [...typrad.matchAll(/`([a-z0-9-]+)`/g)].map((m) => m[1]),
                 text_md: rader.slice(1).filter((r) => r !== typrad).join("\n").trim() };
      }).filter(Boolean);
    }
    return _thomas;
  }
  // S8: det allmänna (Typer: alla) visas under Strategi, inte i varje uppgift.
  const thomasAllmant = () => lasThomas().filter((a) => a.typer === "alla");
  function thomasAvsnitt(u) {
    lasThomas();
    const typer = u.klassificering.uppgiftstyper;
    const passar = _thomas.filter((a) => a.typer !== "alla" && a.typer.some((t) => typer.includes(t)));
    return passar.length ? _thomas.filter((a) => a.typer === "alla").concat(passar) : [];
  }

  // ---------- Kapitel ----------
  const kapitelInfo = new Map(B.taxonomi.kapitel.map((k) => [k.id, k]));
  const kursKapitel = new Map(K ? K.kapitel.map((k) => [k.id, k]) : []);
  const modulNamn = new Map(K ? K.moduler.map((m) => [m.id, m.namn]) : []);

  // Uppgifterna i ett kapitel: huvud först, sedan också. Ordningen är bankens.
  function kapitelUppgifter(kid) {
    const p = B.perKapitel[kid] || { huvud: [], ocksa: [] };
    return { huvud: p.huvud.slice(), ocksa: p.ocksa.slice() };
  }
  // Vilka deluppgifter kapitlet gäller i en uppgift (tom lista = hela uppgiften).
  function kapitelDelar(uid, kid) {
    const k = uppgift(uid).klassificering.kapitel.find((c) => c.id === kid);
    return k ? (k.delar || []) : [];
  }

  const ursprungsvikt = (u) => VIKT_KATEGORI[u.kategori] || 1;

  // Kapitlets vikt = Σ ursprungsvikt × rollvikt över alla uppgifter som har kapitlet.
  function kapitelVikter() {
    const v = {};
    for (const k of B.taxonomi.kapitel) v[k.id] = 0;
    for (const u of Object.values(B.uppgifter)) {
      for (const c of u.klassificering.kapitel) v[c.id] += ursprungsvikt(u) * VIKT_ROLL[c.roll];
    }
    return v;
  }

  // Treemapens grupper: moduler i kursens ordning, kapitel med vikt > 0 inuti.
  // Kapitel utan modul (15.7 finns inte i kursverktyget) samlas i en egen grupp sist.
  function modulgrupper() {
    const v = kapitelVikter();
    const grupper = new Map();
    for (const k of B.taxonomi.kapitel) {
      if (!v[k.id]) continue;
      const mid = k.modul || "utanfor";
      if (!grupper.has(mid)) grupper.set(mid, { id: mid, namn: k.modul ? (modulNamn.get(k.modul) || k.modul) : "Utanför kursens moduler", kapitel: [], vikt: 0 });
      const g = grupper.get(mid);
      g.kapitel.push({ id: k.id, titel: k.titel, vikt: v[k.id] });
      g.vikt += v[k.id];
    }
    return [...grupper.values()];
  }
  const kapitelUtanUppgifter = () => { const v = kapitelVikter(); return B.taxonomi.kapitel.filter((k) => !v[k.id]).map((k) => k.id); };

  // "I boken": sida och rekommenderade uppgifter ur kursverktyget, eller null.
  const iBoken = (kid) => kursKapitel.get(kid) || null;

  // ---------- Status → andel ----------
  // status(uid) ger "inteklarad", "hjalp", "sjalv" eller null. Andel = Σ poäng / (3 × antal), 0–1.
  function andel(uids, status) {
    if (!uids.length) return 0;
    let s = 0;
    for (const id of uids) s += POANG_STATUS[status(id)] || 0;
    return s / (MAX_POANG * uids.length);
  }
  function rakna(uids, status) {
    const r = { sjalv: 0, hjalp: 0, inteklarad: 0, ej: 0 };
    for (const id of uids) { const s = status(id); r[s in POANG_STATUS ? s : "ej"]++; }
    return r;
  }
  // Vad man övar först (beslut 2026-12-19, A): inte klarade, sedan ej gjorda, sedan med hjälp, sist själv.
  // Inom en grupp gäller listans ordning.
  const OVA_ORDNING = ["inteklarad", null, "hjalp", "sjalv"];
  const ovaGrupp = (s) => { const i = OVA_ORDNING.indexOf(s in POANG_STATUS ? s : null); return i; };
  function forstAttOva(uids, status) {
    for (const g of OVA_ORDNING) { const id = uids.find((x) => (status(x) in POANG_STATUS ? status(x) : null) === g); if (id) return id; }
    return uids[0] || null;
  }

  // ---------- Platsen på tentan (layout.md §4) ----------
  // Thomas och AI-tentorna: sitt nummer. Övriga: den plats där uppgiftens typer oftast står hos Thomas;
  // finns typerna inte hos Thomas, där de oftast står på AI-tentorna. Vid lika: lägst nummer.
  // Alternativa uppgifter (M0072M-uppgiften på maj-tentan) och typen "annat" räknas inte: de säger inget
  // om Thomas upplägg (rättat i S4, då drog "annat" två PS5-uppgifter till plats 6).
  function typraknare(kat) {
    const r = {};
    for (const u of Object.values(B.uppgifter)) {
      if (u.kategori !== kat || u.alternativ_till || !PLATSER.includes(u.nummer)) continue;
      for (const t of u.klassificering.uppgiftstyper) {
        if (t === "annat") continue;
        r[t] = r[t] || {};
        r[t][u.nummer] = (r[t][u.nummer] || 0) + 1;
      }
    }
    return r;
  }
  let _placering = null;
  function placeringar() {
    if (_placering) return _placering;
    const thomas = typraknare("stromberg"), ai = typraknare("ai-genererad");
    const basta = (typer, r) => {
      const sum = {};
      for (const t of typer) for (const [p, n] of Object.entries(r[t] || {})) sum[p] = (sum[p] || 0) + n;
      let best = null;
      for (const p of PLATSER) if (sum[p] && (best === null || sum[p] > sum[best])) best = p;
      return best;
    };
    const ut = {};
    for (const u of Object.values(B.uppgifter)) {
      if (u.kategori === "stromberg" || u.kategori === "ai-genererad") { ut[u.id] = { plats: u.nummer, grund: "nummer" }; continue; }
      const typer = u.klassificering.uppgiftstyper;
      let p = basta(typer, thomas);
      if (p) { ut[u.id] = { plats: p, grund: "typ-thomas" }; continue; }
      p = basta(typer, ai);
      ut[u.id] = p ? { plats: p, grund: "typ-ai" } : { plats: null, grund: "utanfor" };
    }
    return (_placering = ut);
  }
  const plats = (uid) => placeringar()[uid];
  // Uppgifterna på en plats (null = utanför), Thomas först, sedan AI, M0055M och seminarier.
  const KAT_ORDNING = ["stromberg", "ai-genererad", "m0055m", "problemseminarium"];
  function platsUppgifter(p) {
    const pl = placeringar();
    return Object.keys(pl).filter((id) => pl[id].plats === p)
      .sort((a, b) => KAT_ORDNING.indexOf(uppgift(a).kategori) - KAT_ORDNING.indexOf(uppgift(b).kategori) || ordning(a, b));
  }
  // Platsens namn (beslut S4): de typer som stått på platsen i minst två av Thomas tentor, flest först
  // räknat med Thomas 3 och AI-tentorna 1 (samma vikt som treemapen). Ingen typ två gånger: tom lista,
  // och vyn skriver "Varierar". Alternativa uppgifter och typen "annat" räknas inte.
  function platsTyper(p, antal = 2) {
    const tentor = {}, vikt = {};
    for (const id of platsUppgifter(p)) {
      const u = uppgift(id);
      if (u.alternativ_till || (u.kategori !== "stromberg" && u.kategori !== "ai-genererad")) continue;
      for (const t of u.klassificering.uppgiftstyper) {
        if (t === "annat") continue;
        vikt[t] = (vikt[t] || 0) + ursprungsvikt(u);
        if (u.kategori === "stromberg") (tentor[t] = tentor[t] || new Set()).add(u.tillfalle);
      }
    }
    return Object.keys(tentor).filter((t) => tentor[t].size >= 2)
      .sort((a, b) => vikt[b] - vikt[a] || a.localeCompare(b)).slice(0, antal).map(typNamn);
  }
  // Thomas egna uppgifter på platsen (inga alternativa), i datumordning.
  const platsThomas = (p) => platsUppgifter(p).filter((id) => uppgift(id).kategori === "stromberg" && !uppgift(id).alternativ_till);

  // Hur många av Thomas tentor som haft någon av uppgiftens typer på plats p (0–3).
  function thomasTraffar(uid, p) {
    const typer = uppgift(uid).klassificering.uppgiftstyper.filter((t) => t !== "annat");
    const tentor = new Set();
    for (const id of platsThomas(p)) if (uppgift(id).klassificering.uppgiftstyper.some((t) => typer.includes(t))) tentor.add(uppgift(id).tillfalle);
    return tentor.size;
  }
  // En ordagrann kopia av en annan uppgift (seminariet har kopierat sex M0055M-uppgifter).
  const arKopia = (uid) => !!(uppgift(uid).kopia && uppgift(uid).kopia.av);
  // Platsen i två delar (beslut 2026-12-19):
  //   karna: Thomas egna uppgifter, AI-tentorna och uppgifter vars typ stått på platsen i minst två av
  //          Thomas tentor. Bara kärnan räknas i stapeln, procenten och färgen.
  //   ocksa: "Kan också komma här": typen har stått där en gång, platsen kommer bara från AI-tentorna,
  //          eller en alternativ uppgift (M0072M).
  // Kopior visas inte, originalet står kvar. Utanför (p = null) har bara en kärna.
  function platsDelar(p) {
    const ids = platsUppgifter(p).filter((id) => !arKopia(id));
    if (p === null) return { karna: ids, ocksa: [] };
    const iKarnan = (id) => {
      const u = uppgift(id);
      if (u.alternativ_till) return false;
      if (u.kategori === "stromberg" || u.kategori === "ai-genererad") return true;
      return thomasTraffar(id, p) >= 2;
    };
    return { karna: ids.filter(iKarnan), ocksa: ids.filter((id) => !iKarnan(id)) };
  }

  // ---------- Tentaläget (layout.md §6) ----------
  // Slumpa en tenta: en uppgift per plats 1–6 ur platsens kärna (samma uppgifter som stapeln räknar).
  // Ordningen är OVA_ORDNING: inte klarade, ej gjorda, med hjälp, själv. rnd: () => [0, 1), utbytbar i test.
  function slumpaTenta(status, rnd = Math.random) {
    return PLATSER.map((p) => {
      const pool = platsDelar(p).karna;
      const basta = Math.min(...pool.map((id) => ovaGrupp(status(id))));
      const val = pool.filter((id) => ovaGrupp(status(id)) === basta);
      return val[Math.floor(rnd() * val.length)];
    });
  }
  // Betyget för en poängsumma, ur tillfällets betygsgränser ([{betyg, fran, till}]). Under lägsta gränsen: "U".
  // Inga gränser: null (sidan visar då bara poängen).
  function betyg(summa, granser) {
    if (!granser || !granser.length) return null;
    const over = granser.filter((g) => summa >= g.fran).sort((a, b) => b.fran - a.fran);
    return over.length ? over[0].betyg : "U";
  }
  // Thomas tentor som har betygsgränser (för jämförelseraden när en tenta saknar egna).
  const thomasGranser = () => Object.values(B.tillfallen).filter((t) => t.kategori === "stromberg" && t.betygsgranser && t.betygsgranser.length);

  // ---------- Namn och ordning ----------
  const typNamn = (t) => (B.taxonomi.uppgiftstyper.find((x) => x.id === t) || { namn: t }).namn;
  const knep = (id) => B.taxonomi.knep.find((x) => x.id === id) || null;
  const katOrdning = (kid) => (kategori(kid) || { ordning: 99 }).ordning;
  // Bankens ordning: kategori, tillfälle, nummer (uppgifterna ligger redan så i datan).
  const _index = new Map(Object.keys(B.uppgifter).map((id, i) => [id, i]));
  const ordning = (a, b) => _index.get(a) - _index.get(b);

  // Tillfällen per kategori, i kategorins ordning och sedan datum.
  function tillfallenPerKategori() {
    return B.kategorier.slice().sort((a, b) => a.ordning - b.ordning).map((k) => ({
      kategori: k,
      tillfallen: Object.values(B.tillfallen).filter((t) => t.kategori === k.id)
        .sort((a, b) => String(a.datum || a.id).localeCompare(String(b.datum || b.id)) || a.id.localeCompare(b.id)),
    }));
  }

  // ---------- Treemap (squarified, Bruls m.fl. 2000) ----------
  // poster: [{vikt, ...}], ruta: {x, y, b, h}. Ger nya objekt med x, y, b, h. Ytan är proportionell mot vikten.
  function treemap(poster, ruta) {
    const lista = poster.filter((p) => p.vikt > 0).slice().sort((a, b) => b.vikt - a.vikt);
    const total = lista.reduce((s, p) => s + p.vikt, 0);
    const ut = [];
    if (!total || ruta.b <= 0 || ruta.h <= 0) return ut;
    const skala = (ruta.b * ruta.h) / total;
    let { x, y, b, h } = ruta;
    let rad = [];
    const varst = (r, sida) => {
      const s = r.reduce((a, p) => a + p.vikt * skala, 0);
      let max = 0;
      for (const p of r) { const a = p.vikt * skala; max = Math.max(max, (sida * sida * a) / (s * s), (s * s) / (sida * sida * a)); }
      return max;
    };
    const lagg = (r) => {
      const s = r.reduce((a, p) => a + p.vikt * skala, 0);
      if (b >= h) {           // raden blir en kolumn till vänster
        const bredd = s / h; let yy = y;
        for (const p of r) { const hh = (p.vikt * skala) / bredd; ut.push(Object.assign({}, p, { x, y: yy, b: bredd, h: hh })); yy += hh; }
        x += bredd; b -= bredd;
      } else {                // raden blir en rad överst
        const hojd = s / b; let xx = x;
        for (const p of r) { const bb = (p.vikt * skala) / hojd; ut.push(Object.assign({}, p, { x: xx, y, b: bb, h: hojd })); xx += bb; }
        y += hojd; h -= hojd;
      }
    };
    for (const p of lista) {
      const sida = Math.min(b, h);
      if (!rad.length || varst(rad.concat(p), sida) <= varst(rad, sida)) rad.push(p);
      else { lagg(rad); rad = [p]; }
    }
    if (rad.length) lagg(rad);
    return ut;
  }

  global.Bank = {
    data: B, kurs: K,
    VIKT_KATEGORI, VIKT_ROLL, POANG_STATUS, MAX_POANG, STATUSNAMN, PLATSER,
    uppgift, tillfalle, kategori, visa, uppgiftText, thomasAvsnitt, thomasAllmant,
    kapitelInfo: (kid) => kapitelInfo.get(kid), kapitelUppgifter, kapitelDelar, kapitelVikter, modulgrupper, kapitelUtanUppgifter, iBoken,
    andel, rakna, forstAttOva,
    placeringar, plats, platsUppgifter, platsTyper, platsThomas, platsDelar, thomasTraffar, arKopia,
    slumpaTenta, betyg, thomasGranser,
    typNamn, knep, katOrdning, ordning, tillfallenPerKategori,
    treemap,
  };
})(typeof window !== "undefined" ? window : globalThis);
