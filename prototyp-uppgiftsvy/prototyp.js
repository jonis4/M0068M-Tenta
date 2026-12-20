// Prototyp: uppgiftsvyn omgjord (2026-12-20, andra varvet). sida/ ändras inte: den här filen laddas före router.js
// och ersätter Vyer.uppgift.rita med en egen vy. Resten av sidan (listor, Hem, tentaläget) är sida/:s egen.
// Första varvets filer (små justeringar) ligger kvar i scratchpad, inte här.
//
// Två riktningar, växlas med etiketten överst i uppgiften eller med ?v=a / ?v=b:
//   A Fokus      En spalt. Uppgiften är ett "ark" med lösningen som en utfällning i arkets fot. Hur gick det? och
//                Nästa ligger i en smal list fäst i fönstrets nederkant, så de tar ingen plats i texten.
//                Hjälpen (tips, knep, Thomas, liknande) ligger bakom "Fastnat?" under arket.
//   B Arbetsyta  Två spalter som i en Mac-app med inspektör: uppgiften (och lösningen) i ett stort kort till vänster,
//                en panel till höger med Hur gick det?, Nästa, fakta om uppgiften och hjälpen längst ned.
//                På mobil hamnar panelens delar under kortet.
(function () {
  "use strict";
  const { esc, md, mdRad } = Delar;
  const delarSida = window.Vyer.uppgift.delar;   // extraFigurer, losningInnehall, knep, thomas (sida/:s egna)

  // ---------- Riktning ----------
  const NYCKEL = "m0068m.prototyp.riktning";
  const iUrl = (/[?&]v=([ab])(?:&|$)/.exec(location.search) || [])[1];
  let sparad = null;
  try { sparad = localStorage.getItem(NYCKEL); } catch (e) { /* ingen lagring */ }
  const riktning = iUrl || (sparad === "b" ? "b" : "a");
  try { localStorage.setItem(NYCKEL, riktning); } catch (e) { /* ingen lagring */ }
  document.documentElement.dataset.pv = riktning;
  // Jämförelse för smal skärm (B): ?smal=ruta = panelens ruta under kortet (som förut), annars den kompakta raden.
  document.documentElement.dataset.smal = /[?&]smal=ruta(?:&|$)/.test(location.search) ? "ruta" : "rad";
  const NAMN = { a: "A · Fokus", b: "B · Arbetsyta" };
  const byt = () => { const r = riktning === "a" ? "b" : "a"; location.href = location.pathname + "?v=" + r + location.hash; };

  // Utan adress: öppna en uppgift direkt, det är den vyn prototypen gäller.
  if (!location.hash) history.replaceState(null, "", "#/uppgift/M0068M_2026-05-29_u3?fran=tillfalle%3AM0068M_2026-05-29");
  const arUppgift = () => location.hash.startsWith("#/uppgift/");
  const markeraVy = () => document.body && document.body.classList.toggle("pv-uppg", arUppgift());
  addEventListener("hashchange", markeraVy);
  addEventListener("DOMContentLoaded", markeraVy);

  // ---------- Samma innehåll som sida/:s vy (kopierat, inte exporterat där) ----------
  function delaTips(text) {
    const block = String(text || "").replace(/\n(?=\*{0,2}Tips\b)/g, "\n\n").split(/\n[ \t]*\n/);
    const utanKom = (b) => b.replace(/<!--[\s\S]*?-->/g, "").trim();
    const i = block.findIndex((b) => /^\*{0,2}Tips\b/.test(utanKom(b)));
    if (i < 0) return { text, tips: "" };
    const kvar = block.slice(0, i), tips = [];
    for (const b of block.slice(i)) (/^>/.test(utanKom(b)) || !utanKom(b) ? kvar : tips).push(b);
    tips[0] = tips[0].replace(/^(\s*(?:<!--[\s\S]*?-->\s*)*)\*Tips:\*\s*/, "$1").replace(/^(\s*(?:<!--[\s\S]*?-->\s*)*)\*Tips:\s*/, "$1*");
    const p = /\s*(\(\d+\s*p\))\s*$/.exec(tips[0]);
    if (p && tips.length === 1) { tips[0] = tips[0].slice(0, p.index); kvar.push(p[1]); }
    return { text: kvar.join("\n\n"), tips: tips.join("\n\n") };
  }
  function tystaRader(u) {
    const r = [];
    const aiAnm = u.anmarkningar.some((a) => a.synlig && /AI-genererad/.test(a.text_md));
    if (u.kategori === "ai-genererad" && !aiAnm) r.push("AI-genererad övningsuppgift, inte en riktig tentauppgift.");
    const lank = (id) => '<a href="' + esc(Delar.uppgiftHref(id)) + '">' + esc(Delar.tillfalleNamn(Bank.uppgift(id).tillfalle) + ", " + Delar.uppgiftNamn(Bank.uppgift(id)).toLowerCase()) + "</a>";
    if (u.kopia) {
      if (u.kopia.av && Bank.uppgift(u.kopia.av)) r.push("Samma uppgift som " + lank(u.kopia.av) + ".");
      const till = (u.kopia.kopierad_till || []).filter((id) => Bank.uppgift(id));
      if (till.length) r.push("Samma uppgift finns också i " + Delar.ochLista(till.map(lank)) + ".");
    }
    for (const a of u.anmarkningar) if (a.synlig && !a.avvikelse) r.push(mdRad(a.text_md, u.id + " anmärkning"));
    return r.length ? '<div class="pv-anm">' + r.map((x) => "<p>" + x + "</p>").join("") + "</div>" : "";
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

  // ---------- Byggstenar ----------
  const KALLA_KORT = { stromberg: "Thomas", m0055m: "M0055M" };
  const KALLA_NAMN = { stromberg: "Thomas Strömberg", m0055m: "M0055M (gamla kursen)", problemseminarium: "Problemseminarium", "ai-genererad": "AI-övningstenta" };
  function kallaText(u) {
    const t = Delar.tillfalleKort(u.tillfalle);
    return KALLA_KORT[u.kategori] ? KALLA_KORT[u.kategori] + " · " + t.replace(/^Tenta /, "") : t;
  }
  const kapitlen = (u) => u.klassificering.kapitel.slice().sort((a, b) => (a.roll === "huvud" ? -1 : 0) - (b.roll === "huvud" ? -1 : 0));
  function kapitelChips(u) {
    return kapitlen(u).map((c) => {
      const info = Bank.kapitelInfo(c.id);
      const namn = c.id + (info ? " " + info.titel : "");
      return '<a class="pv-kap' + (c.roll === "huvud" ? " huvud" : "") + '" href="#/uppgifter/kapitel/' + encodeURIComponent(c.id) + '" title="' + esc(namn)
        + (c.roll === "huvud" ? "" : " (berörs också)") + '">' + esc(c.id) + "</a>";
    }).join("");
  }
  const chili = (u, h) => (u.svarighet && u.svarighet.niva ? Delar.chili(u.svarighet.niva, h) : "");

  // Hur gick det? Samma knappar (klass statusval, data-status) som sida/, så att sida/:s klickhantering och
  // uppdateringen från andra flikar gäller. kort = korta etiketter i listen (A).
  const KORT = { inteklarad: "Inte klarad", hjalp: "Med hjälp", sjalv: "Själv" };
  function statusval(u, kort) {
    const s = Status.status(u.id);
    return Object.entries(Status.STATUSAR).map(([k, namn], i) =>
      '<button type="button" class="statusval pv-val" data-status="' + k + '" data-uppgift="' + esc(u.id) + '" aria-pressed="' + (s === k) + '" title="' + esc(namn) + " (" + (i + 1) + ')"'
      + (kort ? ' aria-label="' + esc(namn) + '"' : "") + '><span class="markor" data-status="' + k + '" aria-hidden="true"></span>'
      + '<span class="pv-val-text">' + esc(kort ? KORT[k] : namn) + "</span>" + (kort ? "" : '<kbd aria-hidden="true">' + (i + 1) + "</kbd>") + "</button>").join("");
  }

  function stegare(a) {
    if (a.pos < 0) return "";
    const pil = (href, tecken, namn, tangent) => href
      ? '<a class="pv-pil" href="' + esc(href) + '" aria-label="' + namn + '" title="' + namn + " (" + tangent + ')">' + tecken + "</a>"
      : '<span class="pv-pil av" aria-hidden="true">' + tecken + "</span>";
    return '<div class="pv-stegare">' + pil(a.forra, "‹", "Föregående uppgift", "←")
      + '<span class="pv-pos siffror">' + (a.pos + 1) + " av " + a.antal + "</span>" + pil(a.nasta, "›", "Nästa uppgift", "→") + "</div>";
  }
  function nastaKnapp(a, ctx, kort) {
    if (a.nasta) return '<a class="pv-nasta" href="' + esc(a.nasta) + '" title="Nästa uppgift (→)">' + (kort ? '<span class="pv-nasta-text">Nästa</span>' : "Nästa uppgift") + ' <span aria-hidden="true">→</span></a>';
    return '<a class="pv-nasta" href="' + esc(ctx.foralder) + '" data-tillbaka="' + esc(ctx.foralder) + '" title="Sista uppgiften i ' + esc(ctx.namn) + '">'
      + (kort ? '<span class="pv-nasta-text">Klar</span> <span aria-hidden="true">↩</span>' : "Sista uppgiften. Tillbaka") + "</a>";
  }

  function verktyg(u) {
    const pdf = Delar.pdfLank(u.uppgift.kallor[0], "Original-PDF ↗", "Uppgiften i original-PDF:en");
    return '<div class="pv-verktyg"><button type="button" class="pv-verktyg-knapp" data-kopiera="' + esc(u.id) + '" data-med-losning="0" title="Kopiera för att klistra in i en AI (K)">Kopiera uppgiften</button>'
      + (pdf ? '<span class="pv-pdf">' + pdf + "</span>" : "") + "</div>";
  }

  const saknasLosning = (u) => !u.losning || u.losning.typ === "saknas";
  function losningsdel(u) {
    const saknas = saknasLosning(u);
    if (saknas && !u.svar.length) return '<div class="pv-losning"><p class="pv-ingen">Ingen lösning eller svar finns för den här uppgiften. Se originalet.</p></div>';
    const etikett = saknas ? "Visa svaret" : "Visa lösningsförslag";
    return '<div class="pv-losning"><button type="button" class="visa-losning pv-visa" aria-expanded="false" aria-controls="losning" title="' + etikett + ' (L)">'
      + '<span class="pv-chev" aria-hidden="true"></span><span class="pv-visa-text">' + etikett + "</span>"
      + (saknas ? '<span class="pv-visa-not">Ingen officiell lösning, bara svar</span>' : "") + '<kbd aria-hidden="true">L</kbd></button>'
      + '<div id="losning" class="pv-losningstext" hidden></div></div>';
  }

  // Hjälpen: först en knapp, sedan de hopfällda delarna. Tipsen är alltså två klick bort, lösningen ett.
  function hjalp(u, tips, knappText) {
    const delar = [
      ["Tips", tips ? md(tips, u.id + " tips") : ""],
      ["Knep som behövs", delarSida.knep(u)],
      ["Så vill Thomas ha det", delarSida.thomas(u)],
      ["Liknande uppgifter", liknande(u)],
    ].filter((d) => d[1]);
    if (!delar.length) return "";
    return '<section class="pv-hjalp" aria-label="Hjälp"><button type="button" class="pv-hjalp-knapp" aria-expanded="false" aria-controls="pv-hjalp-innehall">'
      + '<span class="pv-chev" aria-hidden="true"></span><span class="pv-hjalp-titel">' + knappText + '</span><span class="pv-hjalp-vad">' + esc(delar.map((d) => d[0]).join(" · ")) + "</span></button>"
      + '<div id="pv-hjalp-innehall" hidden><p class="pv-hjalp-not">Försök själv en stund först. Tipsen ger bort en del av lösningen.</p>'
      + delar.map((d) => '<details class="pv-disc" name="pv-hjalp"><summary>' + esc(d[0]) + '</summary><div class="text">' + d[1] + "</div></details>").join("")
      + "</div></section>";
  }

  function etikettPill() {
    return '<p class="pv-etikett-proto">Prototyp ' + NAMN[riktning] + ' · <button type="button" class="pv-byt">Byt till ' + NAMN[riktning === "a" ? "b" : "a"] + "</button></p>";
  }

  // ---------- Vyn ----------
  let aktuell = null;
  function rita(el, adr) {
    markeraVy();
    const u = Bank.uppgift(adr.id);
    if (!u) { el.innerHTML = '<h1>Uppgiften finns inte</h1><p><a href="#/uppgifter">Till Uppgifter</a></p>'; aktuell = null; return; }
    const ctx = Delar.kontext(u.id, adr.fran);
    const i = ctx.ids.indexOf(u.id);
    const href = (id) => Delar.uppgiftHref(id, ctx.fran);
    aktuell = { id: u.id, forra: i > 0 ? href(ctx.ids[i - 1]) : null, nasta: i >= 0 && i + 1 < ctx.ids.length ? href(ctx.ids[i + 1]) : null, foralder: ctx.foralder, pos: i, antal: ctx.ids.length };
    document.title = Delar.uppgiftNamn(u) + " · " + Delar.tillfalleNamn(u.tillfalle) + " · M0068M";

    const delat = delaTips(Bank.uppgiftText(u));
    const uppgiftstext = '<div class="text pv-uppgift">' + Delar.mdFig(delat.text, u, u.id + " uppgift") + delarSida.extraFigurer(u) + "</div>";
    const poang = u.poang ? '<span class="pv-poang">' + u.poang + " p</span>" : "";
    const tillbaka = '<a class="pv-tillbaka" href="' + esc(ctx.foralder) + '" data-tillbaka="' + esc(ctx.foralder) + '"><span aria-hidden="true">‹</span> ' + esc(ctx.namn) + "</a>";

    if (riktning === "a") {
      el.innerHTML = etikettPill()
        + '<article class="uppg pv pv-a">'
        + '<nav class="pv-topp" aria-label="Uppgifter">' + tillbaka + stegare(aktuell) + "</nav>"
        + '<header class="pv-huvud"><p class="pv-overrad">' + esc(kallaText(u)) + "</p>"
        + '<div class="pv-titelrad"><h1>' + esc(Delar.uppgiftNamn(u)) + "</h1>" + poang + Delar.bokmarke(u.id) + "</div>"
        + '<div class="pv-meta">' + kapitelChips(u) + chili(u, 14) + "</div></header>"
        + tystaRader(u)
        + '<div class="pv-ark">' + uppgiftstext + verktyg(u) + losningsdel(u) + "</div>"
        + hjalp(u, delat.tips, "Fastnat? Visa hjälp")
        + '<div class="pv-list" role="region" aria-label="Hur gick det?"><div class="pv-list-inre">'
        + '<span class="pv-list-fraga" id="pv-fraga">Hur gick det?</span>'
        + '<div class="pv-segment" role="group" aria-labelledby="pv-fraga">' + statusval(u, true) + "</div>"
        + nastaKnapp(aktuell, ctx, true) + "</div></div>"
        + "</article>";
    } else {
      const fakta = [
        ["Källa", esc(KALLA_NAMN[u.kategori] || u.kategori)],
        ["Tillfälle", esc(Delar.tillfalleNamn(u.tillfalle))],
        ["Kapitel", '<span class="pv-chips">' + kapitelChips(u) + "</span>"],
        u.svarighet && u.svarighet.niva ? ["Svårighet", chili(u, 14)] : null,
        u.poang ? ["Poäng", u.poang + " p"] : null,
      ].filter(Boolean);
      el.innerHTML = etikettPill()
        + '<article class="uppg pv pv-b">'
        + '<div class="pv-kort">'
        + '<header class="pv-huvud"><div><nav class="pv-bak" aria-label="Tillbaka">' + tillbaka + "</nav>"
        + '<div class="pv-titelrad"><h1>' + esc(Delar.uppgiftNamn(u)) + "</h1>" + poang + "</div></div>" + Delar.bokmarke(u.id) + "</header>"
        + tystaRader(u) + uppgiftstext + verktyg(u) + losningsdel(u)
        + '<div class="pv-smalrad" role="group" aria-label="Hur gick det?"><div class="pv-segment">' + statusval(u, true) + "</div>" + nastaKnapp(aktuell, ctx, true) + "</div>"
        + "</div>"
        + '<aside class="pv-panel" aria-label="Om uppgiften">'
        + '<section class="pv-gjort" aria-labelledby="pv-fraga"><div class="pv-gjort-topp"><h2 id="pv-fraga" class="pv-rubrik">Hur gick det?</h2>' + stegare(aktuell) + "</div>"
        + '<div class="pv-lista" role="group" aria-labelledby="pv-fraga">' + statusval(u, false) + "</div>" + nastaKnapp(aktuell, ctx, false) + "</section>"
        + '<section class="pv-info" aria-label="Fakta"><dl>' + fakta.map((f) => "<dt>" + f[0] + "</dt><dd>" + f[1] + "</dd>").join("") + "</dl></section>"
        + hjalp(u, delat.tips, "Hjälp")
        + "</aside></article>";
    }

    const knapp = el.querySelector(".pv-visa");
    if (knapp) knapp.addEventListener("click", () => vaxlaLosning(el, u));
    const hk = el.querySelector(".pv-hjalp-knapp");
    if (hk) hk.addEventListener("click", () => {
      const oppen = hk.getAttribute("aria-expanded") === "true";
      hk.setAttribute("aria-expanded", String(!oppen));
      el.querySelector("#pv-hjalp-innehall").hidden = oppen;
    });
    el.querySelector(".pv-byt").addEventListener("click", byt);
  }

  function vaxlaLosning(el, u) {
    const knapp = el.querySelector(".pv-visa"), ruta = el.querySelector("#losning");
    if (!knapp) return;
    const visas = knapp.getAttribute("aria-expanded") === "true";
    if (!visas && !ruta.innerHTML) ruta.innerHTML = delarSida.losningInnehall(u) + Delar.strategiRad(3);
    ruta.hidden = visas;
    knapp.setAttribute("aria-expanded", String(!visas));
    const saknas = saknasLosning(u);
    const text = visas ? (saknas ? "Visa svaret" : "Visa lösningsförslag") : (saknas ? "Dölj svaret" : "Dölj lösningsförslag");
    knapp.querySelector(".pv-visa-text").textContent = text;
    knapp.title = text + " (L)";
    const ko = el.querySelector("[data-kopiera]");
    if (ko) { ko.dataset.medLosning = visas ? "0" : "1"; ko.textContent = visas ? "Kopiera uppgiften" : "Kopiera med lösning"; }
  }

  // Tangentbord: ← → föregående/nästa, L lösning, 1 2 3 Hur gick det?, S spara, K kopiera. (sida/:s egen hantering
  // gör inget här, eftersom dess vy aldrig ritas.)
  document.addEventListener("keydown", (e) => {
    if (!aktuell || !arUppgift() || e.ctrlKey || e.metaKey || e.altKey || (window.Hjalp && Hjalp.oppen())) return;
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

  window.Vyer.uppgift.rita = rita;

  // Etikett i övriga vyer (i uppgiften står den överst i vyn).
  addEventListener("DOMContentLoaded", () => {
    const m = document.createElement("div");
    m.className = "prototyp-markering";
    m.innerHTML = "Prototyp " + NAMN[riktning] + ' · <button type="button" class="pv-byt">byt</button>';
    m.querySelector("button").addEventListener("click", byt);
    document.body.appendChild(m);
  });
})();
