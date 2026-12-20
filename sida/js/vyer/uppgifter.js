// Uppgifter, Kapitel och Tentan (S7.2): tre egna ord i raden överst. Valet Källa · Kapitel · Tentan finns inte längre;
// adresserna #/uppgifter/<sätt> är kvar så att gamla länkar fungerar. Varje sätt har sin fil: kalla.js, kapitel.js, tentan.js.
(function () {
  "use strict";
  const NAMN = { kalla: "Uppgifter", kapitel: "Kapitel", tentan: "Tentan" };

  function rita(el, adr) {
    document.title = NAMN[adr.satt] + " · M0068M";
    const topp = '<div class="uppgifter-topp"><h1>' + NAMN[adr.satt] + "</h1></div>";
    window.Vyer[adr.satt].rita(el, adr, topp);
  }

  window.Vyer = window.Vyer || {};
  window.Vyer.uppgifter = { rita };
})();
