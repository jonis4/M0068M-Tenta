// Uppgifter · Tentan (AI/layout.md §4): alla uppgifter på sin plats i Thomas upplägg, sex uppgifter à 5 p.
//   #/uppgifter/tentan            de sex platserna (och Utanför), med stapel och andel
//   #/uppgifter/tentan/4          samma, med plats 4 utfälld på sin rad (DESIGNLAG L8)
//   #/uppgifter/tentan/utanfor    uppgifterna som inte fått någon plats
// Placeringen räknas i Bank.placeringar. Andelen räknas som i Kapitel: med hjälp 1, själv 3 (Bank.andel).
(function () {
  "use strict";
  const { esc } = Delar;
  const UTANFOR = "utanfor";

  const pct = (x) => Math.round(x * 100) + " %";
  const steg = (a) => (a >= 1 ? 5 : a >= 0.75 ? 4 : a >= 0.5 ? 3 : a >= 0.25 ? 2 : 1);   // samma steg som treemapen
  const KAT_RUBRIK = { stromberg: "Thomas tentor", "ai-genererad": "AI-tentor (inte riktiga tentor)", m0055m: "M0055M", problemseminarium: "Seminarier" };

  const platsNamn = (p) => { const t = Bank.platsTyper(p); return t.length ? t.join(" · ") : "Varierar"; };

  // Stapel: själv, med hjälp, ej gjord. Färgen bär aldrig informationen ensam: antal och procent står bredvid.
  function stapel(r, antal) {
    const del = (k, n) => (n ? '<span class="st-' + k + '" style="width:' + (100 * n) / antal + '%"></span>' : "");
    return '<span class="stapel" aria-hidden="true">' + del("sjalv", r.sjalv) + del("hjalp", r.hjalp) + del("inteklarad", r.inteklarad) + "</span>";
  }

  function rad(p, vald) {
    const id = p === null ? UTANFOR : String(p);
    // Bara kärnan räknas: "Kan också komma här" påverkar inte stapel, procent eller färg (beslut 2026-12-19).
    const ids = Bank.platsDelar(p).karna;
    const r = Bank.rakna(ids, Status.status), a = Bank.andel(ids, Status.status);
    const ar = id === vald;
    const namn = p === null ? "Utanför Thomas upplägg" : platsNamn(p);
    const etikett = (p === null ? namn : "Uppgift " + p + ", " + namn) + ": " + ids.length + " uppgifter, " + r.sjalv + " själv, " + r.hjalp + " med hjälp, " + Delar.inteKlarad(r.inteklarad) + ", " + pct(a) + " gjort";
    return '<li' + (p === null ? ' class="prad-utanfor"' : "") + '><a class="prad' + (ar ? " vald" : "") + '" href="#/uppgifter/tentan' + (ar ? "" : "/" + id) + '"'
      + ' aria-expanded="' + ar + '" aria-label="' + esc(etikett) + '">'
      + '<span class="prad-nr">' + (p === null ? "–" : p) + "</span>"
      + '<span class="prad-namn">' + esc(namn) + "</span>"
      + stapel(r, ids.length)
      + '<span class="prad-antal">' + (r.sjalv + r.hjalp) + "/" + ids.length + "</span>"
      + '<span class="krad-andel s' + steg(a) + '">' + pct(a) + "</span></a>"
      + (ar ? utfallt(p) : "") + "</li>";
  }

  // ---------- En plats, utfälld ----------
  function utfallt(p) {
    const fran = "plats:" + (p === null ? UTANFOR : p);
    const d = Bank.platsDelar(p);
    const ids = Filter.ordna(d.karna), ocksa = Filter.ordna(d.ocksa);
    const nasta = Bank.forstAttOva(ids, Status.status) || ocksa[0];
    let h = '<section class="plats-utfallt" id="plats-utfallt" aria-label="' + (p === null ? "Utanför Thomas upplägg" : "Uppgift " + p + " på tentan") + '">';
    if (p === null) {
      h += '<p class="tyst">Uppgifter vars typer aldrig står på Thomas tentor eller AI-tentorna, så de har ingen plats.</p>';
    } else {
      const thomas = Bank.platsThomas(p);
      h += '<p class="plats-thomas"><span class="etikett">Hos Thomas</span> '
        + thomas.map((id) => esc(Delar.tillfalleNamn(Bank.uppgift(id).tillfalle).replace(/^Tenta /, "")) + ": " + Delar.titelHtml(Bank.uppgift(id))).join(" · ") + "</p>";
      if (nasta) h += '<p><a class="huvudhandling" href="' + esc(Delar.uppgiftHref(nasta, fran)) + '">Öva uppgift ' + p + " →</a></p>";
    }
    h += Filter.html(ids.length + ocksa.length, d.karna.length + d.ocksa.length, d.karna.concat(d.ocksa));
    const rad = { visaKalla: true };
    for (const kat of Object.keys(KAT_RUBRIK)) {
      const del = ids.filter((id) => Bank.uppgift(id).kategori === kat);
      if (!del.length) continue;
      h += '<h3 class="etikett">' + esc(KAT_RUBRIK[kat]) + "</h3>" + Delar.uppgiftslista(del, fran, rad);
    }
    if (!ids.length && !ocksa.length) h += '<p class="tyst">Inga uppgifter på platsen passar filtret.</p>';
    if (ocksa.length) {
      const oppen = Delar.installning.las("kanocksa", "0") === "1";
      h += '<details class="hopfalld kan-ocksa"' + (oppen ? " open" : "") + '><summary>Kan också komma här (' + ocksa.length + ")</summary>"
        + '<p class="tyst">Uppgiftens typ har stått på platsen i bara en av Thomas tentor, eller bara på AI-tentorna. Räknas inte i stapeln och procenten.</p>'
        + Delar.uppgiftslista(ocksa, fran, rad) + "</details>";
    }
    return h + "</section>";
  }

  // ---------- Vyn ----------
  let senastVald = null;
  function rita(el, adr, topp) {
    const vald = adr.val === UTANFOR || Bank.PLATSER.includes(+adr.val) ? adr.val : null;
    el.innerHTML = topp
      // En rad (S7.6); hur platserna räknas står i Hjälp.
      + '<p class="tm-forklaring">Varje uppgift på sin plats hos Thomas.</p>'
      + '<p class="tentan-slump"><a href="#/tentalage/ny/slump">Slumpa en tenta →</a> <span class="tyst">en uppgift per plats, sådana du inte gjort först</span></p>'
      + '<ul class="plista">' + Bank.PLATSER.map((p) => rad(p, vald)).join("") + (Bank.platsUppgifter(null).length ? rad(null, vald) : "") + "</ul>"
      + '<p class="tm-forklaring"><span class="stapel-forklaring"><span class="st-sjalv"></span> själv <span class="st-hjalp"></span> med hjälp <span class="st-inteklarad"></span> inte klarad <span class="st-ej"></span> ej gjord</span></p>';
    if (vald && vald !== senastVald) {
      const s = el.querySelector(".prad.vald");
      if (s) requestAnimationFrame(() => { const b = s.getBoundingClientRect(); if (b.top < 0 || b.top > innerHeight * 0.6) s.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); });
    }
    senastVald = vald;
  }

  // Kom ihåg om "Kan också komma här" är utfällt, så att det står kvar efter Tillbaka.
  document.addEventListener("toggle", (e) => {
    if (e.target.matches && e.target.matches("details.kan-ocksa")) Delar.installning.skriv("kanocksa", e.target.open ? "1" : "0");
  }, true);

  window.Vyer = window.Vyer || {};
  window.Vyer.tentan = { rita };
})();
