// Prototypens router: en kopia av sida/js/router.js med tre skillnader:
//   #/ och #/hem visar Hem;  #/uppgifter utan sätt går till Alla uppgifter;  sidomenyn markerar var man är.
(function () {
  "use strict";

  const app = document.getElementById("app");
  const sidfot = document.getElementById("sidfot");
  const SATT = ["kalla", "kapitel", "tentan"];

  function tolka(hash) {
    const [vag, fraga] = hash.replace(/^#\/?/, "").split("?");
    const d = vag.split("/").filter(Boolean).map(decodeURIComponent);
    const q = new URLSearchParams(fraga || "");
    if (d.length === 0 || (d[0] === "hem" && d.length === 1)) return { vy: "hem" };
    if (d[0] === "uppgifter" && d.length === 1) return { vy: "uppgifter", satt: "kalla", ersatt: true };
    if (d[0] === "uppgifter" && SATT.includes(d[1]) && d.length <= 3) return { vy: "uppgifter", satt: d[1], val: d[2] || null };
    if (d[0] === "uppgift" && d.length === 2) return { vy: "uppgift", id: d[1], fran: q.get("fran") };
    if (d[0] === "schema" && d.length === 1) return { vy: "schema" };
    if ((d[0] === "strategi" || d[0] === "installningar") && d.length === 1) return { vy: d[0] };
    if (d[0] === "tentalage" && d[1] === "ny" && d.length === 3) return { vy: "tentalage", ny: d[2] };
    if (d[0] === "tentalage" && d.length === 2 && /^\d+$/.test(d[1])) return { vy: "tentalage", nr: +d[1] };
    return { vy: "saknas" };
  }

  // Vilket menyval som lyser. En uppgift hör till det sätt man kom ifrån (fran=kapitel:…, plats:…, annars källa).
  function menyval(adr) {
    if (adr.vy === "uppgifter") return adr.satt;
    if (adr.vy === "uppgift") return /^kapitel:/.test(adr.fran || "") ? "kapitel" : /^plats:/.test(adr.fran || "") ? "tentan" : "kalla";
    if (adr.vy === "tentalage") return "tentan";
    return adr.vy;
  }

  // ---------- Historik ----------
  let djup = 0, ersatt = false;
  function markeraHistorik() {
    const s = history.state;
    if (s && typeof s.djup === "number") djup = s.djup;
    else {
      djup = ersatt ? Math.max(djup, 1) : djup + 1;
      try { history.replaceState({ djup }, ""); } catch (e) { /* file:// i vissa webbläsare */ }
    }
    ersatt = false;
  }
  function ga(href, { ersatt: e = false } = {}) {
    if (href === location.hash) return;
    if (e) { ersatt = true; location.replace(href); } else location.hash = href;
  }
  function tillbaka(foralder) { if (djup > 1) history.back(); else ga(foralder, { ersatt: true }); }

  // ---------- Rita ----------
  function rendera(scrolla = true) {
    const adr = tolka(location.hash);
    if (adr.ersatt) { ga("#/uppgifter/" + adr.satt, { ersatt: true }); return; }
    const pagar = window.Tentalage && Tentalage.pagar();
    if (pagar && !(adr.vy === "tentalage" && adr.nr)) { ga(Tentalage.aktuellHref(), { ersatt: true }); return; }
    if (!pagar && adr.vy === "tentalage" && adr.nr) { ga("#/hem", { ersatt: true }); return; }
    document.body.classList.toggle("tentalage", !!pagar);
    markeraHistorik();
    const m = menyval(adr);
    for (const a of document.querySelectorAll("[data-meny]")) {
      if (a.dataset.meny === m) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    }
    const vy = window.Vyer[adr.vy];
    if (vy) vy.rita(app, adr);
    else app.innerHTML = '<h1>Sidan finns inte</h1><p><a href="#/hem">Till Hem</a></p>';
    if (scrolla) window.scrollTo(0, 0);
    Delar.sidfot(sidfot);
  }
  if (window.Status) {
    Status.vidAndring(() => Delar.sidfot(sidfot));
    Status.vidAndringIAnnanFlik(() => {
      if (app.querySelector(".uppg")) { Delar.uppdateraKnappar(app); Delar.sidfot(sidfot); return; }
      const y = window.scrollY; rendera(false); window.scrollTo(0, y);
    });
  }

  const DJUP = { hem: 0, uppgifter: 0, schema: 0, uppgift: 2, tentalage: 2, strategi: 1, installningar: 1, saknas: 1 };
  let forra = tolka(location.hash);
  window.addEventListener("hashchange", () => {
    const till = tolka(location.hash);
    const r = (DJUP[till.vy] ?? 1) + (till.val ? 1 : 0) < (DJUP[forra.vy] ?? 1) + (forra.val ? 1 : 0) ? "bak" : "fram";
    const sammaVy = forra.vy === "uppgifter" && till.vy === "uppgifter" && forra.satt === till.satt && (till.satt !== "kalla" || forra.val === till.val);
    forra = till;
    if (sammaVy || !document.startViewTransition || document.hidden || matchMedia("(prefers-reduced-motion: reduce)").matches) { rendera(!sammaVy); return; }
    document.documentElement.dataset.riktning = r;
    document.startViewTransition(() => rendera()).ready.catch(() => {});
  });

  // sida/:s Inställningar och Strategi frågar efter Tillbaka-namnet (S7.2); prototypen svarar alltid "Tillbaka".
  window.Router = { ga, tillbaka, rendera, tillbakaNamn: () => "Tillbaka" };
  rendera();
  if (window.Sparfil) { Sparfil.vidAndring(() => Delar.sidfot(sidfot)); Sparfil.init(); }
})();
