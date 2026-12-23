// Hem (S7.2–S7.3, AI/S7-plan.md): tidslinje fram till tentan och en förenklad treemap (moduler i stället för kapitel),
// som är en länk till Kapitel. Överst dagarna till tentan, dagens ämne och sidans enda huvudknapp, till höger dagens pass
// (Schema.hemLage; S11, Jonatan 2026-12-23). På smal skärm: toppen, passen, tidslinjen, kartan. Inga föreläsningar.
(function () {
  "use strict";
  const { esc } = Delar;
  const pct = (x) => Math.round(x * 100) + " %";
  const steg = (a) => (a >= 1 ? 5 : a >= 0.75 ? 4 : a >= 0.5 ? 3 : a >= 0.25 ? 2 : 1);   // samma som kapitel.js

  // ---------- Tidslinjen ----------
  // Jonatan 2026-12-20: börjar efter modul 5 (där Repetition tar vid) och visar varje dag fram till tentan,
  // med helger och röda dagar. Modulerna före syns inte längre på Hem.
  function tidslinje() {
    if (!Kurs.finns) return '<section class="hem-tid"><h2>Tidslinje</h2><p class="tyst">Kursens datum saknas i kursdata.js.</p></section>';
    const mods = Kurs.moduler(), idag = Kurs.idag(), slut = Kurs.tenta;
    const m5 = mods.find((m) => m.id === "m5");
    const start = m5 ? m5.slut : mods[0].start;
    const n = Kurs.dagar(start, slut) + 1;            // dagarna från start till och med tentadagen
    const pos = (i) => (i / n) * 100;
    const kvar = Kurs.dagar(idag, slut);
    const lage = (kvar >= 0 ? "Tenta " : "Tentan var ") + Kurs.medDag(slut);   // dagarna kvar står i toppen (S11)

    // Jonatan 2026-12-20, andra varvet ("alldeles för komplicerade"): bara ett hum om hur långt det är kvar.
    // En linje; dagar som varit fylls i, helger diskret mörkare, jul och nyår (dagar man kanske inte pluggar) mörkare grå och namngivna (S11: var röda).
    const LEDIG = { julafton: "Jul", juldagen: "Jul", "annandag jul": "Jul", "nyårsafton": "Nyår", "nyårsdagen": "Nyår" };
    let celler = "";
    const grupper = [];
    for (let i = 0; i < n; i++) {
      const d = Kurs.plus(start, i), t = Kurs.dagtyp(d), sista = i === n - 1, ledig = LEDIG[t.namn];
      const typ = sista ? "tenta" : d < idag ? "forbi" : ledig ? "ledig" : t.typ !== "vardag" ? "helg" : "vardag";
      if (ledig) { const g = grupper[grupper.length - 1]; if (g && g.namn === ledig && g.till === i - 1) g.till = i; else grupper.push({ namn: ledig, fran: i, till: i }); }
      celler += '<span class="tid-dag ' + typ + (i && d.getDay() === 1 ? " man" : "") + '" title="' + esc(Kurs.medDag(d) + (sista ? ", tentan" : t.namn && t.typ !== "helg" ? ", " + t.namn : "")) + '"></span>';
    }
    let bana = '<div class="tid-dagar">' + celler + "</div>";
    const iIdag = Kurs.dagar(start, idag), pIdag = pos(iIdag);
    // Idag-etiketten står till höger om strecket, efter 70 % till vänster; de sista 14 % bara ett kort streck (krockar annars med "Tenta").
    if (idag >= start && idag < slut) bana += '<span class="tid-idag' + (pIdag > 86 ? " kort" : pIdag > 70 ? " vanster" : "") + '" style="left:' + pIdag + '%">'
      + (pIdag > 86 ? "" : "<span>Idag</span>") + "</span>";
    bana += '<span class="tid-tenta" style="left:100%"><span>Tenta</span></span>';

    const etiketter = grupper.map((g) => '<span class="tid-ledig" style="left:' + pos(g.fran) + "%;width:" + pos(g.till - g.fran + 1) + '%">' + esc(g.namn) + "</span>").join("");
    const lasbar = '<p class="dold">Från ' + esc(Kurs.medDag(start)) + " till tentan " + esc(Kurs.medDag(slut)) + "."
      + grupper.map((g) => " " + g.namn + ": " + Kurs.kort(Kurs.plus(start, g.fran)) + (g.till > g.fran ? "–" + Kurs.kort(Kurs.plus(start, g.till)) : "") + ".").join("") + "</p>";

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
  // Bara kursens moduler: "Utanför kursens moduler" (kapitel 15.7) blev en namnlös remsa och finns kvar i Kapitel.
  const moduler = () => Bank.modulgrupper().filter((g) => g.id !== "utanfor");
  // Mjukt bindestreck i de långa namnen, så att de bryts mellan orden i smala rutor (S11: "Multipelintegral-er").
  const brytbart = (namn) => esc(namn).replace(/([a-zåäö]{4,})(integraler|problem)$/, "$1&shy;$2");
  function minikarta(bredd, hojd) {
    const grupper = moduler();
    const total = grupper.reduce((s, g) => s + g.vikt, 0);
    let h = '<span class="hem-tm" style="height:' + hojd + 'px">';
    for (const g of Bank.treemap(grupper, { x: 0, y: 0, b: bredd, h: hojd })) {
      const l = modulLage(g);
      const text = g.b >= 70 && g.h >= 40;
      const nr = /^m(\d+)$/.test(g.id) ? "Modul " + g.id.slice(1) : "";   // Jonatan 2026-12-20: modulnummer på varje block
      h += '<span class="tm-ruta s' + steg(l.andel) + '" style="left:' + g.x + "px;top:" + g.y + "px;width:" + g.b + "px;height:" + g.h + 'px" title="'
        + esc((nr ? nr + ", " : "") + g.namn + ": " + pct(l.andel) + " gjort, " + pct(g.vikt / total) + " av tentan") + '">'
        + (text && nr ? '<span class="tm-nr">' + nr + "</span>" : "") + (text ? '<span class="tm-titel" style="-webkit-line-clamp:2">' + brytbart(g.namn) + '</span><span class="tm-andel">' + pct(l.andel) + "</span>" : "")
        + "</span>";
    }
    return h + "</span>";
  }
  function kapitelKort() {
    const grupper = moduler();
    const besk = grupper.map((g) => (/^m\d+$/.test(g.id) ? "modul " + g.id.slice(1) + " " : "") + g.namn + " " + pct(modulLage(g).andel)).join(", ");
    return '<a class="hem-kort" href="#/uppgifter/kapitel" aria-label="Kapitel: öppna kartan. Gjort per modul: ' + esc(besk) + '">'
      + '<span class="hem-namn">Kapitel →</span>'
      + '<span class="hem-tm-plats"></span>'
      + '<span class="hem-not">Ytan: hur mycket modulen förekommer på tentan. Färgen: hur mycket du gjort.</span></a>';
  }

  function rita(el) {
    document.title = "Hem · M0068M";   // Tillbaka-länkarna tar namnet härifrån, inte ur rubriken
    const l = Schema.hemLage();
    el.innerHTML = '<div class="hem-skal' + (l.ruta ? "" : " utan-ruta") + '"><header class="hem-start"><h1>' + esc(l.rubrik) + "</h1>"
      + (l.rad ? '<p class="hem-rad">' + l.rad + "</p>" : "")
      + (l.knapp ? '<a class="huvudhandling" href="' + esc(l.knapp.href) + '">' + esc(l.knapp.text) + "</a>" : "") + "</header>"
      + l.ruta + '<div class="hem-ark">' + tidslinje() + kapitelKort() + "</div></div>";
    const plats = el.querySelector(".hem-tm-plats");
    const bredd = Math.max(200, Math.floor(plats.clientWidth));
    plats.innerHTML = minikarta(bredd, bredd < 400 ? 200 : 140);   // S8 (förslag 6): lägre, rutorna var nästan tomma
  }

  let timer = null;
  window.addEventListener("resize", () => {
    clearTimeout(timer);
    timer = setTimeout(() => { if (/^#\/(hem)?$/.test(location.hash) || location.hash === "") Router.rendera(false); }, 150);
  });

  window.Vyer = window.Vyer || {};
  window.Vyer.hem = { rita };
})();
