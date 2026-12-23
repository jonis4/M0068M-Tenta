// Strategi (AI/layout.md §7): de 15 blocken ur A Mind for Numbers (dist/strategi.js, byggd ur
// sida/innehall/mind-for-numbers-tentastrategi.md). Nås från sidfoten. Samma text som M0067M-sidan,
// utom två exempel som gällde linjär algebra.
// Studietipsen: Delar.strategiRad(nr) visar ett block som en tyst, hopfälld rad där det passar.
(function () {
  "use strict";
  const { esc, md, mdRad } = Delar;
  const block = () => window.STRATEGI || [];

  function rita(el) {
    document.title = "Strategi · M0068M";
    const pa = Delar.installning.las("studietips", "pa") === "pa";
    el.innerHTML = Delar.kontextrad("#/hem", "", Router.tillbakaNamn("Hem")) + "<h1>Strategi</h1>"
      + '<p class="tyst strategi-intro">Femton block ur <em>A Mind for Numbers</em> (Barbara Oakley), sammanfattade för de sista veckorna före tentan. '
      + "Studietipsen i sidan är " + (pa ? "på" : "av") + '. <button type="button" class="lank" data-inst="studietips:' + (pa ? "av" : "pa") + '" data-strategi-vaxla>'
      + (pa ? "Stäng av" : "Slå på") + "</button></p>"
      + thomasAllmant()
      + (block().length ? "" : '<p class="varning">Strategitexten saknas (dist/strategi.js). Kör build.py.</p>')
      + block().map((b) => '<section class="strategiblock" id="strategi-' + b.nr + '"><div><h2>' + b.nr + ". " + esc(b.titel) + "</h2>"
        + '<p class="strategi-kort">' + mdRad(b.kort, "strategi " + b.nr) + "</p></div>"
        + '<div class="text">' + md(b.text, "strategi " + b.nr) + "</div></section>").join("");
  }
  // S8 (Jonatan): "Så vill Thomas ha det", det som gäller alla uppgifter (det typspecifika står i varje uppgift).
  function thomasAllmant() {
    const a = Bank.thomasAllmant();
    if (!a.length) return "";
    return '<section class="strategiblock" id="strategi-thomas"><h2>Så vill Thomas ha det</h2><div>'
      + a.map((x) => '<div class="text">' + md(x.text_md, "sa-vill-thomas") + "</div>").join("")
      + '<p class="kalla">Ur Thomas lösningsförslag till maj och aug 2026. Ingen rättningsmall. Det som gäller en viss sorts uppgift står i uppgiften under Så vill Thomas ha det.</p></div></section>';
  }

  // Växlingen på Strategi-sidan: installningar.js sparar valet, här ritas sidan om.
  document.addEventListener("click", (e) => { if (e.target.closest("[data-strategi-vaxla]")) setTimeout(() => Router.rendera(false)); });

  window.Vyer = window.Vyer || {};
  window.Vyer.strategi = { rita };
})();
