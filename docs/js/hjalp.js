// Hjälprutan (AI/layout.md §7): visas första gången, sedan via Hjälp i sidfoten. Kort, som förut.
// Siffrorna räknas ur datan. Testerna stänger av den första visningen med window.INGEN_HJALP.
(function () {
  "use strict";
  const dlg = document.getElementById("hjalp");

  function html() {
    const B = Bank.data;
    const n = Object.keys(B.uppgifter).length, t = Object.values(B.tillfallen).filter((x) => x.typ !== "seminarium").length;
    const sem = Object.values(B.tillfallen).filter((x) => x.typ === "seminarium").length;
    return '<h2 id="hjalp-rubrik">Så funkar sidan</h2><ul>'
      + "<li><strong>Hem:</strong> dagens pass ur schemat, dagar kvar till tentan och hur långt du kommit i varje modul.</li>"
      + "<li><strong>Kapitel:</strong> en karta där rutans storlek är hur ofta kapitlet kommer på tentan och färgen hur långt du kommit.</li>"
      + "<li><strong>Tentan:</strong> varje uppgift på sin plats 1–6 på Thomas tentor. Thomas tentor och AI-tentorna står på sitt nummer, M0055M och seminarierna där uppgiftens typ oftast står hos Thomas. Stapeln och procenten räknar de uppgifter som liknar Thomas, med hjälp 1 poäng och själv 3 som i Kapitel.</li>"
      + "<li><strong>Uppgifter:</strong> alla " + n + " uppgifter, från " + t + " tentor (Thomas, M0055M och AI-tentorna) och " + sem + " problemseminarier, per källa.</li>"
      + "<li><strong>Lösningen är dold</strong> tills du klickar. Markera sedan hur det gick: Inte klarad, Gjord med hjälp eller Gjord själv (tangent 1, 2, 3).</li>"
      + "<li><strong>Tentaläge:</strong> <em>Skriv som tenta</em> på en tenta under Uppgifter, eller <em>Slumpa en tenta</em> under Tentan.</li>"
      + "<li><strong>Kopiera uppgiften</strong> för att fråga en AI.</li>"
      + "<li>Allt sparas automatiskt i webbläsaren. Kopia på disken och flytt till en annan dator finns under Inställningar.</li>"
      + '</ul><p><button type="button" class="huvudhandling" data-hjalp-stang>Kom igång</button></p>';
  }
  const markeraSedd = () => Delar.installning.skriv("hjalpsedd", "1");
  function visa() {
    if (!dlg || dlg.open) return;
    dlg.innerHTML = html();
    try { dlg.showModal(); } catch (e) { dlg.setAttribute("open", ""); }
    const k = dlg.querySelector("[data-hjalp-stang]");
    if (k) k.focus();
  }
  function stang() { markeraSedd(); if (dlg && dlg.open) dlg.close(); }

  document.addEventListener("click", (e) => {
    if (e.target.closest("[data-hjalp]")) visa();
    else if (e.target.closest("[data-hjalp-stang]")) stang();
    else if (e.target === dlg) stang();   // klick utanför rutan
  });
  if (dlg) dlg.addEventListener("close", markeraSedd);   // Esc

  const oppen = () => !!(dlg && dlg.open);
  window.Hjalp = { visa, oppen };
  if (Delar.installning.las("hjalpsedd", "0") !== "1" && !window.INGEN_HJALP && !(window.Tentalage && Tentalage.pagar())) visa();
})();
