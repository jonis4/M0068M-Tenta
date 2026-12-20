// Uppgifter · Kapitel (AI/layout.md §3): treemap över kapitlen, grupperad per modul.
//   #/uppgifter/kapitel          treemapen (eller listan "Svagast först")
//   #/uppgifter/kapitel/15.5     samma, med kapitlet utfällt under (DESIGNLAG L8)
// Yta = kapitlets vikt på tentan (Bank.kapitelVikter). Färg = andel gjort (Bank.andel), röd → grön.
(function () {
  "use strict";
  const { esc } = Delar;
  const MODULRAD = 20;   // px för modulens namn överst i modulrutan

  const pct = (x) => Math.round(x * 100) + " %";
  // Fem färgsteg. Grönast (5) bara när allt är gjort själv (beslut 2026-12-19).
  const steg = (a) => (a >= 1 ? 5 : a >= 0.75 ? 4 : a >= 0.5 ? 3 : a >= 0.25 ? 2 : 1);
  const kapitelIds = (kid) => { const k = Bank.kapitelUppgifter(kid); return k.huvud.concat(k.ocksa); };

  function kapitelLage(kid) {
    const ids = kapitelIds(kid);
    const r = Bank.rakna(ids, Status.status);
    return { ids, andel: Bank.andel(ids, Status.status), r, antal: ids.length };
  }
  const tillganglig = (k, l, total) => k.id + " " + k.titel + ": " + pct(l.andel) + " gjort (" + l.r.sjalv + " själv, " + l.r.hjalp + " med hjälp, " + Delar.inteKlarad(l.r.inteklarad) + " av " + l.antal + "), "
    + pct(k.vikt / total) + " av tentans vikt";

  // ---------- Treemapen ----------
  function treemap(bredd, hojd, vald) {
    const grupper = Bank.modulgrupper();
    const total = grupper.reduce((s, g) => s + g.vikt, 0);
    let h = '<div class="treemap" style="height:' + hojd + 'px" role="group" aria-label="Kapitlen, ytan efter vikt på tentan">';
    for (const g of Bank.treemap(grupper, { x: 0, y: 0, b: bredd, h: hojd })) {
      h += '<div class="tm-modul" role="presentation" style="left:' + g.x + "px;top:" + g.y + "px;width:" + g.b + "px;height:" + g.h + 'px">'
        + (g.h > MODULRAD + 30 ? '<span class="tm-modulnamn" aria-hidden="true">' + esc(g.namn) + "</span>" : "") + "</div>";
      const inre = g.h > MODULRAD + 30 ? { x: g.x, y: g.y + MODULRAD, b: g.b, h: g.h - MODULRAD } : g;
      for (const k of Bank.treemap(g.kapitel, inre)) {
        const l = kapitelLage(k.id);
        // Hur mycket text som får plats: nummer + procent, och titeln i hela rader (14 px per rad).
        const medAndel = k.b >= 46 && k.h >= 44, medNr = k.b >= 34 && k.h >= 24;
        const titelRader = k.b >= 80 ? Math.floor((k.h - 12 - 4 - 16 - 16) / 14) : 0;
        h += '<a class="tm-ruta s' + steg(l.andel) + (k.id === vald ? " vald" : "") + '" href="#/uppgifter/kapitel/' + esc(k.id) + '"'
          + ' style="left:' + k.x + "px;top:" + k.y + "px;width:" + k.b + "px;height:" + k.h + 'px"'
          + ' aria-label="' + esc(tillganglig(k, l, total)) + '"' + (k.id === vald ? ' aria-current="true"' : "") + ">"
          + (medNr ? '<span class="tm-nr">' + esc(k.id) + "</span>" : "")
          + (medAndel && titelRader > 0 ? '<span class="tm-titel" style="-webkit-line-clamp:' + titelRader + '">' + esc(k.titel) + "</span>" : "")
          + (medAndel ? '<span class="tm-andel">' + pct(l.andel) + "</span>" : "")
          + "</a>";
      }
    }
    return h + "</div>";
  }

  function forklaring() {
    const utan = Bank.kapitelUtanUppgifter();
    return '<p class="tm-forklaring">Rutans storlek: hur mycket kapitlet förekommer på tentan (Thomas uppgifter väger tre gånger mer). '
      + "Färg och procent: hur mycket av kapitlets uppgifter du gjort, där med hjälp ger 1 poäng och själv 3. "
      + '<span class="tm-skala" aria-hidden="true"><span class="s1">0 %</span><span class="s2"></span><span class="s3"></span><span class="s4"></span><span class="s5">100 %</span></span></p>'
      + (utan.length ? '<p class="tm-forklaring">Inga uppgifter: ' + esc(utan.join(", ")) + ".</p>" : "");
  }

  // ---------- Listan "Svagast först" ----------
  function lista(vald) {
    const v = Bank.kapitelVikter(), total = Object.values(v).reduce((a, b) => a + b, 0);
    const rader = Bank.modulgrupper().flatMap((g) => g.kapitel).map((k) => Object.assign({}, k, kapitelLage(k.id)))
      .sort((a, b) => a.andel - b.andel || b.vikt - a.vikt);
    return '<ul class="klista">' + rader.map((k) => '<li><a class="krad' + (k.id === vald ? " vald" : "") + '" href="#/uppgifter/kapitel/' + esc(k.id) + '"' + (k.id === vald ? ' aria-current="true"' : "") + ">"
      + '<span class="krad-nr">' + esc(k.id) + '</span><span class="krad-titel">' + esc(k.titel) + "</span>"
      + '<span class="krad-vikt">' + pct(k.vikt / total) + " av tentan</span>"
      + '<span class="krad-andel s' + steg(k.andel) + '">' + pct(k.andel) + "</span></a>"
      + (k.id === vald ? utfallt(k.id) : "") + "</li>").join("") + "</ul>" + forklaring();
  }

  // ---------- Ett kapitel, utfällt ----------
  function utfallt(kid) {
    const info = Bank.kapitelInfo(kid);
    if (!info) return "";
    const v = Bank.kapitelVikter(), total = Object.values(v).reduce((a, b) => a + b, 0);
    const k = Bank.kapitelUppgifter(kid), l = kapitelLage(kid);
    const fran = "kapitel:" + kid;
    const huvud = Filter.ordna(k.huvud), ocksa = Filter.ordna(k.ocksa);
    const alla = huvud.concat(ocksa);
    const nasta = Bank.forstAttOva(alla, Status.status);
    const bok = Bank.iBoken(kid);
    let bokrad = "";
    if (bok) {
      const d = ["Adams s. " + bok.sida];
      if (bok.standard && bok.standard.length) d.push("rekommenderade uppgifter " + bok.standard.join(", "));
      if (bok.pabyggnad && bok.pabyggnad.length) d.push("påbyggnad " + bok.pabyggnad.join(", "));
      bokrad = '<p class="kap-bok"><span class="etikett">I boken</span> ' + esc(d.join(" · ")) + (bok.anmarkning ? ". " + esc(bok.anmarkning) : "") + "</p>";
    }
    return '<section class="kapitel-utfallt" id="kapitel-utfallt" tabindex="-1" aria-labelledby="kap-rubrik">'
      + '<h2 id="kap-rubrik">' + esc(kid + " " + info.titel) + "</h2>"
      + '<p class="meta">' + pct(v[kid] / total) + " av tentans vikt · " + l.antal + " uppgifter · " + esc(Delar.framsteg(l.r, l.antal)) + "</p>"
      + bokrad
      + (nasta ? '<p><a class="huvudhandling" href="' + esc(Delar.uppgiftHref(nasta, fran)) + '">Öva det här kapitlet →</a></p>' : "")
      + Filter.html(alla.length, l.antal, k.huvud.concat(k.ocksa))
      + (huvud.length ? '<h3 class="etikett">Huvudkapitel här</h3>' + Delar.uppgiftslista(huvud, fran, { visaKalla: true }) : "")
      // Jonatan 2026-12-20: uppgifterna där kapitlet bara ingår delvis hopfällda, så att det syns att de inte är huvudsaken
      // (som Kan också komma här i Tentan). Öppen om kapitlet inte är huvudkapitel för någon uppgift.
      + (ocksa.length ? '<details class="hopfalld kap-ocksa"' + (!huvud.length || Delar.installning.las("kapocksa", "0") === "1" ? " open" : "") + ">"
        + "<summary>Ingår delvis (" + ocksa.length + ")</summary>"
        + '<p class="tyst">Uppgifter som har ett annat huvudkapitel men där ' + esc(kid) + " också används.</p>"
        + '<ul class="ulista">' + ocksa.map((id) => Delar.uppgiftsrad(id, fran, { visaKalla: true })).join("") + "</ul></details>" : "")
      + (!alla.length ? '<p class="tyst">Inga uppgifter i kapitlet passar filtret.</p>' : "")
      + "</section>";
  }

  // ---------- Vyn ----------
  let senastVald = null;
  function rita(el, adr, topp) {
    // S8 (förslag 5): på smal skärm har kartan många små rutor utan text; där är Svagast först förvalt tills man väljer själv.
    const sort = Delar.installning.las("kapitelsort", matchMedia("(max-width: 40rem)").matches ? "svagast" : "karta");
    const vald = adr.val && Bank.kapitelInfo(adr.val) ? adr.val : null;
    const flikar = '<div class="flikar" role="group" aria-label="Visa kapitlen som">'
      + [["karta", "Karta"], ["svagast", "Svagast först"]].map(([id, n]) => '<button type="button" class="flik" data-kapitelsort="' + id + '" aria-pressed="' + (id === sort) + '">' + n + "</button>").join("") + "</div>";
    if (sort === "svagast") {
      el.innerHTML = topp + flikar + lista(vald);
    } else {
      // Bredden mäts på main-ytan; höjden följer bredden men är aldrig för låg för att rutorna ska gå att läsa.
      el.innerHTML = topp + flikar + '<div class="tm-plats"></div>';
      const plats = el.querySelector(".tm-plats");
      const bredd = Math.max(280, Math.floor(plats.clientWidth));
      const hojd = bredd < 500 ? 620 : Math.round(Math.max(440, Math.min(bredd * 0.62, 560)));
      plats.innerHTML = treemap(bredd, hojd, vald) + forklaring() + (vald ? utfallt(vald) : "");
    }
    // Ett nytt kapitel valt: visa det utfällda kapitlet (det ligger under kartan).
    if (vald && vald !== senastVald) {
      const s = el.querySelector("#kapitel-utfallt");
      // Fokus följer med (S7.1): rutan man tryckte på ritas om, så utan detta hamnar tangentbordet överst på sidan.
      if (s) requestAnimationFrame(() => { s.focus({ preventScroll: true }); s.scrollIntoView({ block: "start", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); });
    }
    senastVald = vald;
  }

  document.addEventListener("toggle", (e) => {
    if (e.target.matches && e.target.matches("details.kap-ocksa")) Delar.installning.skriv("kapocksa", e.target.open ? "1" : "0");
  }, true);
  document.addEventListener("click", (e) => {
    const s = e.target.closest("[data-kapitelsort]");
    if (!s) return;
    Delar.installning.skriv("kapitelsort", s.dataset.kapitelsort);
    Router.rendera(false);
  });
  // Ny fönsterbredd: rita kartan igen.
  let timer = null;
  window.addEventListener("resize", () => {
    clearTimeout(timer);
    timer = setTimeout(() => { if (location.hash.startsWith("#/uppgifter/kapitel")) Router.rendera(false); }, 150);
  });

  window.Vyer = window.Vyer || {};
  window.Vyer.kapitel = { rita };
})();
