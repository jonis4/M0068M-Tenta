// Tentaläget (AI/layout.md §6). Fokusläge: ingen nav, inga lösningar, en timer.
//   #/tentalage/ny/<tillfälle>   startsidan för en tenta (Thomas, M0055M, AI-tentorna)
//   #/tentalage/ny/slump         startsidan för en slumpad tenta (en uppgift per plats 1–6)
//   #/tentalage/<n>              uppgift n under tentan, och efter inlämning i genomgången
// En pågående tenta sparas i webbläsaren och överlever omladdning och flikbyte. Timern räknas alltid
// från starttiden. Så länge en tenta pågår leder alla andra adresser tillbaka hit (router.js).
(function () {
  "use strict";
  const { esc, md } = Delar;
  const TENTOR = ["stromberg", "m0055m", "ai-genererad"];
  const SLUMP_POANG = 5;   // en slumpad uppgift räknas som en uppgift på Thomas tentor
  const STANDARD_TID_H = 5;

  // ---------- Sparat läge ----------
  let tl = (() => { try { return JSON.parse(Delar.installning.las("tentalage", "null")); } catch (e) { return null; } })();
  if (tl && (!Array.isArray(tl.uppgifter) || !tl.uppgifter.every((id) => Bank.uppgift(id)))) tl = null;   // gammal eller trasig
  let fraga = null;   // null | "avbryt" | "lamna"
  const spara = () => {
    try { if (tl) localStorage.setItem("m0068m.tentasida.tentalage", JSON.stringify(tl)); else localStorage.removeItem("m0068m.tentasida.tentalage"); }
    catch (e) { /* utan lagring fungerar tentan så länge fliken är öppen */ }
  };

  // ---------- Vad som ska skrivas ----------
  const kanSkrivas = (t) => !!t && TENTOR.includes(t.kategori) && t.uppgifter.length > 0;
  function upplagg(kalla) {
    if (kalla === "slump") {
      return { typ: "slump", tillfalle: null, namn: "Slumpad tenta", tidMin: STANDARD_TID_H * 60, tidAntagen: false, granser: [], tillbaka: "#/uppgifter/tentan" };
    }
    const t = Bank.tillfalle(kalla);
    if (!kanSkrivas(t)) return null;
    return { typ: "tillfalle", tillfalle: t.id, namn: t.namn, tidMin: (t.skrivtid_h || STANDARD_TID_H) * 60, tidAntagen: !t.skrivtid_h,
      granser: t.betygsgranser || [], tillbaka: "#/uppgifter/kalla/" + t.id };
  }
  const maxPoang = (id) => (tl && tl.typ === "slump" ? SLUMP_POANG : Bank.uppgift(id).poang || 0);

  // ---------- Text ----------
  const tidText = (min) => { const h = Math.floor(min / 60), m = min % 60; return h ? h + " h" + (m ? " " + m + " min" : "") : m + " min"; };
  function timerText() {
    if (!tl) return "";
    const slut = tl.inlamnad ? Date.parse(tl.inlamnad) : Date.now();
    const gatt = Math.max(0, Math.floor((slut - Date.parse(tl.start)) / 1000));
    if (tl.inlamnad) return "Inlämnad efter " + tidText(Math.floor(gatt / 60));
    if (tl.timerDold) return "Tiden är dold";
    const kvar = tl.tidMin * 60 - gatt;
    if (kvar <= 0) return "Tiden är ute";
    // Hela minuter, avrundat uppåt (S7.4, beslut 7): inga sekunder som tickar i ögonvrån i fem timmar.
    return "Kvar " + tidText(Math.ceil(kvar / 60));
  }
  const poangText = (x) => String(x).replace(".", ",");
  // Jämförelseraden när tentan saknar egna gränser: Thomas gränser ur datan.
  function jamforGranser() {
    const t = Bank.thomasGranser();
    const text = (x) => x.betygsgranser.map((b) => b.betyg + " från " + b.fran + " p").join(", ");
    if (!t.length || !t.every((x) => text(x) === text(t[0]))) return "";   // olika gränser: ingen förenklad rad
    return "Som jämförelse gällde på Thomas tentor " + Delar.ochLista(t.map((x) => x.namn.replace(/^Tenta /, ""))) + ": " + text(t[0]) + ".";
  }
  function resultat() {
    const ids = tl.uppgifter;
    const ifyllda = ids.filter((id) => tl.poang[id] != null);
    const summa = ifyllda.reduce((s, id) => s + tl.poang[id], 0);
    const max = ids.reduce((s, id) => s + maxPoang(id), 0);
    // Betyget först när alla uppgifter har poäng, annars vore det missvisande.
    const alla = ifyllda.length === ids.length;
    const b = alla ? Bank.betyg(summa, tl.granser) : null;
    // Kort, så att raden får plats (S7.6). Betyget dyker upp när sista poängen är ifylld.
    return poangText(summa) + " av " + max + " p" + (b ? " · betyg " + b : "") + (alla ? "" : " · " + ifyllda.length + " av " + ids.length + " ifyllda");
  }

  // ---------- Startsidan ----------
  function start(el, kalla) {
    const u = upplagg(kalla);
    if (!u) { el.innerHTML = '<h1>Tentan finns inte</h1><p><a href="#/uppgifter/kalla">Till Uppgifter</a></p>'; return; }
    document.title = "Tentaläge · " + u.namn + " · M0068M";
    const t = u.tillfalle ? Bank.tillfalle(u.tillfalle) : null;
    const rader = [];
    if (t) {
      const p = t.uppgifter.map((id) => Bank.uppgift(id).poang);
      const lika = p.every((x) => x === p[0]);
      rader.push(t.uppgifter.length + " uppgifter " + (lika ? "à " + p[0] + " p" : "(" + Math.min(...p) + "–" + Math.max(...p) + " p)") + ", " + p.reduce((a, b) => a + b, 0) + " p totalt.");
      rader.push(u.tidAntagen ? "Skrivtiden står inte i underlaget, 5 h antas." : "Skrivtid " + tidText(u.tidMin) + ".");
      if (t.hjalpmedel) rader.push("Hjälpmedel: " + t.hjalpmedel + ".");
      if ((t.alternativa_uppgifter || []).length) rader.push(Delar.ochLista(t.alternativa_uppgifter.map((id) => Delar.uppgiftNamn(Bank.uppgift(id)))) + " ingår inte.");
      rader.push(u.granser.length ? "Betygsgränser: " + u.granser.map((b) => b.betyg + " från " + b.fran + " p").join(", ") + "."
        : "Betygsgränserna står inte i underlaget. " + (t.kategori === "stromberg" ? jamforGranser() : ""));
    } else {
      rader.push("6 uppgifter, en för varje plats på Thomas tentor, valda bland de uppgifter som liknar hans (samma som stapeln i Tentan räknar). Uppgifter du inte gjort väljs först.");
      rader.push("Varje uppgift räknas som " + SLUMP_POANG + " p, 30 p totalt. Skrivtid " + tidText(u.tidMin) + ".");
      rader.push("Varifrån uppgifterna kommer syns först i genomgången. " + jamforGranser());
    }
    el.innerHTML = Delar.kontextrad(u.tillbaka, t ? "" : "Tentan")
      + '<h1>' + esc(u.namn) + '</h1><p class="meta tl-under">Tentaläge</p>'
      + '<div class="tl-omfang">' + rader.map((r) => "<p>" + esc(r).replace(/(\d) (p|h)\b/g, "$1&nbsp;$2") + "</p>").join("") + "</div>"
      + '<p class="tyst tl-regler">Under tentan syns ingen navigering och inga lösningar. Timern går även om du byter flik eller laddar om sidan, och du kan dölja den. '
      + "När du lämnat in går du igenom uppgift för uppgift med lösningen, fyller i dina poäng och markerar hur det gick.</p>"
      + Delar.strategiRad(12)   // På tentan: hard start, jump to easy
      + '<p><button type="button" class="knapp" data-tl="starta" data-kalla="' + esc(kalla) + '">Starta tentan</button></p>';
  }

  // ---------- Under tentan och i genomgången ----------
  let aktuell = null;   // { forra, nasta } för tangentbordet
  function uppgift(el, nr) {
    const n = tl.uppgifter.length;
    const i = Math.min(Math.max((+nr || 1) - 1, 0), n - 1);
    if (tl.aktuell !== i + 1) { tl.aktuell = i + 1; spara(); }
    const id = tl.uppgifter[i], u = Bank.uppgift(id);
    const genomgang = !!tl.inlamnad;
    document.title = (genomgang ? "Genomgång" : "Tentaläge") + " · " + tl.namn + " · M0068M";
    const href = (j) => "#/tentalage/" + (j + 1);
    aktuell = { forra: i > 0 ? href(i - 1) : null, nasta: i + 1 < n ? href(i + 1) : null };

    const knappar = genomgang
      ? '<button type="button" class="lank" data-tl="avsluta">Avsluta genomgången</button>'
      : '<button type="button" class="lank" data-tl="timer">' + (tl.timerDold ? "Visa tiden" : "Dölj tiden") + "</button>"
        + '<button type="button" class="lank" data-tl="lamna">Lämna in</button>'
        + '<button type="button" class="lank" data-tl="avbryt">Avbryt</button>';
    let f = "";
    if (fraga === "avbryt") {
      f = '<div class="tl-fraga" role="alert"><p>Avbryta tentan? Tiden och det du skrivit in här försvinner. Statusen på uppgifterna ändras inte.</p>'
        + '<p class="tl-fraga-knappar"><button type="button" class="knapp-farlig" data-tl="avbryt-ok">Avbryt tentan</button>'
        + '<button type="button" class="lank" data-tl="fortsatt">Fortsätt skriva</button></p></div>';
    } else if (fraga === "lamna") {
      f = '<div class="tl-fraga" role="alert"><p>Lämna in? Sedan visas lösningarna och du går igenom tentan uppgift för uppgift.</p>'
        + Delar.strategiRad(14)   // På tentan: kontrollera svaren
        + '<p class="tl-fraga-knappar"><button type="button" class="knapp" data-tl="lamna-ok">Lämna in</button>'
        + '<button type="button" class="lank" data-tl="fortsatt">Fortsätt skriva</button></p></div>';
    }
    const nrlista = tl.uppgifter.map((x, j) => {
      const klar = genomgang && tl.poang[x] != null;
      return '<a href="' + href(j) + '"' + (j === i ? ' aria-current="page"' : "") + (klar ? ' class="ifylld" title="Poäng ifyllda"' : "")
        + ' aria-label="Uppgift ' + (j + 1) + (klar ? ", poäng ifyllda" : "") + '">' + (j + 1) + "</a>";
    }).join("");

    // Under tentan: bara numret och poängen. I genomgången: varifrån uppgiften kommer, kapitel och svårighet.
    const max = maxPoang(id);
    const meta = [];   // S8: poängen står vid rubriken
    if (genomgang) {
      meta.push(esc(Delar.tillfalleNamn(u.tillfalle) + ", " + Delar.uppgiftNamn(u).toLowerCase()) + (tl.typ === "slump" && u.poang && u.poang !== max ? " (där " + u.poang + " p)" : ""));
      meta.push("kapitel " + esc(Delar.kapitelText(u)));
      if (u.svarighet && u.svarighet.niva) meta.push(Delar.chili(u.svarighet.niva, 14));
      if (u.kategori === "ai-genererad") meta.push("AI-genererad");
    }
    const D = Vyer.uppgift.delar;
    let genom = "";
    if (genomgang) {
      const saknas = !u.losning || u.losning.typ === "saknas";
      genom = '<section class="losning tl-losning">' + (saknas ? '<p class="tyst">Ingen officiell lösning finns.</p>' : "") + D.losningInnehall(u) + "</section>"
        + '<div class="hopfallda">' + D.hopfallt("Knep som behövs", D.knep(u)) + D.hopfallt("Så vill Thomas ha det", D.thomas(u)) + "</div>";
    }
    const nasta = aktuell.nasta ? '<a class="knapp" href="' + aktuell.nasta + '">Nästa uppgift →</a>'
      : genomgang ? '<button type="button" class="knapp" data-tl="avsluta">Avsluta genomgången</button>'
      : '<button type="button" class="lank" data-tl="lamna">Lämna in →</button>';
    const nav = '<nav class="nasta tl-nasta" aria-label="Uppgifter">' + (aktuell.forra ? '<a class="lank" href="' + aktuell.forra + '">← Föregående</a>' : "<span></span>") + nasta + "</nav>";

    // S8, B Arbetsyta (Jonatan 2026-12-20): uppgiften i ett kort till vänster, en panel till höger med tiden, numren och
    // knapparna; i genomgången dessutom Dina poäng, Hur gick det? och Nästa. Under 60rem: tiden och numren ovanför
    // uppgiften, resten under.
    const tid = '<section class="uv-ruta tl-tid" aria-label="Tentan"><span class="tl-namn">' + esc(tl.namn) + "</span>"
      + '<span id="tl-timer" class="tl-timer" role="timer" aria-live="off">' + esc(timerText()) + "</span>"
      + (genomgang ? '<span id="tl-resultat" class="tl-resultat" role="status">' + esc(resultat()) + "</span>" : "")
      + '<nav class="tl-nr" aria-label="Uppgifterna på tentan">' + nrlista + "</nav>"
      + '<span class="tl-knappar">' + knappar + "</span></section>";
    const gor = genomgang
      ? '<section class="uv-ruta tl-gor" aria-label="Bedöm uppgiften"><section class="tl-poang" aria-labelledby="poang-rubrik"><h2 id="poang-rubrik" class="etikett">Dina poäng</h2>'
        + '<p><input type="text" id="tl-poang" inputmode="decimal" autocomplete="off" value="' + (tl.poang[id] != null ? poangText(tl.poang[id]) : "") + '" data-uppgift="' + esc(id) + '" aria-labelledby="poang-rubrik" aria-describedby="poang-av">'
        + ' <span id="poang-av">av ' + max + " p</span></p></section>"
        // S8 (förslag 10): samma knappar som uppgiftsvyn: lista på dator, segment på smal skärm.
        + '<section class="status" aria-labelledby="status-rubrik"><h2 id="status-rubrik" class="etikett">Hur gick det?</h2>'
        + '<div class="uv-lista tl-lista" role="group" aria-labelledby="status-rubrik">' + D.statusval(u, false) + "</div>"
        + '<div class="uv-segment tl-segment" role="group" aria-labelledby="status-rubrik">' + D.statusval(u, true) + "</div></section>" + nav + "</section>"
      : '<div class="uv-ruta tl-stega">' + nav + "</div>";
    el.innerHTML = '<div class="uv tl' + (genomgang ? " tl-genomgang" : "") + '">'
      + '<article class="uppg uv-kort tl-kort">'
      + (meta.length ? '<p class="uppg-kalla meta">' + meta.join(" · ") + "</p>" : "")
      + '<header class="uppg-huvud"><h1>Uppgift ' + (i + 1) + '<span class="uppg-poang uv-poang">' + max + " p</span></h1>" + (genomgang ? Delar.bokmarke(id) : "") + "</header>"
      + '<div class="text uppg-text">' + Delar.mdFig(Bank.uppgiftText(u), u, id + " uppgift") + D.extraFigurer(u) + "</div>"
      + genom
      + "</article>"
      + '<aside class="uv-panel tl-panel" aria-label="' + (genomgang ? "Genomgången" : "Tentan") + '">' + f + tid + gor + "</aside>"
      + "</div>";
    const fokus = el.querySelector(".tl-fraga button");
    if (fokus) fokus.focus();
  }

  function rita(el, adr) {
    if (adr.ny) return start(el, adr.ny);
    uppgift(el, adr.nr);
  }

  // ---------- Handlingar ----------
  function avsluta() {
    const till = tl ? tl.tillbaka : "#/uppgifter";
    tl = null; fraga = null; aktuell = null;
    spara();
    document.body.classList.remove("tentalage");
    try { if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); } catch (e) { /* ignoreras */ }
    Router.ga(till, { ersatt: true });
  }

  document.addEventListener("click", (e) => {
    const k = e.target.closest("[data-tl]");
    if (!k) return;
    const h = k.dataset.tl;
    if (h === "starta") {
      const u = upplagg(k.dataset.kalla);
      if (!u || tl) return;
      const ids = u.typ === "slump" ? Bank.slumpaTenta(Status.status) : Bank.tillfalle(u.tillfalle).uppgifter.slice();
      tl = Object.assign(u, { v: 1, uppgifter: ids, start: new Date().toISOString(), inlamnad: null, timerDold: false, aktuell: 1, poang: {} });
      spara();
      try { const r = document.documentElement.requestFullscreen && document.documentElement.requestFullscreen(); if (r) r.catch(() => {}); } catch (e2) { /* ignoreras */ }
      Router.ga("#/tentalage/1", { ersatt: true });
      return;
    }
    if (!tl) return;
    if (h === "timer") { tl.timerDold = !tl.timerDold; spara(); }
    else if (h === "avbryt" || h === "lamna") fraga = h;
    else if (h === "fortsatt") fraga = null;
    else if (h === "avbryt-ok" || h === "avsluta") { avsluta(); return; }
    else if (h === "lamna-ok") {
      tl.inlamnad = new Date().toISOString(); fraga = null; spara();
      if (location.hash === "#/tentalage/1") Router.rendera(); else Router.ga("#/tentalage/1", { ersatt: true });
      return;
    }
    Router.rendera(false);
  });

  // Poängen: sparas direkt, och bara resultatraden och numret ritas om (fokus stannar i fältet).
  document.addEventListener("input", (e) => {
    if (!tl || e.target.id !== "tl-poang") return;
    const id = e.target.dataset.uppgift, max = maxPoang(id);
    const t = e.target.value.trim().replace(",", ".");
    const v = t === "" ? null : /^\d+(\.\d+)?$/.test(t) ? Number(t) : NaN;
    if (v === null || (Number.isFinite(v) && v >= 0 && v <= max)) {
      if (v === null) delete tl.poang[id]; else tl.poang[id] = v;
      e.target.removeAttribute("aria-invalid");
      spara();
      const r = document.getElementById("tl-resultat");
      if (r) r.textContent = resultat();
      const a = document.querySelector('.tl-nr a[aria-current="page"]');
      if (a) a.classList.toggle("ifylld", v !== null);
    } else e.target.setAttribute("aria-invalid", "true");
  });

  // Tangentbord: ← → mellan uppgifterna, Esc stänger frågan, 1 2 3 status i genomgången.
  document.addEventListener("keydown", (e) => {
    if (!tl || !aktuell || !location.hash.startsWith("#/tentalage/") || e.ctrlKey || e.metaKey || e.altKey || (window.Hjalp && Hjalp.oppen())) return;
    if (e.key === "Escape" && fraga) { fraga = null; Router.rendera(false); e.preventDefault(); return; }
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    const k = e.key.toLowerCase();
    if (k === "arrowleft" && aktuell.forra) Router.ga(aktuell.forra, { ersatt: true });
    else if (k === "arrowright" && aktuell.nasta) Router.ga(aktuell.nasta, { ersatt: true });
    else if (["1", "2", "3"].includes(k) && tl.inlamnad) { const b = document.querySelectorAll(".statusval")[+k - 1]; if (b) b.click(); }
    else return;
    e.preventDefault();
  });

  setInterval(() => { const el = document.getElementById("tl-timer"); if (el && tl) el.textContent = timerText(); }, 1000);

  window.Tentalage = { pagar: () => !!tl, aktuellHref: () => "#/tentalage/" + ((tl && tl.aktuell) || 1), kanSkrivas };
  window.Vyer = window.Vyer || {};
  window.Vyer.tentalage = { rita };
})();
