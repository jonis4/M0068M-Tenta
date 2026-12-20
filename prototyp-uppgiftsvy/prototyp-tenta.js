// Prototyp: tentaläget i riktning B (2026-12-20). sida/ ändras inte. sida/:s tentaläge ritar som vanligt, och den här
// filen flyttar sedan om delarna till B:s två spalter: uppgiften (och i genomgången lösningen) i kortet till vänster,
// en panel till höger med tiden, uppgiftsnumren och knapparna. Allt beteende (timer, poäng, Lämna in, tangenter) är
// sida/:s eget, eftersom elementen bara flyttas. Startsidan för en tenta lämnas orörd.
(function () {
  "use strict";
  if (document.documentElement.dataset.pv !== "b") return;
  const orig = window.Vyer.tentalage.rita;

  function omforma(el) {
    const q = (s) => el.querySelector(s);
    const huvud = q(".tl-huvud"), fraga = q(".tl-fraga"), nr = q(".tl-nr"), art = q("article.uppg");
    if (!huvud || !nr || !art) return;
    const genomgang = !!q("#tl-resultat");
    const fokus = document.activeElement && el.contains(document.activeElement) ? document.activeElement : null;
    const nav = art.querySelector(".tl-nasta");
    const avslut = art.querySelector(".avslut");   // genomgången: Dina poäng, Hur gick det? och nav

    // Panelens första ruta: tentans namn, tiden (stor), resultatet, numren, knapparna.
    const tid = document.createElement("section");
    tid.className = "pv-gjort pv-tl-tid";
    tid.setAttribute("aria-label", "Tentan");
    const namn = huvud.querySelector(".tl-namn"), timer = huvud.querySelector(".tl-timer"), res = huvud.querySelector(".tl-resultat"), knappar = huvud.querySelector(".tl-knappar");
    namn.classList.add("pv-tl-namn"); timer.classList.add("pv-tl-timer");
    tid.append(namn, timer);
    if (res) { res.classList.add("pv-tl-res"); tid.append(res); }
    nr.classList.add("pv-tl-nr");
    tid.append(nr);
    knappar.classList.add("pv-tl-knappar");
    tid.append(knappar);

    const panel = document.createElement("aside");
    panel.className = "pv-panel pv-tl-panel";
    panel.setAttribute("aria-label", genomgang ? "Genomgången" : "Tentan");
    if (fraga) { fraga.classList.add("pv-tl-fraga"); panel.append(fraga); }
    panel.append(tid);
    if (!genomgang && nav) {   // under tentan: Föregående / Nästa i en egen ruta (på mobil under uppgiften)
      const steg = document.createElement("div");
      steg.className = "pv-gjort pv-tl-stega";
      steg.append(nav);
      panel.append(steg);
    }
    if (genomgang && avslut) {
      const gor = document.createElement("section");
      gor.className = "pv-gjort pv-tl-gor";
      gor.setAttribute("aria-label", "Bedöm uppgiften");
      gor.append(...avslut.childNodes);
      avslut.remove();
      panel.append(gor);
    }

    art.classList.add("pv", "pv-kort", "pv-tl-kort");
    const rutnat = document.createElement("div");
    rutnat.className = "pv-b pv-tl" + (genomgang ? " pv-tl-genomgang" : "");
    el.innerHTML = "";
    rutnat.append(art, panel);
    el.append(rutnat);
    if (fokus && document.contains(fokus)) fokus.focus({ preventScroll: true });
  }

  addEventListener("hashchange", () => { if (!/^#\/tentalage\/\d+$/.test(location.hash)) document.body.classList.remove("pv-tlb"); });

  window.Vyer.tentalage.rita = function (el, adr) {
    orig(el, adr);
    document.body.classList.toggle("pv-tlb", !adr.ny);
    if (!adr.ny) omforma(el);
  };
})();
