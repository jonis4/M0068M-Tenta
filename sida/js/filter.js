// Filter på svårighet och uppgiftstyp, och ordning efter svårighet (layout.md §3.3, FUNKTIONER rad 46–47).
// Gäller listorna i alla tre sätten att visa och Nästa/Föregående i en uppgift. Valet sparas.
// Treemapens vikter och staplarnas procent påverkas inte.
(function () {
  "use strict";
  const { esc } = Delar;

  // Nivåer och typer som faktiskt finns i datan (inga tomma val, DESIGNLAG L6).
  const NIVAER = [...new Set(Object.values(Bank.data.uppgifter).map((u) => u.svarighet && u.svarighet.niva).filter(Boolean))].sort();
  const TYPER = Bank.data.taxonomi.uppgiftstyper
    .filter((t) => Object.values(Bank.data.uppgifter).some((u) => u.klassificering.uppgiftstyper.includes(t.id)))
    .slice().sort((a, b) => a.namn.localeCompare(b.namn, "sv"));

  const ORDNINGAR = [["kalla", "Som i källan"], ["latt", "Lättast först"], ["svar", "Svårast först"]];
  function las() {
    try {
      const f = JSON.parse(Delar.installning.las("filter", "{}"));
      return { niva: (f.niva || []).filter((n) => NIVAER.includes(n)), typer: (f.typer || []).filter((t) => TYPER.some((x) => x.id === t)),
        ordning: ORDNINGAR.some(([k]) => k === f.ordning) ? f.ordning : "kalla" };
    } catch (e) { return { niva: [], typer: [], ordning: "kalla" }; }
  }
  let f = las();
  const spara = () => Delar.installning.skriv("filter", JSON.stringify(f));

  const aktivt = () => f.niva.length > 0 || f.typer.length > 0;
  // En uppgift passar om den har en av de valda nivåerna (om några är valda) och en av de valda typerna.
  function passar(uid) {
    const u = Bank.uppgift(uid);
    if (f.niva.length && !(u.svarighet && f.niva.includes(u.svarighet.niva))) return false;
    if (f.typer.length && !u.klassificering.uppgiftstyper.some((t) => f.typer.includes(t))) return false;
    return true;
  }
  const filtrera = (ids) => (aktivt() ? ids.filter(passar) : ids);
  // Ordning efter svårighet. Stabil: lika svåra står kvar i källans ordning. Utan svårighet: sist.
  const niva = (id) => { const u = Bank.uppgift(id); return u.svarighet && u.svarighet.niva ? u.svarighet.niva : null; };
  function sortera(ids) {
    if (f.ordning === "kalla") return ids;
    const tecken = f.ordning === "latt" ? 1 : -1;
    return ids.map((id, i) => [id, i]).sort((a, b) => {
      const x = niva(a[0]), y = niva(b[0]);
      if (x === null || y === null) return (x === null) - (y === null) || a[1] - b[1];
      return tecken * (x - y) || a[1] - b[1];
    }).map(([id]) => id);
  }
  // Filtrera och ordna en lista. behall: ett id som alltid är med (uppgiften man står på).
  const ordna = (ids, behall) => sortera(aktivt() ? ids.filter((id) => id === behall || passar(id)) : ids);
  const sorterat = () => f.ordning !== "kalla";
  // "svårighet 3 och 4 · Gauss sats eller Greens sats"
  function text() {
    const d = [];
    if (f.niva.length) d.push("svårighet " + Delar.ochLista(f.niva.map(String)));
    if (f.typer.length) d.push(f.typer.map((t) => typNamn(TYPER.find((x) => x.id === t))).join(" eller "));
    if (sorterat()) d.push(ORDNINGAR.find(([k]) => k === f.ordning)[1].toLowerCase());
    return d.join(" · ");
  }

  // Filterraden: en knapp som öppnar en ruta ovanpå listan (Jonatan 2026-12-20: "borde va en overlay"), med det aktiva
  // filtret synligt i knappen och en rad som säger hur många som visas. Rutan stängs med Klar, Esc eller klick utanför;
  // den står kvar öppen när man väljer något i den (vyn ritas om). Öppet läge sparas inte mellan vyerna längre.
  // S8 (förslag 8): ids = listans uppgifter. Bara de nivåer och typer som finns i listan visas (plus de som är valda,
  // så att de går att välja bort); svårigheten som chili; "Annat (beskrivs i analysen)" heter "Annat".
  const typNamn = (t) => t.namn.replace(/\s*\(beskrivs i analysen\)/, "");
  function html(visas, av, ids) {
    const flik = (attr, varde, namn, vald, inre) => '<button type="button" class="flik" data-' + attr + '="' + esc(varde) + '" aria-pressed="' + vald + '"'
      + (inre ? ' aria-label="' + esc(namn) + '"' : "") + ">" + (inre || esc(namn)) + "</button>";
    const us = (ids || []).map(Bank.uppgift).filter(Boolean);
    const nivaer = ids ? NIVAER.filter((n) => f.niva.includes(n) || us.some((u) => u.svarighet && u.svarighet.niva === n)) : NIVAER;
    const typer = ids ? TYPER.filter((t) => f.typer.includes(t.id) || us.some((u) => u.klassificering.uppgiftstyper.includes(t.id))) : TYPER;
    const oppen = haOppen; haOppen = false;
    return '<details class="filter"' + (oppen ? " open" : "") + '><summary>Filter och ordning' + (aktivt() || sorterat() ? '<span class="filter-sammanfattning">: ' + esc(text()) + "</span>" : "") + "</summary>"
      + '<div class="filter-innehall"><p class="etikett">Ordning</p><div class="flikar">' + ORDNINGAR.map(([k, n]) => flik("ordning", k, n, f.ordning === k)).join("") + "</div>"
      + '<p class="etikett">Svårighet</p><div class="flikar">' + nivaer.map((n) => flik("niva", n, "Svårighet " + n, f.niva.includes(n), Delar.chili(n, 12))).join("") + "</div>"
      + '<p class="etikett">Uppgiftstyp</p><div class="flikar filter-typer">' + typer.map((t) => flik("typ", t.id, typNamn(t), f.typer.includes(t.id))).join("") + "</div>"
      + '<p class="filter-klar"><button type="button" class="knapp" data-filter-stang>Klar</button></p></div></details>'
      + (aktivt() ? '<p class="filter-aktivt" role="status">Visar ' + visas + " av " + av + ' uppgifter. <button type="button" class="lank" data-filter-rensa>Rensa filter</button></p>' : "");
  }

  let haOppen = false;
  const stang = (d, fokus) => { d.open = false; if (fokus) d.querySelector("summary").focus(); };
  document.addEventListener("click", (e) => {
    // Klick utanför en öppen filterruta stänger den.
    document.querySelectorAll("details.filter[open]").forEach((d) => { if (!d.contains(e.target)) stang(d, false); });
    const s = e.target.closest("[data-filter-stang]");
    if (s) { stang(s.closest("details.filter"), true); return; }
    const n = e.target.closest("[data-niva]"), t = e.target.closest("[data-typ]"), r = e.target.closest("[data-filter-rensa]"), o = e.target.closest("[data-ordning]");
    if (!n && !t && !r && !o) return;
    const iRutan = !!e.target.closest("details.filter");
    const knapp = n ? '[data-niva="' + n.dataset.niva + '"]' : t ? '[data-typ="' + t.dataset.typ + '"]' : o ? '[data-ordning="' + o.dataset.ordning + '"]' : null;
    if (o) f.ordning = o.dataset.ordning;
    if (n) { const v = +n.dataset.niva; f.niva = f.niva.includes(v) ? f.niva.filter((x) => x !== v) : f.niva.concat(v).sort(); }
    if (t) { const v = t.dataset.typ; f.typer = f.typer.includes(v) ? f.typer.filter((x) => x !== v) : f.typer.concat(v); }
    if (r) f = { niva: [], typer: [], ordning: f.ordning };   // Rensa filter tar bort filtret, inte ordningen
    spara();
    haOppen = iRutan;
    // Scrollen står kvar: Kapitel mäter kartan medan sidan är kort, och då hoppade sidan upp till toppen.
    const y = window.scrollY;
    Router.rendera(false);
    window.scrollTo(0, y);
    // Fokus tillbaka på samma val efter omritningen.
    if (iRutan && knapp) { const k = document.querySelector("details.filter " + knapp); if (k) k.focus({ preventScroll: true }); }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    const d = document.querySelector("details.filter[open]");
    if (d) { e.preventDefault(); stang(d, true); }
  });
  // En annan flik har ändrat filtret.
  window.addEventListener("storage", (e) => { if (e.key === "m0068m.tentasida.filter") { f = las(); Router.rendera(false); } });

  window.Filter = { aktivt, passar, filtrera, sortera, ordna, sorterat, text, html, NIVAER, TYPER };
})();
