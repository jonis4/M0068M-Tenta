// Prototypen: Kapitel, Tentan och Alla uppgifter är egna sidor i sidomenyn, så valet Källa · Kapitel · Tentan
// överst försvinner. Vyerna själva (sida/js/vyer/kalla.js, kapitel.js, tentan.js) är oförändrade.
(function () {
  "use strict";
  const NAMN = { kalla: "Alla uppgifter", kapitel: "Kapitel", tentan: "Tentan" };

  function rita(el, adr) {
    // Rubriken är samma ord som i menyn (varianterna kan kalla källvyn olika).
    const meny = document.querySelector('[data-meny="' + adr.satt + '"]');
    const namn = meny ? meny.textContent.trim() : NAMN[adr.satt];
    document.title = namn + " · M0068M";
    const topp = '<div class="uppgifter-topp"><h1>' + Delar.esc(namn) + "</h1></div>";
    window.Vyer[adr.satt].rita(el, adr, topp);
  }

  window.Vyer = window.Vyer || {};
  window.Vyer.uppgifter = { rita };
})();
