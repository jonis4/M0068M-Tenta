// En uppgift (AI/layout.md §5). Samma vy oavsett varifrån man kom (DESIGNLAG L9).
// Adress: #/uppgift/<id>?fran=<kontext>, där kontexten avgör Tillbaka och Nästa (Delar.kontext).
(function () {
  "use strict";
  const { esc, md, mdRad } = Delar;

  let aktuell = null;   // { id, forra, nasta, foralder } för tangentbordet

  // ---------- Delar av vyn ----------
  // S8, B Arbetsyta (Jonatan 2026-12-20, prototyp-uppgiftsvy/): två spalter. Till vänster ett kort med Tillbaka
  // (dit man kommer), rubriken "Uppgift 3" med poängen, uppgiften, Kopiera/PDF och lösningen som utfällning i kortets fot.
  // Till höger en panel: Hur gick det? och Nästa, fakta om uppgiften (källa, tillfälle, kapitel, svårighet, poäng) och
  // Hjälp. Under 60rem hamnar panelen under kortet, och Hur gick det? blir en kompakt rad i kortet direkt efter lösningen.
  const KALLA_NAMN = { stromberg: "Thomas Strömberg", m0055m: "M0055M (gamla kursen)", problemseminarium: "Problemseminarium", "ai-genererad": "AI-övningstenta" };
  function kapitelChips(u) {
    const k = u.klassificering.kapitel.slice().sort((x, y) => (x.roll === "huvud" ? -1 : 0) - (y.roll === "huvud" ? -1 : 0));
    return k.map((c) => {
      const info = Bank.kapitelInfo(c.id), namn = c.id + (info ? " " + info.titel : "");
      return '<a class="uv-kap' + (c.roll === "huvud" ? " huvud" : "") + '" href="#/uppgifter/kapitel/' + encodeURIComponent(c.id) + '" title="' + esc(namn)
        + (c.roll === "huvud" ? "" : " (berörs också)") + '">' + esc(c.id) + "</a>";
    }).join("");
  }

  // Hur gick det? Samma klass statusval och data-status som överallt, så att Delar sköter klick och uppdatering
  // (också mellan flikar). kort = korta etiketter i den kompakta raden på smal skärm.
  const KORT = { inteklarad: "Inte klarad", hjalp: "Med hjälp", sjalv: "Själv" };
  function statusval(u, kort) {
    const s = Status.status(u.id);
    return Object.entries(Status.STATUSAR).map(([k, namn], i) =>
      '<button type="button" class="statusval uv-val" data-status="' + k + '" data-uppgift="' + esc(u.id) + '" aria-pressed="' + (s === k) + '" title="' + esc(namn) + " (" + (i + 1) + ')"'
      + (kort ? ' aria-label="' + esc(namn) + '"' : "") + '><span class="markor" data-status="' + k + '" aria-hidden="true"></span>'
      + '<span class="uv-val-text">' + esc(kort ? KORT[k] : namn) + "</span>" + (kort ? "" : '<kbd aria-hidden="true">' + (i + 1) + "</kbd>") + "</button>").join("");
  }
  function stegare(a) {
    if (a.pos < 0) return "";
    const pil = (href, tecken, namn, tangent) => href
      ? '<a class="uv-pil" href="' + esc(href) + '" aria-label="' + namn + '" title="' + namn + " (" + tangent + ')">' + tecken + "</a>"
      : '<span class="uv-pil av" aria-hidden="true">' + tecken + "</span>";
    return '<div class="uv-stegare">' + pil(a.forra, "‹", "Föregående uppgift", "←")
      + '<span class="uv-pos siffror">' + (a.pos + 1) + " av " + a.antal + "</span>" + pil(a.nasta, "›", "Nästa uppgift", "→") + "</div>";
  }
  function nastaKnapp(a, ctx, kort) {
    if (a.nasta) return '<a class="uv-nasta" href="' + esc(a.nasta) + '" title="Nästa uppgift (→)">' + (kort ? "Nästa" : "Nästa uppgift") + ' <span aria-hidden="true">→</span></a>';
    return '<a class="uv-nasta" href="' + esc(ctx.foralder) + '" data-tillbaka="' + esc(ctx.foralder) + '" title="Sista uppgiften i ' + esc(ctx.namn) + '">'
      + (kort ? 'Klar <span aria-hidden="true">↩</span>' : "Sista uppgiften. Tillbaka") + "</a>";
  }

  // S8: "Tips:" i uppgiftstexten (22 uppgifter, mest seminarierna) visas inte direkt utan hopfällt under uppgiften,
  // så att man försöker först. Allt från tipset till slutet flyttas, utom figurer (de hör till uppgiften).
  // Ledning i Thomas tentor står kvar: den stod på tentan.
  function delaTips(text) {
    // Ett tips kan stå på en egen rad direkt efter en lista: då blir den ett eget block.
    const block = String(text || "").replace(/\n(?=\*{0,2}Tips\b)/g, "\n\n").split(/\n[ \t]*\n/);
    const utanKom = (b) => b.replace(/<!--[\s\S]*?-->/g, "").trim();
    const i = block.findIndex((b) => /^\*{0,2}Tips\b/.test(utanKom(b)));
    if (i < 0) return { text, tips: "" };
    const kvar = block.slice(0, i), tips = [];
    for (const b of block.slice(i)) (/^>/.test(utanKom(b)) || !utanKom(b) ? kvar : tips).push(b);
    tips[0] = tips[0].replace(/^(\s*(?:<!--[\s\S]*?-->\s*)*)\*Tips:\*\s*/, "$1").replace(/^(\s*(?:<!--[\s\S]*?-->\s*)*)\*Tips:\s*/, "$1*");
    // Poängen för en deluppgift kan stå sist på tipsraden ("… sedan $y$. (3 p)"): den stannar i uppgiften.
    const p = /\s*(\(\d+\s*p\))\s*$/.exec(tips[0]);
    if (p && tips.length === 1) { tips[0] = tips[0].slice(0, p.index); kvar.push(p[1]); }
    return { text: kvar.join("\n\n"), tips: tips.join("\n\n") };
  }

  // Tysta rader under huvudet: AI-märkning, kopior och synliga anmärkningar som inte är fel i originalet.
  function tystaRader(u, fran) {
    const r = [];
    // AI-märkningen: databasens egen anmärkning om den finns, annars en rad härifrån.
    const aiAnm = u.anmarkningar.some((a) => a.synlig && /AI-genererad/.test(a.text_md));
    if (u.kategori === "ai-genererad" && !aiAnm) r.push("AI-genererad övningsuppgift, inte en riktig tentauppgift.");
    if (u.kopia) {
      const lank = (id) => '<a href="' + esc(Delar.uppgiftHref(id)) + '">' + esc(Delar.tillfalleNamn(Bank.uppgift(id).tillfalle) + ", " + Delar.uppgiftNamn(Bank.uppgift(id)).toLowerCase()) + "</a>";
      if (u.kopia.av && Bank.uppgift(u.kopia.av)) r.push("Samma uppgift som " + lank(u.kopia.av) + ".");
      const till = (u.kopia.kopierad_till || []).filter((id) => Bank.uppgift(id));
      if (till.length) r.push("Samma uppgift finns också i " + Delar.ochLista(till.map(lank)) + ".");
    }
    for (const a of u.anmarkningar) if (a.synlig && !a.avvikelse) r.push(mdRad(a.text_md, u.id + " anmärkning"));
    return r.length ? '<div class="tysta-rader">' + r.map((x) => "<p>" + x + "</p>").join("") + "</div>" : "";
  }

  // Figurer som inte står i texten (tillagda ur PDF:en, ankare null): en tyst rad var.
  function extraFigurer(u) {
    return u.figurer.filter((f) => f.ankare === null && f.plats === "uppgift").map((f) => {
      if (Delar.harFigur(u, f)) return Delar.figurHtml(u, f);
      const l = Delar.pdfLank(f.kalla, "Se figuren i PDF:en");
      return '<details class="figur-ruta"><summary>Figur (beskrivning)</summary><p class="figur">'
        + mdRad(f.beskrivning_md, u.id + " figur") + (l ? " " + l : "") + "</p></details>";
    }).join("");
  }

  // Original-PDF: en liten länk i kortet under uppgiften.
  function verktyg(u) {
    const pdf = Delar.pdfLank(u.uppgift.kallor[0], "Original-PDF ↗", "Uppgiften i original-PDF:en");
    return pdf ? '<div class="uv-verktyg"><span class="uv-pdf">' + pdf + "</span></div>" : "";
  }
  // Kopiera och GeoGebra i panelen, mellan fakta och Hjälp (Jonatan 2026-12-20). Kopiera byts till "Kopiera med lösning"
  // när lösningen är öppen. GeoGebra (S9) öppnar geogebra.html i en ny flik med det uppgiften beskriver; finns inga
  // kommandon för uppgiften (geogebra/kommandon.js) syns knappen inte.
  function verktygsruta(u) {
    return '<section class="uv-ruta uv-verktygsruta" aria-label="Verktyg">'
      + '<button type="button" class="uv-vrad" data-kopiera="' + esc(u.id) + '" data-med-losning="0" title="Kopiera för att klistra in i en AI (K)">'
      + '<span class="knapp-text">Kopiera uppgiften</span><kbd aria-hidden="true">K</kbd></button>'
      + (window.GEOGEBRA && window.GEOGEBRA[u.id] ? '<a class="uv-vrad" href="geogebra.html?u=' + encodeURIComponent(u.id) + '" target="_blank" rel="noopener" title="Uppgiften i GeoGebra, i en ny flik">'
      + 'Öppna i GeoGebra<span class="uv-vrad-pil" aria-hidden="true">↗</span></a>' : "") + "</section>";
  }

  // Facit per deluppgift, med fel i originalet. Visas först när lösningen öppnas.
  function facit(u) {
    if (!u.svar.length) return "";
    const rader = u.svar.map((s) => {
      let not = "";
      if (s.status === "avviker") not = '<span class="svar-not">Originalets svar är fel (' + esc(s.avvikelser.join(", ")) + "), se nedan</span>";
      else if (s.status === "endast-omraknat") not = '<span class="svar-not">Omräknat, ingen officiell lösning finns</span>';
      else if (s.status === "ej-verifierbar") not = '<span class="svar-not">Har inte gått att kontrollera</span>';
      return "<li>" + (s.del ? '<span class="del">(' + esc(s.del) + ")</span> " : "") + mdRad(Bank.visa(s, "korrekt"), u.id + " svar") + not + "</li>";
    });
    return '<section class="facit" aria-labelledby="facit-rubrik"><h2 id="facit-rubrik" class="etikett">Svar</h2><ul>' + rader.join("") + "</ul></section>";
  }

  function felIOriginalet(u) {
    const a = u.anmarkningar.filter((x) => x.synlig && x.avvikelse);
    return a.length ? '<div class="fel-i-original">' + a.map((x) => "<p>" + mdRad(x.text_md, u.id + " AV") + "</p>").join("") + "</div>" : "";
  }

  function losningInnehall(u) {
    const l = u.losning;
    let h = facit(u) + felIOriginalet(u);
    if (l && l.typ !== "saknas" && l.text_md) {
      h += '<section class="losningstext"><h2 class="etikett">' + esc(l.rubrik) + "</h2>"
        + '<div class="text">' + Delar.mdFig(Bank.visa(l, "text"), u, u.id + " lösning") + "</div>";
      const pdf = Delar.pdfLank(l.kallor[0], "Lösningsförslaget i original-PDF:en");
      if (pdf) h += '<p class="kalla">' + pdf + "</p>";
      h += "</section>";
    }
    return h;
  }

  // Lösningen: en utfällning i kortets fot, hela bredden. Ritas först när den öppnas.
  const saknasLosning = (u) => !u.losning || u.losning.typ === "saknas";
  function losningsdel(u) {
    const saknas = saknasLosning(u);
    if (saknas && !u.svar.length) return '<div class="uv-losning"><p class="uv-ingen">Ingen lösning eller svar finns för den här uppgiften. Se originalet.</p></div>';
    const etikett = saknas ? "Visa svaret" : "Visa lösningsförslag";
    return '<div class="uv-losning"><button type="button" class="visa-losning uv-visa" aria-expanded="false" aria-controls="losning" title="' + etikett + ' (L)">'
      + '<span class="uv-chev" aria-hidden="true"></span><span class="uv-visa-text">' + etikett + "</span>"
      + (saknas ? '<span class="uv-visa-not">Ingen officiell lösning, bara svar</span>' : "") + '<kbd aria-hidden="true">L</kbd></button>'
      + '<div id="losning" class="uv-losningstext" hidden></div></div>';
  }

  // Hopfällda rutor: knep, Så vill Thomas ha det, liknande uppgifter. Visas bara om de har innehåll.
  function hopfallt(rubrik, innehall) {
    return innehall ? '<details class="hopfalld"><summary>' + esc(rubrik) + '</summary><div class="text">' + innehall + "</div></details>" : "";
  }
  function knep(u) {
    // Stilmarkörer (t.ex. "berättelse") är kännetecken, inte knep som behövs för att lösa uppgiften.
    const k = u.klassificering.knep.map(Bank.knep).filter((x) => x && !x.stilmarkor);
    return k.length ? "<ul>" + k.map((x) => "<li>" + mdRad(x.beskrivning_md, "knep " + x.id) + "</li>").join("") + "</ul>" : "";
  }
  function thomas(u) {
    // S8 (Jonatan): bara avsnitten för uppgiftens typ; det allmänna står under Strategi.
    const a = Bank.thomasAvsnitt(u).filter((x) => x.typer !== "alla");
    return a.length ? a.map((x) => '<h3 class="etikett">' + esc(x.rubrik) + "</h3>" + md(x.text_md, "sa-vill-thomas")).join("")
      + '<p class="kalla">Ur Thomas lösningsförslag till maj och aug 2026. Ingen rättningsmall. Det som gäller alla uppgifter står under <a href="#/strategi">Strategi</a>.</p>' : "";
  }
  function liknande(u) {
    const l = Bank.data.likheter.filter((x) => x.typ !== "kopia" && x.uppgifter.includes(u.id));
    if (!l.length) return "";
    const TYP = { "samma-objekt": "Samma objekt", "samma-mall": "Samma mall" };
    return l.map((x) => {
      const andra = x.uppgifter.filter((id) => id !== u.id && Bank.uppgift(id))
        .map((id) => '<a href="' + esc(Delar.uppgiftHref(id)) + '">' + esc(Delar.tillfalleNamn(Bank.uppgift(id).tillfalle) + ", " + Delar.uppgiftNamn(Bank.uppgift(id)).toLowerCase()) + "</a>");
      return "<p><strong>" + esc(TYP[x.typ] || x.typ) + ":</strong> " + mdRad(x.gemensamt_md || "", "likhet " + x.id)
        + (x.andrat_md ? " " + mdRad(x.andrat_md, "likhet " + x.id) : "") + "<br>" + Delar.ochLista(andra) + "</p>";
    }).join("");
  }

  // Hjälpen i panelen: först en knapp, sedan delarna. Bara en del utfälld åt gången (name på details).
  // Tipsen är alltså två klick bort, lösningen ett.
  function hjalp(u, tips) {
    const delar = [
      ["Tips", tips ? md(tips, u.id + " tips") : ""],
      ["Knep som behövs", knep(u)],
      ["Så vill Thomas ha det", thomas(u)],
      ["Liknande uppgifter", liknande(u)],
    ].filter((d) => d[1]);
    if (!delar.length) return "";
    return '<section class="uv-ruta uv-hjalp" aria-label="Hjälp"><button type="button" class="uv-hjalp-knapp" aria-expanded="false" aria-controls="uv-hjalp-innehall">'
      + '<span class="uv-chev" aria-hidden="true"></span><span class="uv-hjalp-titel">Hjälp</span><span class="uv-hjalp-vad">' + esc(delar.map((d) => d[0]).join(" · ")) + "</span></button>"
      + '<div id="uv-hjalp-innehall" hidden><p class="uv-hjalp-not">Försök själv en stund först. Tipsen ger bort en del av lösningen.</p>'
      + delar.map((d) => '<details class="uv-disc" name="uv-hjalp"><summary>' + esc(d[0]) + '</summary><div class="text">' + d[1] + "</div></details>").join("")
      + "</div></section>";
  }

  // ---------- Vyn ----------
  function rita(el, adr) {
    const u = Bank.uppgift(adr.id);
    if (!u) { el.innerHTML = '<h1>Uppgiften finns inte</h1><p><a href="#/uppgifter">Till Uppgifter</a></p>'; aktuell = null; return; }
    const ctx = Delar.kontext(u.id, adr.fran);
    const i = ctx.ids.indexOf(u.id);
    const href = (id) => Delar.uppgiftHref(id, ctx.fran);
    aktuell = { id: u.id, forra: i > 0 ? href(ctx.ids[i - 1]) : null, nasta: i >= 0 && i + 1 < ctx.ids.length ? href(ctx.ids[i + 1]) : null, foralder: ctx.foralder, pos: i, antal: ctx.ids.length };
    document.title = Delar.uppgiftNamn(u) + " · " + Delar.tillfalleNamn(u.tillfalle) + " · M0068M";
    try { localStorage.setItem("m0068m.tentasida.senast", JSON.stringify({ id: u.id, fran: ctx.fran || null })); } catch (e) { /* utan lagring ingen Fortsätt */ }

    const delat = delaTips(Bank.uppgiftText(u));
    const fakta = [
      ["Källa", esc(KALLA_NAMN[u.kategori] || u.kategori)],
      ["Tillfälle", esc(Delar.tillfalleNamn(u.tillfalle))],
      ["Kapitel", '<span class="uv-chips">' + kapitelChips(u) + "</span>"],
      u.svarighet && u.svarighet.niva ? ["Svårighet", Delar.chili(u.svarighet.niva, 14)] : null,
      u.poang ? ["Poäng", u.poang + " p"] : null,
    ].filter(Boolean);
    el.innerHTML = '<div class="uv">'
      + '<article class="uppg uv-kort">'
      + '<header class="uv-huvud"><div><nav class="kontext uv-bak" aria-label="Tillbaka"><a href="' + esc(ctx.foralder) + '" data-tillbaka="' + esc(ctx.foralder) + '">'
      + '<span aria-hidden="true">‹</span> ' + esc(ctx.namn.split(' – ')[0]) + "</a>"
      + (aktuell.pos >= 0 ? '<span class="uv-pos-smal siffror"> · ' + (aktuell.pos + 1) + " av " + aktuell.antal + "</span>" : "") + "</nav>"
      + '<div class="uv-titelrad"><h1>' + esc(Delar.uppgiftNamn(u)) + "</h1>" + (u.poang ? '<span class="uv-poang">' + u.poang + " p</span>" : "") + "</div></div>"
      + Delar.bokmarke(u.id) + "</header>"
      + tystaRader(u)
      + '<div class="text uppg-text">' + Delar.mdFig(delat.text, u, u.id + " uppgift") + extraFigurer(u) + "</div>"
      + verktyg(u) + losningsdel(u)
      + '<div class="uv-smalrad" role="group" aria-label="Hur gick det?">'
      + (aktuell.forra ? '<a class="uv-forra" href="' + esc(aktuell.forra) + '" aria-label="Föregående uppgift" title="Föregående uppgift (←)">‹</a>' : "")
      + '<div class="uv-segment">' + statusval(u, true) + "</div>" + nastaKnapp(aktuell, ctx, true) + "</div>"
      + "</article>"
      + '<aside class="uv-panel" aria-label="Om uppgiften">'
      + '<section class="uv-ruta uv-gjort" aria-labelledby="uv-fraga"><div class="uv-gjort-topp"><h2 id="uv-fraga" class="uv-rubrik">Hur gick det?</h2>' + stegare(aktuell) + "</div>"
      + '<div class="uv-lista" role="group" aria-labelledby="uv-fraga">' + statusval(u, false) + "</div>" + nastaKnapp(aktuell, ctx, false) + "</section>"
      + '<section class="uv-ruta uv-fakta" aria-label="Fakta"><dl>' + fakta.map((x) => "<dt>" + x[0] + "</dt><dd>" + x[1] + "</dd>").join("") + "</dl></section>"
      + verktygsruta(u)
      + hjalp(u, delat.tips)
      + "</aside></div>";

    // Lösningen ritas först när man öppnar den, så den finns inte i sidan innan dess.
    const knapp = el.querySelector(".visa-losning");
    if (knapp) knapp.addEventListener("click", () => vaxlaLosning(el, u));
    const hk = el.querySelector(".uv-hjalp-knapp");
    if (hk) hk.addEventListener("click", () => {
      const oppen = hk.getAttribute("aria-expanded") === "true";
      hk.setAttribute("aria-expanded", String(!oppen));
      el.querySelector("#uv-hjalp-innehall").hidden = oppen;
    });
  }

  function vaxlaLosning(el, u) {
    const knapp = el.querySelector(".visa-losning"), ruta = el.querySelector("#losning");
    if (!knapp) return;
    const visas = knapp.getAttribute("aria-expanded") === "true";
    if (!visas && !ruta.innerHTML) ruta.innerHTML = losningInnehall(u) + Delar.strategiRad(3);   // Illusioner av kompetens
    ruta.hidden = visas;
    knapp.setAttribute("aria-expanded", String(!visas));
    const saknas = saknasLosning(u);
    const text = visas ? (saknas ? "Visa svaret" : "Visa lösningsförslag") : (saknas ? "Dölj svaret" : "Dölj lösningsförslag");
    knapp.querySelector(".uv-visa-text").textContent = text;
    knapp.title = text + " (L)";
    const ko = el.querySelector("[data-kopiera]");
    if (ko) { ko.dataset.medLosning = visas ? "0" : "1"; (ko.querySelector(".knapp-text") || ko).textContent = visas ? "Kopiera uppgiften" : "Kopiera med lösning"; }
  }

  // Tangentbord: ← → föregående/nästa, L lösning, 1 2 3 status (inte klarad, med hjälp, själv), S spara, K kopiera.
  document.addEventListener("keydown", (e) => {
    if (!aktuell || !location.hash.startsWith("#/uppgift/") || e.ctrlKey || e.metaKey || e.altKey || (window.Hjalp && Hjalp.oppen())) return;
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    const app = document.getElementById("app");
    const k = e.key.toLowerCase();
    if (k === "arrowleft" && aktuell.forra) Router.ga(aktuell.forra, { ersatt: true });
    else if (k === "arrowright" && aktuell.nasta) Router.ga(aktuell.nasta, { ersatt: true });
    else if (k === "l") vaxlaLosning(app, Bank.uppgift(aktuell.id));
    else if (k === "1" || k === "2" || k === "3") { const b = app.querySelectorAll(".statusval")[+k - 1]; if (b) b.click(); }
    else if (k === "s") { const b = app.querySelector("[data-spara]"); if (b) b.click(); }
    else if (k === "k") { const b = app.querySelector("[data-kopiera]"); if (b) b.click(); }
    else return;
    e.preventDefault();
  });

  window.Vyer = window.Vyer || {};
  // Delarna återanvänds i tentalägets genomgång (vyer/tentalage.js), så att uppgiften ser likadan ut där.
  window.Vyer.uppgift = { rita, delar: { extraFigurer, losningInnehall, hopfallt, knep, thomas, statusval } };
})();
