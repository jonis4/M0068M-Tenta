// Hash-adresser → vy (AI/backend.md §5). Startar också sidan.
//   #/  och  #/hem                Hem (S7.2)
//   #/uppgifter  #/uppgifter/kalla   Uppgifter (per källa)
//   #/uppgifter/kapitel[/15.5]    Kapitel, ev. med ett kapitel utfällt
//   #/uppgifter/tentan[/4]        Tentan, ev. med en plats utfälld
//   #/uppgift/<id>?fran=kapitel:15.5   En uppgift; fran avgör Tillbaka och Nästa (Delar.kontext)
//   #/schema[/ÅÅÅÅ-MM-DD|/hela]   Schema (pluggschemat som Idag i gamla appen, js/vyer/schema.js)
//   #/strategi  #/installningar   Från sidfoten
//   #/tentalage/ny/<tillfälle|slump>   Tentalägets startsida;  #/tentalage/3   uppgift 3 under tentan
(function () {
  "use strict";

  const app = document.getElementById("app");
  const sidfot = document.getElementById("sidfot");
  const SATT = ["kalla", "kapitel", "tentan"];

  function tolka(hash) {
    const [vag, fraga] = hash.replace(/^#\/?/, "").split("?");
    const d = vag.split("/").filter(Boolean).map((x) => { try { return decodeURIComponent(x); } catch (e) { return x; } });   // trasig %-kod: vyn "finns inte"
    const q = new URLSearchParams(fraga || "");
    if (d.length === 0 || (d[0] === "hem" && d.length === 1)) return { vy: "hem" };
    if (d[0] === "uppgifter" && d.length === 1) return { vy: "uppgifter", satt: "kalla", ersatt: true };
    if (d[0] === "uppgifter" && SATT.includes(d[1]) && d.length <= 3) return { vy: "uppgifter", satt: d[1], val: d[2] || null };
    if (d[0] === "uppgift" && d.length === 2) return { vy: "uppgift", id: d[1], fran: q.get("fran") };
    if (d[0] === "schema" && d.length <= 2) return { vy: "schema", dag: d[1] || null };
    if ((d[0] === "strategi" || d[0] === "installningar") && d.length === 1) return { vy: d[0] };
    if (d[0] === "tentalage" && d[1] === "ny" && d.length === 3) return { vy: "tentalage", ny: d[2] };
    if (d[0] === "tentalage" && d.length === 2 && /^\d+$/.test(d[1])) return { vy: "tentalage", nr: +d[1] };
    return { vy: "saknas" };
  }

  // Vilket ord i raden överst som är markerat. En uppgift hör till det sätt man kom ifrån (fran=kapitel:…, plats:…, annars källa).
  function menyval(adr) {
    if (adr.vy === "uppgifter") return adr.satt;
    if (adr.vy === "uppgift" && /^schema:/.test(adr.fran || "")) return "schema";
    if (adr.vy === "uppgift") return /^kapitel:/.test(adr.fran || "") ? "kapitel" : /^plats:/.test(adr.fran || "") ? "tentan" : "kalla";
    return adr.vy;
  }

  // ---------- Historik: så att "Tillbaka" går dit man kom ifrån ----------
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
    // #/ och #/uppgifter skrivs om till det valda sättet, så att adressen alltid säger vad som visas.
    if (adr.ersatt) { ga("#/uppgifter/" + adr.satt, { ersatt: true }); return; }
    // Fokusläge: så länge en tenta pågår (eller gås igenom) leder alla andra adresser tillbaka till den.
    const pagar = window.Tentalage && Tentalage.pagar();
    if (pagar && !(adr.vy === "tentalage" && adr.nr)) { ga(Tentalage.aktuellHref(), { ersatt: true }); return; }
    if (!pagar && adr.vy === "tentalage" && adr.nr) { ga("#/hem", { ersatt: true }); return; }
    document.body.classList.toggle("tentalage", !!pagar);
    document.body.dataset.vy = adr.vy;   // S8: uppgiftsvyn och tentaläget är bredare (style.css, B Arbetsyta)
    // Namnet på vyn man lämnar, för "← Tillbaka" i Inställningar och Strategi (första delen av sidans titel).
    // Bara när adressen byts: en omritning av samma vy (filter, tema) ska inte skriva över namnet.
    if (harRitat && location.hash !== senasteHash) forraNamn = document.title.split(" · ")[0];
    senasteHash = location.hash;
    markeraHistorik();
    const m = menyval(adr);
    for (const a of document.querySelectorAll(".huvudnav [data-meny]")) {
      if (a.dataset.meny === m) a.setAttribute("aria-current", "page"); else a.removeAttribute("aria-current");
    }
    const vy = window.Vyer[adr.vy];
    if (vy) vy.rita(app, adr);
    else app.innerHTML = '<h1>Sidan finns inte</h1><p><a href="#/hem">Till Hem</a></p>';
    if (scrolla) window.scrollTo(0, 0);
    // Ny vy: fokus till innehållet, så att tangentbord och skärmläsare börjar på den nya sidan (S7.1).
    // Inte vid första visningen och inte när något fälls ut på plats (scrolla = false).
    if (scrolla && harRitat && !(window.Hjalp && Hjalp.oppen())) app.focus({ preventScroll: true });
    harRitat = true;
    Delar.sidfot(sidfot);
  }
  let harRitat = false, forraNamn = null, senasteHash = null;
  // Text för Tillbaka-länken: vyn man kom från, om det finns en att gå tillbaka till; annars standardnamnet.
  const tillbakaNamn = (standard) => (djup > 1 && forraNamn ? forraNamn : standard);
  // "Hoppa till innehållet": adressen är vyn (#/…), så länken flyttar bara fokus.
  const hoppa = document.querySelector(".hoppa");
  if (hoppa) hoppa.addEventListener("click", (e) => { e.preventDefault(); app.focus(); });
  if (window.Status) {
    Status.vidAndring(() => Delar.sidfot(sidfot));
    // Ändrat i en annan flik: i en uppgift (och tentalägets genomgång) uppdateras bara knapparna, så att
    // en öppen lösning står kvar. Listor ritas om på samma scrolläge.
    Status.vidAndringIAnnanFlik(() => {
      if (app.querySelector(".uppg")) { Delar.uppdateraKnappar(app); Delar.sidfot(sidfot); return; }
      const y = window.scrollY; rendera(false); window.scrollTo(0, y);
    });
  }

  // Vybyten glider: djupare in från höger, tillbaka från vänster.
  const DJUP = { hem: 0, uppgifter: 0, schema: 0, uppgift: 2, tentalage: 2, strategi: 1, installningar: 1, saknas: 1 };
  let forra = tolka(location.hash);
  window.addEventListener("hashchange", () => {
    const till = tolka(location.hash);
    const r = (DJUP[till.vy] ?? 1) + (till.val ? 1 : 0) < (DJUP[forra.vy] ?? 1) + (forra.val ? 1 : 0) ? "bak" : "fram";
    // Mellan uppgifter (Nästa, ← →) glider vyn i sidled, så sammaVy gäller bara Uppgifter-vyn.
    // Källa: in i ett tillfälle är ett vybyte. Kapitel och Tentan fäller ut på plats (samma vy).
    const sammaVy = forra.vy === "uppgifter" && till.vy === "uppgifter" && forra.satt === till.satt && (till.satt !== "kalla" || forra.val === till.val);
    // Uppgift → uppgift (Nästa, ← →, också i tentaläget) glider inte: det är sidans vanligaste handling (S7.4, beslut 6).
    const mellanUppgifter = (forra.vy === "uppgift" && till.vy === "uppgift") || (forra.vy === "tentalage" && till.vy === "tentalage" && !!forra.nr && !!till.nr);
    forra = till;
    if (mellanUppgifter) { rendera(); return; }
    // Inom samma vy (t.ex. ett kapitel fälls ut) byts inget med animation.
    if (sammaVy || !document.startViewTransition || document.hidden || matchMedia("(prefers-reduced-motion: reduce)").matches) { rendera(!sammaVy); return; }
    document.documentElement.dataset.riktning = r;
    document.startViewTransition(() => rendera()).ready.catch(() => {});
  });

  // Router finns innan första ritningen, så att vyerna kan använda den direkt.
  window.Router = { ga, tillbaka, rendera, tillbakaNamn };
  rendera();
  // Kopian på disken: läs in filhandtaget och visa läget i sidfoten.
  if (window.Sparfil) { Sparfil.vidAndring(() => Delar.sidfot(sidfot)); Sparfil.init(); }
})();
