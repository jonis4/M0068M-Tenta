// Hem (S7.2–S7.3, AI/S7-plan.md): tidslinje fram till tentan och en förenklad treemap (moduler i stället för kapitel),
// som är en länk till Kapitel. Ingen huvudhandling (beslut 3), inga ramar (beslut A) och inga föreläsningar (Jonatan 2026-12-19).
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
    const lage = kvar > 1 ? kvar + " dagar kvar till tentan, " + Kurs.medDag(slut)
      : kvar === 1 ? "Tentan är i morgon, " + Kurs.medDag(slut)
      : kvar === 0 ? "Tentan är i dag" : "Tentan var " + Kurs.medDag(slut);

    // Jonatan 2026-12-20, andra varvet ("alldeles för komplicerade"): bara ett hum om hur långt det är kvar.
    // En linje; dagar som varit fylls i, helger diskret mörkare, jul och nyår (dagar man kanske inte pluggar) markerade och namngivna.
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

  // ---------- Fortsätt (S8, förslag 1) ----------
  // En tyst rad överst (ingen huvudhandling, beslut 3): nästa ogjorda uppgift i listan där man senast var, räknat
  // från den uppgiften. Har man inte öppnat någon (eller allt där är gjort): första uppgiften att öva på plats 1–6
  // på Thomas tentor, i Tentans ordning (inte klarade först, sedan ej gjorda).
  const gjord = (id) => { const s = Status.status(id); return s === "sjalv" || s === "hjalp"; };
  function fortsatt() {
    let s = null;
    try { s = JSON.parse(localStorage.getItem("m0068m.tentasida.senast")); } catch (e) { /* ingen */ }
    let etikett = "Börja", id = null, fran = null, var_ = "";
    if (s && Bank.uppgift(s.id)) {
      const k = Delar.kontext(s.id, s.fran), i = Math.max(0, k.ids.indexOf(s.id));
      id = k.ids.slice(i).concat(k.ids.slice(0, i)).find((x) => !gjord(x)) || null;
      if (id) { etikett = "Fortsätt"; fran = k.fran; var_ = String(k.fran || "").startsWith("tillfalle:") ? "nästa ogjorda där du slutade" : "från " + k.namn; }
    }
    if (!id) {
      for (const p of Bank.PLATSER) {
        const d = Bank.platsDelar(p), x = Bank.forstAttOva(d.karna, Status.status);
        if (x && !gjord(x)) { id = x; fran = "plats:" + p; var_ = "uppgift " + p + " på tentan"; if (s) etikett = "Öva vidare"; break; }
      }
    }
    if (!id) return "";
    const u = Bank.uppgift(id);
    return '<a class="hem-fortsatt" href="' + esc(Delar.uppgiftHref(id, fran)) + '"><span><b>' + etikett + ": " + esc(Delar.uppgiftNamn(u)) + "</b>"
      + '<small>' + esc(Delar.tillfalleKort(u.tillfalle)) + " · " + esc(var_) + '</small></span><span class="pil" aria-hidden="true">→</span></a>';
  }

  // ---------- Förenklad treemap: en ruta per modul ----------
  function modulLage(g) {
    const ids = [...new Set(g.kapitel.flatMap((k) => { const u = Bank.kapitelUppgifter(k.id); return u.huvud.concat(u.ocksa); }))];
    return { andel: Bank.andel(ids, Status.status), antal: ids.length };
  }
  // Bara kursens moduler: "Utanför kursens moduler" (kapitel 15.7) blev en namnlös remsa och finns kvar i Kapitel.
  const moduler = () => Bank.modulgrupper().filter((g) => g.id !== "utanfor");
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
        + (text && nr ? '<span class="tm-nr">' + nr + "</span>" : "") + (text ? '<span class="tm-titel" style="-webkit-line-clamp:2">' + esc(g.namn) + '</span><span class="tm-andel">' + pct(l.andel) + " gjort</span>" : "")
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
    document.title = "Hem · M0068M";
    el.innerHTML = "<h1>Hem</h1>" + fortsatt() + tidslinje() + kapitelKort();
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
