// Användardata (AI/backend.md §3): status och bokmärken per uppgifts-id, sparad i localStorage.
// Bygger på M0067M-sidans status.js. Skillnader: egen nyckel, en enda statusskala (ingen "sitter"),
// och sparläget (senast sparad, fel) som sidfoten visar. Allt läs/skriv ligger i try/catch: utan
// localStorage fungerar sidan ändå, men det man fyller i finns bara kvar tills fliken stängs.
(function () {
  "use strict";

  const NYCKEL = "m0068m.tentasida.status.v1";
  const APP = "m0068m-tentasida";
  const STATUSAR = Bank.STATUSNAMN;   // { inteklarad: "Inte klarad", hjalp: "Gjord med hjälp", sjalv: "Gjord själv" }

  // data.uppgifter[id] = { status, tid, historik: [{ status, tid }] }; status null = ej gjord.
  // data.sparade[id] = tid då uppgiften sparades (bokmärke).
  let data = { version: 1, uppgifter: {}, sparade: {} };
  const lage = { fel: null, senast: null };   // fel: "blockerad" | "full" | null
  let fore = null, foreTyp = null, foreTid = 0;   // för Ångra efter rensa/import (15 s)
  const lyssnare = [], franAnnanFlik = [];
  const meddela = (l) => l.forEach((f) => { try { f(); } catch (e) { console.error(e); } });

  function las() {
    try {
      const r = localStorage.getItem(NYCKEL);
      if (!r) return;
      const d = JSON.parse(r);
      if (d && typeof d.uppgifter === "object") {
        data = { version: 1, uppgifter: d.uppgifter, sparade: d.sparade && typeof d.sparade === "object" ? d.sparade : {} };
      }
    } catch (e) { lage.fel = "blockerad"; }
  }
  function spara() {
    try {
      localStorage.setItem(NYCKEL, JSON.stringify(data));
      lage.fel = null; lage.senast = new Date();
    } catch (e) {
      lage.fel = e && e.name === "QuotaExceededError" ? "full" : "blockerad";
    }
    meddela(lyssnare);
  }

  // "inteklarad", "hjalp", "sjalv" eller null. Okända värden (t.ex. från en äldre fil) räknas som ej gjord.
  function status(id) {
    const p = data.uppgifter[id];
    return p && STATUSAR[p.status] ? p.status : null;
  }
  function satt(id, s) {
    if (s !== null && !STATUSAR[s]) throw new Error("Okänd status: " + s);
    las();   // en annan flik kan ha sparat sedan vi läste
    const tid = new Date().toISOString();
    const p = data.uppgifter[id] || { status: null, tid: null, historik: [] };
    p.status = s; p.tid = tid;
    p.historik = (p.historik || []).concat([{ status: s, tid }]);
    data.uppgifter[id] = p;
    spara();
  }
  // Klick på vald status tar bort den (tillbaka till ej gjord), som förut.
  const vaxla = (id, s) => satt(id, status(id) === s ? null : s);

  // ---------- Bokmärken ----------
  const arSparad = (id) => !!data.sparade[id];
  function vaxlaSparad(id) {
    las();
    if (data.sparade[id]) delete data.sparade[id]; else data.sparade[id] = new Date().toISOString();
    spara();
    return arSparad(id);
  }
  const sparadeIds = () => Object.keys(data.sparade).filter((id) => Bank.uppgift(id))
    .sort((a, b) => Date.parse(data.sparade[b]) - Date.parse(data.sparade[a]));

  // ---------- Export, import, rensa (S6 använder dem) ----------
  const exportera = () => ({ app: APP, version: 1, exporterad: new Date().toISOString(), uppgifter: data.uppgifter, sparade: data.sparade });
  function granska(obj) {
    if (!obj || obj.app !== APP || typeof obj.uppgifter !== "object") return { ok: false, fel: "Filen är inte en export från den här sidan." };
    const ut = {};
    for (const [id, p] of Object.entries(obj.uppgifter)) {
      if (!p || (p.status !== null && !STATUSAR[p.status]) || isNaN(Date.parse(p.tid))) return { ok: false, fel: "Ogiltig post för " + id + " i filen." };
      ut[id] = { status: p.status, tid: p.tid, historik: Array.isArray(p.historik) ? p.historik : [] };
    }
    const sparade = {};
    if (obj.sparade && typeof obj.sparade === "object") for (const [id, t] of Object.entries(obj.sparade)) if (!isNaN(Date.parse(t))) sparade[id] = t;
    return { ok: true, uppgifter: ut, sparade, antal: Object.values(ut).filter((p) => p.status).length };
  }
  function ersatt(nytt, typ) { fore = data; foreTyp = typ; foreTid = Date.now(); data = nytt; spara(); }
  const ersattAllt = (uppgifter, sparade) => ersatt({ version: 1, uppgifter, sparade: sparade || {} }, "import");
  const rensa = () => ersatt({ version: 1, uppgifter: {}, sparade: {} }, "rensa");
  const kanAngra = () => !!fore && Date.now() - foreTid < 15000;
  function angra() { if (!kanAngra()) return false; data = fore; fore = null; spara(); return true; }

  window.addEventListener("storage", (e) => { if (e.key === NYCKEL) { las(); meddela(franAnnanFlik); } });

  las();
  window.Status = {
    STATUSAR, status, satt,
    // Schemat (Repetera): när statusen sattes, och alla uppgifter som har en status.
    tid: (id) => (data.uppgifter[id] && data.uppgifter[id].tid) || null,
    markerade: () => Object.keys(data.uppgifter).filter((id) => status(id)), vaxla, arSparad, vaxlaSparad, sparadeIds,
    exportera, granska, ersattAllt, rensa, kanAngra, angra,
    get angraTyp() { return foreTyp; }, get angraKvar() { return Math.max(0, 15000 - (Date.now() - foreTid)); },
    lage, vidAndring: (f) => lyssnare.push(f), vidAndringIAnnanFlik: (f) => franAnnanFlik.push(f),
  };
})();
