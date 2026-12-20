// Schema (prototyp): föreläsningarna ur kursverktygets kurs.json, vecka för vecka, och tentan.
// Kapitlen länkar till Kapitel-sidan. (I sida/ är Schema fortfarande en platshållare, beslut E.)
(function () {
  "use strict";
  const { esc } = Delar;

  function kapLank(id) {
    return Bank.kapitelInfo(id) ? '<a href="#/uppgifter/kapitel/' + esc(id) + '">' + esc(id) + "</a>" : esc(id);
  }

  function rita(el) {
    document.title = "Schema · M0068M";
    if (!Kurs.finns) { el.innerHTML = '<h1>Schema</h1><p class="tyst">Schemat saknas i kursdata.js.</p>'; return; }
    const idag = Kurs.idag();
    const nasta = Kurs.kommande()[0];
    const veckor = new Map();
    for (const p of Kurs.pass) {
      const v = Kurs.vecka(p.dag);
      if (!veckor.has(v)) veckor.set(v, []);
      veckor.get(v).push(p);
    }
    let h = '<div class="uppgifter-topp"><h1>Schema</h1><p class="tyst siffror">Tentan ' + esc(Kurs.medDag(Kurs.tenta)) + " " + Kurs.tenta.getFullYear()
      + (Kurs.dagar(idag, Kurs.tenta) >= 0 ? " · " + Kurs.dagar(idag, Kurs.tenta) + " dagar kvar" : "") + "</p></div>";
    for (const [v, lista] of veckor) {
      h += '<section class="sch-vecka"><h2 class="etikett">Vecka ' + v + "</h2><ul class=\"sch-lista\">";
      for (const p of lista) {
        const klass = p === nasta ? " nasta" : p.dag < idag ? " varit" : "";
        h += '<li class="sch-rad' + klass + '"><span class="sch-dag siffror">' + esc(Kurs.medDag(p.dag)) + '</span><span class="sch-tid siffror">' + esc(p.start + "–" + p.slut) + "</span>"
          + '<span class="sch-vad">Föreläsning ' + p.nr + " · " + esc(p.modulnamn) + (p.kapitel.length ? '<span class="sch-kap"> · ' + p.kapitel.map(kapLank).join(", ") + "</span>" : "") + "</span>"
          + '<span class="sch-sal tyst">' + esc(p.sal) + (p === nasta ? ' <span class="sch-markor">Nästa</span>' : "") + "</span></li>";
      }
      h += "</ul></section>";
    }
    h += '<section class="sch-vecka"><h2 class="etikett">Vecka ' + Kurs.vecka(Kurs.tenta) + '</h2><ul class="sch-lista"><li class="sch-rad tenta"><span class="sch-dag siffror">' + esc(Kurs.medDag(Kurs.tenta))
      + '</span><span class="sch-tid"></span><span class="sch-vad">Tentan</span><span class="sch-sal"></span></li></ul></section>';
    h += '<p class="tertiar">Ur kursverktygets kurs.json. Räkneövningar och salar för tentan står inte i underlaget.</p>';
    el.innerHTML = h;
  }

  window.Vyer = window.Vyer || {};
  window.Vyer.schema = { rita };
})();
