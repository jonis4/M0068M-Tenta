// Uppgifter · Källa (AI/layout.md §2): tentor, seminarier och AI-tentor, och Sparade.
//   #/uppgifter/kalla            översikten (källflik + filter)
//   #/uppgifter/kalla/<tillfälle> ett tillfälle
//   #/uppgifter/kalla/sparade    sparade uppgifter
(function () {
  "use strict";
  const { esc, md } = Delar;

  const FLIKAR = [["alla", "Alla"], ["stromberg", "Thomas"], ["m0055m", "M0055M"], ["problemseminarium", "Seminarier"], ["ai-genererad", "AI-tentor"]];
  const LOSNING = { "endast-svar": "bara svar", "svar-och-skisser": "svar och skisser", saknas: "ingen lösning", "ai-genererad": "inte en riktig tenta" };

  const allaIds = (t) => t.uppgifter.concat(t.alternativa_uppgifter || []);
  // Gjorda = klarade med hjälp eller själv. Inte klarade räknas för sig.
  // Seminariets innehåll: beskrivningens första mening ("Dubbelintegraler.")
  const forstaMening = (s) => (s || "").split(/(?<=\.)\s/)[0].replace(/\.$/, "");

  function flikar(vald) {
    return '<div class="flikar kallflikar" role="group" aria-label="Källa">'
      + FLIKAR.map(([id, namn]) => '<button type="button" class="flik" data-kallflik="' + id + '" aria-pressed="' + (id === vald) + '">' + esc(namn) + "</button>").join("")
      + '<a class="flik" href="#/uppgifter/kalla/sparade">Sparade' + (Status.sparadeIds().length ? " (" + Status.sparadeIds().length + ")" : "") + "</a></div>";
  }

  // ---------- Översikten ----------
  function oversikt(el, topp) {
    const vald = Delar.installning.las("kallaflik", "alla");
    const grupper = Bank.tillfallenPerKategori().filter((g) => vald === "alla" || g.kategori.id === vald);
    const iVald = grupper.flatMap((g) => g.tillfallen.flatMap(allaIds));
    const synliga = Filter.ordna(iVald);
    let h = topp + flikar(vald) + Filter.html(synliga.length, iVald.length, iVald);

    for (const g of grupper) {
      let inre = "";
      for (const t of g.tillfallen) {
        const ids = allaIds(t);
        if (Filter.aktivt()) {
          // Med filter: de uppgifter som passar, under sitt tillfälle.
          const pass = Filter.ordna(ids);
          if (pass.length) inre += '<h3 class="undergrupp"><a href="#/uppgifter/kalla/' + esc(t.id) + '">' + esc(t.namn) + "</a></h3>" + Delar.uppgiftslista(pass, "tillfalle:" + t.id);
        } else {
          const meta = [];
          if (LOSNING[t.losning_typ]) meta.push(Delar.tagg(esc(LOSNING[t.losning_typ])));
          const r = Bank.rakna(ids, Status.status);
          meta.push((r.sjalv + r.hjalp) + "/" + ids.length + " gjorda" + (r.inteklarad ? " · " + Delar.inteKlarad(r.inteklarad) : ""));
          const extra = t.typ === "seminarium" ? '<span class="trad-extra">' + esc(forstaMening(t.beskrivning_md)) + "</span>" : "";
          inre += '<li><a class="trad" href="#/uppgifter/kalla/' + esc(t.id) + '"><span class="trad-namn">' + esc(Delar.tillfalleKort(t.id)) + extra + "</span>"
            + '<span class="trad-meta">' + meta.join(" ") + '</span><span class="pil" aria-hidden="true">→</span></a></li>';
        }
      }
      if (!inre) continue;
      h += '<section class="kallgrupp"><h2 class="etikett">' + esc(g.kategori.namn) + "</h2>" + (Filter.aktivt() ? inre : '<ul class="tlista">' + inre + "</ul>") + "</section>";
    }
    if (Filter.aktivt() && !synliga.length) h += '<p class="tyst">Inga uppgifter passar filtret.</p>';
    el.innerHTML = h;
  }

  // ---------- Ett tillfälle ----------
  function tillfalle(el, t) {
    const ids = allaIds(t), synliga = Filter.ordna(ids);
    const k = Bank.kategori(t.kategori);
    const alt = (t.alternativa_uppgifter || []).length;
    const meta = [t.uppgifter.length + " uppgifter" + (alt ? " + " + alt + " alternativ" : "")];
    if (t.totalpoang) meta.push(t.totalpoang + " p");
    if (t.skrivtid_h) meta.push(t.skrivtid_h + " h");
    meta.push(LOSNING[t.losning_typ] || "lösningsförslag finns");
    const betyg = (t.betygsgranser || []).map((b) => b.betyg + ": " + b.fran + " p").join(", ");
    const pdf = [];
    if (t.fragedokument && t.fragedokument[0]) pdf.push(Delar.pdfLank(t.fragedokument[0], "Uppgifter (PDF)"));
    if (t.losningsdokument && t.losningsdokument[0]) pdf.push(Delar.pdfLank(t.losningsdokument[0], "Lösningsförslag (PDF)"));
    const r = Bank.rakna(ids, Status.status);
    const rOrd = Bank.rakna(t.uppgifter, Status.status), klar = t.uppgifter.length > 0 && rOrd.sjalv + rOrd.hjalp === t.uppgifter.length;
    document.title = t.namn + " · M0068M";

    el.innerHTML = Delar.kontextrad("#/uppgifter/kalla", k ? k.namn : "Uppgifter")
      + '<header class="tillfalle-huvud"><h1>' + esc(t.namn) + '</h1><p class="meta">' + esc(meta.join(" · ")) + (betyg ? " · betyg " + esc(betyg) : "") + "</p></header>"
      // Thomas tentors beskrivning är databasens anteckning om filerna; den hjälper inte studenten (S7.6).
      + (t.beskrivning_md && t.kategori !== "stromberg" ? '<div class="text tillfalle-beskrivning">' + md(t.beskrivning_md, t.id) + "</div>" : "")
      // S8 (förslag 7): är alla ordinarie uppgifter gjorda står det "Alla 6 gjorda", även om den alternativa inte är det.
      + '<p class="framsteg' + (klar ? " klar" : "") + '">' + esc(klar ? Delar.framsteg(rOrd, t.uppgifter.length) : Delar.framsteg(r, ids.length)) + "</p>"
      + (Tentalage.kanSkrivas(t) ? '<p class="tentan-slump"><a href="#/tentalage/ny/' + esc(t.id) + '">Skriv som tenta →</a></p>' : "")
      + Filter.html(synliga.length, ids.length, ids)
      + (synliga.length ? Delar.uppgiftslista(synliga, "tillfalle:" + t.id) : '<p class="tyst">Inga uppgifter i det här tillfället passar filtret.</p>')
      // S8 (förslag 2): PDF:erna sist, så att listan börjar högre upp (mest på mobil).
      + (pdf.filter(Boolean).length ? '<p class="verktyg tillfalle-pdf">' + pdf.filter(Boolean).join('<span class="sep" aria-hidden="true"> · </span>') + "</p>" : "");
  }

  // ---------- Sparade ----------
  function sparade(el) {
    const ids = Status.sparadeIds(), synliga = Filter.ordna(ids);
    document.title = "Sparade · M0068M";
    el.innerHTML = Delar.kontextrad("#/uppgifter/kalla", "Uppgifter") + "<h1>Sparade</h1>"
      + (ids.length ? Filter.html(synliga.length, ids.length, ids) + (synliga.length ? Delar.uppgiftslista(synliga, "sparade", { visaKalla: true }) : '<p class="tyst">Inga sparade uppgifter passar filtret.</p>')
        : '<p class="tyst">Inga sparade uppgifter än. Spara en uppgift med bokmärket uppe till höger, eller tangenten S.</p>');
  }

  function rita(el, adr, topp) {
    if (adr.val === "sparade") return sparade(el);
    if (adr.val) {
      const t = Bank.tillfalle(adr.val);
      if (t) return tillfalle(el, t);
      el.innerHTML = '<h1>Finns inte</h1><p><a href="#/uppgifter/kalla">Till Uppgifter</a></p>';
      return;
    }
    oversikt(el, topp);
  }

  document.addEventListener("click", (e) => {
    const f = e.target.closest("[data-kallflik]");
    if (!f) return;
    Delar.installning.skriv("kallaflik", f.dataset.kallflik);
    Router.rendera(false);
  });

  window.Vyer = window.Vyer || {};
  window.Vyer.kalla = { rita };
})();
