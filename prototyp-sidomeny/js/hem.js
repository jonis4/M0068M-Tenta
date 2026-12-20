// Hem (prototyp): tidslinje fram till tentan, en förenklad treemap (moduler i stället för kapitel) och en schemaruta.
// Rutorna är länkar till Kapitel och Schema.
(function () {
  "use strict";
  const { esc } = Delar;
  const pct = (x) => Math.round(x * 100) + " %";
  const steg = (a) => (a >= 1 ? 5 : a >= 0.75 ? 4 : a >= 0.5 ? 3 : a >= 0.25 ? 2 : 1);   // samma som kapitel.js

  // ---------- Tidslinjen ----------
  function tidslinje() {
    if (!Kurs.finns) return '<section class="hem-tid"><h2>Tidslinje</h2><p class="tyst">Kursens datum saknas i kursdata.js.</p></section>';
    const mods = Kurs.moduler(), idag = Kurs.idag();
    const start = mods[0].start, slut = Kurs.tenta, langd = Kurs.dagar(start, slut);
    const pos = (d) => Math.max(0, Math.min(100, (Kurs.dagar(start, d) / langd) * 100));
    const kvar = Kurs.dagar(idag, slut);
    const lage = kvar > 1 ? kvar + " dagar kvar till tentan, " + Kurs.medDag(slut)
      : kvar === 1 ? "Tentan är i morgon, " + Kurs.medDag(slut)
      : kvar === 0 ? "Tentan är i dag" : "Tentan var " + Kurs.medDag(slut);
    const pIdag = pos(idag);

    let bana = '<div class="tid-spar"></div><div class="tid-gjort" style="width:' + pIdag + '%"></div>';
    mods.forEach((m, i) => { if (i) bana += '<span class="tid-grans" style="left:' + pos(m.start) + '%"></span>'; });
    for (const p of Kurs.pass) bana += '<span class="tid-pass' + (p.dag < idag ? " varit" : "") + '" style="left:' + pos(p.dag) + '%"></span>';
    if (idag >= start && idag <= slut) bana += '<span class="tid-idag" style="left:' + pIdag + '%"><span>Idag</span></span>';
    bana += '<span class="tid-tenta" style="left:100%"><span>Tenta</span></span>';

    // Modulnamnen i två rader (varannan), så att korta moduler får plats.
    let etiketter = "";
    mods.forEach((m, i) => {
      const v = pos(m.start), b = pos(m.slut) - v;
      const nu = idag >= m.start && idag < m.slut;
      etiketter += '<span class="tid-etikett rad' + (i % 2) + (nu ? " nu" : "") + '" style="left:' + v + "%;max-width:" + Math.max(b * 2 - 1, 8) + '%" title="' + esc(m.namn) + '">'
        + esc(m.namn) + '<span class="tid-datum">' + esc(Kurs.kort(m.start)) + "</span></span>";
    });

    const lasbar = '<ol class="dold">' + mods.map((m) => "<li>" + esc(m.namn) + ": " + esc(Kurs.kort(m.start)) + " till " + esc(Kurs.kort(m.pass[m.pass.length - 1].dag))
      + (m.pass[m.pass.length - 1].dag < idag ? ", har varit" : "") + "</li>").join("") + "<li>Tentan " + esc(Kurs.medDag(slut)) + "</li></ol>";

    return '<section class="hem-tid" aria-labelledby="tid-rubrik">'
      + '<div class="hem-topp"><h2 id="tid-rubrik">Tidslinje</h2><span class="tyst siffror">' + esc(lage) + "</span></div>"
      + lasbar
      + '<div class="tid" aria-hidden="true"><div class="tid-bana">' + bana + '</div><div class="tid-etiketter">' + etiketter + "</div></div>"
      + "</section>";
  }

  // ---------- Förenklad treemap: en ruta per modul ----------
  function modulLage(g) {
    const ids = [...new Set(g.kapitel.flatMap((k) => { const u = Bank.kapitelUppgifter(k.id); return u.huvud.concat(u.ocksa); }))];
    return { andel: Bank.andel(ids, Status.status), antal: ids.length };
  }
  function minikarta(bredd, hojd) {
    const grupper = Bank.modulgrupper();
    const total = grupper.reduce((s, g) => s + g.vikt, 0);
    let h = '<span class="hem-tm" style="height:' + hojd + 'px">';
    for (const g of Bank.treemap(grupper, { x: 0, y: 0, b: bredd, h: hojd })) {
      const l = modulLage(g);
      const text = g.b >= 70 && g.h >= 40;
      h += '<span class="tm-ruta s' + steg(l.andel) + '" style="left:' + g.x + "px;top:" + g.y + "px;width:" + g.b + "px;height:" + g.h + 'px" title="'
        + esc(g.namn + ": " + pct(l.andel) + " gjort, " + pct(g.vikt / total) + " av tentan") + '">'
        + (text ? '<span class="tm-titel" style="-webkit-line-clamp:2">' + esc(g.namn) + '</span><span class="tm-andel">' + pct(l.andel) + "</span>" : "")
        + "</span>";
    }
    return h + "</span>";
  }
  function kapitelKort() {
    const grupper = Bank.modulgrupper();
    const besk = grupper.map((g) => g.namn + " " + pct(modulLage(g).andel)).join(", ");
    return '<a class="hem-kort" href="#/uppgifter/kapitel" aria-label="Kapitel: öppna kartan. Gjort per modul: ' + esc(besk) + '">'
      + '<span class="hem-topp"><span class="hem-namn">Kapitel</span><span class="hem-oppna">Öppna →</span></span>'
      + '<span class="hem-tm-plats"></span>'
      + '<span class="hem-not">Ytan: hur mycket modulen förekommer på tentan. Färgen: hur mycket du gjort.</span></a>';
  }

  // ---------- Schemarutan ----------
  function narDag(d) {
    const n = Kurs.dagar(Kurs.idag(), d);
    return n === 0 ? "I dag" : n === 1 ? "I morgon" : Kurs.medDag(d).replace(/^./, (c) => c.toUpperCase());
  }
  function schemaKort() {
    const k = Kurs.finns ? Kurs.kommande().slice(0, 3) : [];
    const rader = k.map((p) => '<span class="hem-pass"><span class="hem-pass-dag">' + esc(narDag(p.dag)) + '</span><span class="hem-pass-tid siffror">' + esc(p.start + "–" + p.slut) + "</span>"
      + '<span class="hem-pass-vad">Föreläsning ' + p.nr + " · " + esc(p.modulnamn) + (p.kapitel.length ? " · " + esc(p.kapitel.join(", ")) : "") + '<span class="tyst"> · ' + esc(p.sal) + "</span></span></span>").join("");
    const tom = !Kurs.finns ? "Schemat saknas i kursdata.js." : "Inga fler föreläsningar.";
    const efter = Kurs.finns && Kurs.dagar(Kurs.idag(), Kurs.tenta) >= 0 ? '<span class="hem-pass hem-pass-tenta"><span class="hem-pass-dag">' + esc(narDag(Kurs.tenta)) + '</span><span class="hem-pass-tid"></span><span class="hem-pass-vad">Tentan</span></span>' : "";
    return '<a class="hem-kort" href="#/schema">'
      + '<span class="hem-topp"><span class="hem-namn">Schema</span><span class="hem-oppna">Öppna →</span></span>'
      + '<span class="etikett">Kommande</span>'
      + '<span class="hem-passlista">' + (rader || '<span class="tyst">' + tom + "</span>") + efter + "</span></a>";
  }

  function rita(el) {
    document.title = "Hem · M0068M";
    el.innerHTML = "<h1>Hem</h1>" + tidslinje() + '<div class="hem-rad">' + kapitelKort() + schemaKort() + "</div>";
    const plats = el.querySelector(".hem-tm-plats");
    const bredd = Math.max(200, Math.floor(plats.clientWidth));
    plats.innerHTML = minikarta(bredd, bredd < 400 ? 240 : 200);
  }

  let timer = null;
  window.addEventListener("resize", () => {
    clearTimeout(timer);
    timer = setTimeout(() => { if (/^#\/(hem)?$/.test(location.hash) || location.hash === "") Router.rendera(false); }, 150);
  });

  window.Vyer = window.Vyer || {};
  window.Vyer.hem = { rita };
})();
