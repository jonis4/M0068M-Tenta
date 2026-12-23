// Delar som återkommer i flera vyer. Finns på ett ställe så att de ser likadana ut överallt (DESIGNLAG L9).
(function () {
  "use strict";

  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const ochLista = (l) => (l.length < 2 ? l.join("") : l.slice(0, -1).join(", ") + " och " + l[l.length - 1]);
  const tid = (d) => String(d.getHours()).padStart(2, "0") + ":" + String(d.getMinutes()).padStart(2, "0");

  // Små inställningar (valt visningssätt, tema). Statusen ligger i status.js.
  const PREFIX = "m0068m.tentasida.";
  const installning = {
    las(nyckel, standard) { try { const v = localStorage.getItem(PREFIX + nyckel); return v === null ? standard : v; } catch (e) { return standard; } },
    skriv(nyckel, varde) { try { localStorage.setItem(PREFIX + nyckel, varde); } catch (e) { /* utan lagring gäller valet bara nu */ } },
  };

  // ---------- Text ----------
  // Markdown-light + KaTeX via text.js. kalla: för felmeddelanden.
  // S8 (förslag 4): anteckningarna från konverteringen visas för studenten som "Not om originalet:", utan hänvisningen
  // till projektets interna filer. Databasens text är oförändrad; bara visningen. (Kopiera tar texten som den är.)
  const visningsText = (t) => String(t).replace(/\*\*\[Anm\. vid konvertering\]\*\*/g, "**Not om originalet:**")
    .replace(/\s*Se `analys\/avvikelser\.md` AV-\d+\./g, "");
  const md = (text, kalla) => (text ? Format.formatera(visningsText(text), null, kalla || "") : "");
  // Kort inline-text (en rad): stycket tas bort runt resultatet.
  const mdRad = (text, kalla) => md(text, kalla).replace(/^<p>([\s\S]*)<\/p>$/, "$1");

  // ---------- Figurer (S8) ----------
  // Egna figurer ur figurer/figurer.js (ritade av figurer/rita.py ur databasens rekonstruktioner). Finns en ritad
  // figur ersätter den textbeskrivningen (ankaret) i texten; beskrivningen blir figurens namn för skärmläsare.
  // Saknas den visas beskrivningen som förut.
  const figurNyckel = (u, f) => u.id + "/" + f.id;
  const harFigur = (u, f) => !!(window.FIGURER && window.FIGURER[figurNyckel(u, f)]);
  function figurHtml(u, f) {
    const namn = "Figur: " + String(f.beskrivning_md || "").replace(/\$/g, "").replace(/\\/g, "");
    const svg = window.FIGURER[figurNyckel(u, f)];
    return '<figure class="fig" role="img" aria-label="' + esc(namn) + '"' + figurBredd(svg) + ">" + svg + "</figure>";
  }
  // Breda figurer (två bilder bredvid varandra) får mer plats än 22rem, så att den minsta texten blir minst 11 px;
  // på smal skärm krymper de till minst 9 px text och rullar sedan i sidled inne i figuren (style.css, .fig).
  function figurBredd(svg) {
    const w = parseFloat((svg.match(/viewBox="0 0 ([\d.]+)/) || [])[1]);
    const text = [...svg.matchAll(/font(?:-size)?:[^;"]*?([\d.]+)px/g)].map((m) => +m[1]);
    if (!w || !text.length) return "";
    const px = (mal) => Math.round((mal / Math.min(...text)) * w);
    return px(11) > 352 ? ' style="--fig-b:' + px(11) + "px;--fig-min:" + px(9) + 'px"' : "";
  }
  function mdFig(text, u, kalla) {
    if (!text) return "";
    const ritade = [];
    for (const f of u.figurer || []) {
      if (f.ankare && harFigur(u, f) && text.includes(f.ankare)) {
        text = text.replace(f.ankare, "\n\nFIGURPLATS" + ritade.length + "FIGURPLATS\n\n");
        ritade.push(f);
      }
    }
    const h = md(text, kalla);
    return ritade.length ? h.replace(/(?:<p[^>]*>\s*)?FIGURPLATS(\d+)FIGURPLATS(?:\s*<\/p>)?/g, (_, i) => figurHtml(u, ritade[+i])) : h;
  }

  // ---------- Källor och PDF ----------
  // Original-PDF:erna ligger i ../kallmaterial/; i webbversionen (docs/, bygg_webb.py) skrivs sökvägen om till kallmaterial/.
  function pdfHref(kalla) {
    const d = kalla && Bank.data.dokument.find((x) => x.id === kalla.dokument);
    if (!d) return null;
    const sida = kalla.sidor ? parseInt(String(kalla.sidor), 10) : null;
    return "../kallmaterial/" + encodeURI(d.fil) + (sida ? "#page=" + sida : "");
  }
  // AI-tentornas original är textfiler (.md), inte PDF:er: då säger länken det (S7a).
  const ejPdf = (t) => String(t || "").replace("(PDF)", "(text)").replace(/^PDF$/, "Original (text)").replace("original-PDF:en", "originalfilen (text)").replace("PDF:en", "originalfilen");
  const pdfLank = (kalla, text, title) => {
    const d = kalla && Bank.data.dokument.find((x) => x.id === kalla.dokument);
    if (d && !/\.pdf$/i.test(d.fil)) { text = ejPdf(text); title = title && ejPdf(title); }
    const h = pdfHref(kalla);
    return h ? '<a href="' + esc(h) + '" target="_blank" rel="noopener"' + (title ? ' title="' + esc(title) + '"' : "") + ">" + esc(text) + "</a>" : "";
  };

  // ---------- Namn ----------
  const tillfalleNamn = (tid_) => { const t = Bank.tillfalle(tid_); return t ? t.namn : tid_; };
  // Kort namn i listornas metarad: "Övningstenta A – Flervariabelanalys (M0068M)" blir "Övningstenta A".
  const tillfalleKort = (tid_) => tillfalleNamn(tid_).split(" – ")[0];
  // Uppgiftens titel som HTML: 30 titlar har matte ($xye^{-x-y}$), som renderas med KaTeX.
  const titelHtml = (u) => (u.titel ? mdRad(u.titel, u.id + " titel") : esc(uppgiftNamn(u)));
  // "Uppgift 4" eller "Alternativ uppgift 6 (M0072M)"
  function uppgiftNamn(u) {
    if (u.alternativ_till) return "Alternativ uppgift " + u.nummer + " (" + u.kurs + ")";
    return "Uppgift " + u.nummer;
  }
  // Kapitlen med huvudkapitlet först: "15.5, 15.6"
  function kapitelText(u) {
    const k = u.klassificering.kapitel.slice().sort((a, b) => (a.roll === "huvud" ? -1 : 0) - (b.roll === "huvud" ? -1 : 0));
    return k.map((c) => c.id).join(", ");
  }

  // ---------- Status ----------
  // Markör i listor: ○ ej gjord, ◐ med hjälp, ● själv (DESIGNLAG §4). Ordet finns i title och för skärmläsare.
  function statusMarkor(id) {
    const s = Status.status(id);
    const namn = s ? Status.STATUSAR[s] : "Ej gjord";
    return '<span class="markor" data-status="' + (s || "ej") + '" title="' + namn + '"><span class="dold">' + namn + "</span></span>";
  }
  function statusKnappar(id) {
    const s = Status.status(id);
    return Object.entries(Status.STATUSAR).map(([k, namn], i) =>
      '<button type="button" class="statusval" data-status="' + k + '" data-uppgift="' + esc(id) + '" aria-pressed="' + (s === k) + '"'
      + ' title="Tangent ' + (i + 1) + '">' + statusMarkorEnkel(k) + esc(namn) + "</button>").join("");
  }
  // "3 av 7 gjorda (2 själv, 1 med hjälp) · 1 inte klarad". Gjorda = klarade med hjälp eller själv.
  // S8 (förslag 7): när allt är gjort står det så ("Alla 6 gjorda · 6 själv").
  function framsteg(r, antal) {
    const gjorda = r.sjalv + r.hjalp;
    if (antal && gjorda >= antal) return "Alla " + antal + " gjorda · " + [r.sjalv ? r.sjalv + " själv" : "", r.hjalp ? r.hjalp + " med hjälp" : ""].filter(Boolean).join(", ");
    return gjorda + " av " + antal + " gjorda" + (gjorda ? " (" + r.sjalv + " själv, " + r.hjalp + " med hjälp)" : "")
      + (r.inteklarad ? " · " + inteKlarad(r.inteklarad) : "");
  }
  const inteKlarad = (n) => n + " inte klarad" + (n === 1 ? "" : "e");
  const statusMarkorEnkel = (k) => '<span class="markor" data-status="' + k + '" aria-hidden="true"></span>';

  // Bokmärke (en självklar ikon, DESIGNLAG §4).
  const BOKMARKE = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
    + '<path d="M6.5 3.5h11v17l-5.5-4.2-5.5 4.2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>';
  function bokmarke(id) {
    const p = Status.arSparad(id);
    return '<button type="button" class="spara" data-spara="' + esc(id) + '" aria-pressed="' + p + '" aria-label="'
      + (p ? "Sparad. Tryck för att ta bort" : "Spara uppgiften") + '" title="' + (p ? "Sparad (S)" : "Spara uppgiften (S)") + '">' + BOKMARKE + "</button>";
  }

  // ---------- Navigering ----------
  // Varifrån man kom till en uppgift. fran: "tillfalle:<id>", "kapitel:<id>", "plats:<1–6|utanfor>", "sparade".
  // Ger listan som Nästa/Föregående går i, föräldern som Tillbaka går till, och dess namn.
  // Hör uppgiften inte till listan som fran pekar på (t.ex. en gammal länk), gäller dess eget tillfälle.
  // Ett aktivt filter gäller också Nästa/Föregående (uppgiften man står på är alltid med).
  // Listan ordnas grupp för grupp (k.grupper), som vyn visar den: t.ex. huvudkapitel före också-kapitel.
  function kontext(uid, fran) {
    let k = kontextFor(uid, fran);
    if (!k.ids.includes(uid)) k = kontextFor(uid, null);
    if (window.Filter) k.ids = (k.grupper || [k.ids]).flatMap((g) => Filter.ordna(g, uid));
    return k;
  }
  // Platsens grupper som Tentan visar dem: kärnan per kategori, sedan Kan också komma här.
  const KAT_GRUPPER = ["stromberg", "ai-genererad", "m0055m", "problemseminarium"];
  const platsGrupper = (d) => KAT_GRUPPER.map((kat) => d.karna.filter((id) => Bank.uppgift(id).kategori === kat)).concat([d.ocksa]);
  function kontextFor(uid, fran) {
    const u = Bank.uppgift(uid);
    const [typ, varde] = (fran || "").split(":");
    if (typ === "kapitel" && Bank.kapitelInfo(varde)) {
      const k = Bank.kapitelUppgifter(varde);
      return { fran, ids: k.huvud.concat(k.ocksa), grupper: [k.huvud, k.ocksa], foralder: "#/uppgifter/kapitel/" + varde, namn: varde + " " + Bank.kapitelInfo(varde).titel };
    }
    if (typ === "plats" && Bank.PLATSER.includes(+varde)) {
      const d = Bank.platsDelar(+varde);
      return { fran, ids: d.karna.concat(d.ocksa), grupper: platsGrupper(d), foralder: "#/uppgifter/tentan/" + varde, namn: "Uppgift " + varde + " på tentan" };
    }
    if (typ === "plats" && varde === "utanfor") {
      return { fran, ids: Bank.platsDelar(null).karna, grupper: platsGrupper(Bank.platsDelar(null)), foralder: "#/uppgifter/tentan/utanfor", namn: "Utanför Thomas upplägg" };
    }
    if (typ === "schema" && window.Schema) {
      const k = Schema.kontext(varde, uid);
      if (k) return Object.assign({ fran }, k);
    }
    if (typ === "sparade") {
      const ids = Status.sparadeIds();
      return { fran, ids: ids.includes(uid) ? ids : [uid], foralder: "#/uppgifter/kalla/sparade", namn: "Sparade" };
    }
    const tl = typ === "tillfalle" && Bank.tillfalle(varde) ? varde : u.tillfalle;
    const t = Bank.tillfalle(tl);
    return { fran: "tillfalle:" + tl, ids: t.uppgifter.concat(t.alternativa_uppgifter || []), foralder: "#/uppgifter/kalla/" + tl, namn: t.namn };
  }
  const uppgiftHref = (id, fran) => "#/uppgift/" + encodeURIComponent(id) + (fran ? "?fran=" + encodeURIComponent(fran) : "");

  // namnHtml: färdig HTML i stället för namnet (uppgiftsvyn: källa och kapitel, S8).
  function kontextrad(foralder, namn, etikett = "Tillbaka", namnHtml = "") {
    return '<div class="kontext"><a href="' + esc(foralder) + '" data-tillbaka="' + esc(foralder) + '">← ' + esc(etikett) + "</a>"
      + (namnHtml ? '<span class="kontext-namn">' + namnHtml + "</span>" : namn ? '<span class="kontext-namn">' + esc(namn) + "</span>" : "") + "</div>";
  }

  // ---------- Svårighet som chili (S8, Jonatans chili-rating.md) ----------
  // Fem chili, de första n fulla, resten samma ikon med opacity 0,22. Ingen egen färg (currentColor).
  // Ikonen är chili.svg (viewBox 0 0 12 16) oförändrad. hojd i px, 10–16.
  const CHILI = '<svg aria-hidden="true" viewBox="0 0 12 16" fill="none"%K><path d="M3 4.6 Q6 3.4 9 4.6 Q9.8 11 6.6 14.2 Q5 15.8 3.2 15.2 Q2.4 14.7 3.5 14.2 Q5.6 12.4 3 4.6 Z" fill="currentColor"/>'
    + '<path d="M6 4 Q5.8 1.6 8.8 1.1" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>';
  function chili(n, hojd = 14) {
    let h = "";
    for (let i = 1; i <= 5; i++) h += CHILI.replace("%K", i <= n ? "" : ' class="tom"');
    return '<span class="chili-rating" role="img" aria-label="Svårighetsgrad ' + n + ' av 5" title="Svårighetsgrad ' + n + ' av 5" style="--chili-h:' + hojd + 'px">' + h + "</span>";
  }

  // ---------- Uppgiftsrad i listor ----------
  // ○  Titel                     9 jan 2024 · 13.7 · (chili)  →
  // S8 (Jonatan 2026-12-20): titel, tyst datum, svårighet och sekundära kapitel; inget nummer, inget ordet "svårighet".
  // visaKalla: tillfället (datumet) i metaraden när listan blandar tillfällen.
  // Sekundära kapitel = kapitel med rollen "också"; det kapitel man står i (fran "kapitel:15.5") visas inte.
  // Små fakta i listorna (källa, kapitel) som etiketter (S11). html: redan escapad.
  const tagg = (html) => '<span class="tagg">' + html + "</span>";
  const KALLA_KORT = { stromberg: "Thomas", m0055m: "M0055M" };
  function uppgiftsrad(id, fran, { visaKalla = false } = {}) {
    const u = Bank.uppgift(id);
    const har = /^kapitel:/.test(fran || "") ? decodeURIComponent(fran.slice(8)) : null;
    const meta = [];
    // S8 (förslag 11): vems tenta det är, "Thomas 29 maj 2026", "M0055M 9 jan 2024"; seminarier och AI-tentor med sitt namn.
    if (visaKalla) meta.push(esc((KALLA_KORT[u.kategori] ? KALLA_KORT[u.kategori] + " " : "") + tillfalleKort(u.tillfalle).replace(/^Tenta /, "")));
    const sek = u.klassificering.kapitel.filter((c) => c.roll !== "huvud" && c.id !== har).map((c) => c.id);
    meta.push(...sek.map(esc));
    const niva = u.svarighet && u.svarighet.niva ? chili(u.svarighet.niva, 12) : "";
    return '<li><a class="urad" href="' + esc(uppgiftHref(id, fran)) + '">' + statusMarkor(id)
      + '<span class="urad-titel">' + titelHtml(u) + "</span>"
      + '<span class="urad-meta">' + meta.map(tagg).join("") + niva + "</span>"
      + '<span class="pil" aria-hidden="true">→</span></a></li>';
  }
  const uppgiftslista = (ids, fran, val) => '<ul class="ulista">' + ids.map((id) => uppgiftsrad(id, fran, val)).join("") + "</ul>";

  // ---------- Kopiera (för att klistra in i en AI) ----------
  const utanKommentarer = (t) => String(t || "").replace(/<!--[\s\S]*?-->[ \t]*\n?/g, "");
  function kopieraText(uid, medLosning) {
    const u = Bank.uppgift(uid);
    const rader = [
      "Kurs: M0068M Flervariabelanalys (LTU), kursbok Adams & Essex, Calculus. Matten är skriven i LaTeX.",
      "Källa: " + tillfalleNamn(u.tillfalle) + ", " + uppgiftNamn(u).toLowerCase() + (u.poang ? " (" + u.poang + " p)" : "") + "."
        + (u.kategori === "ai-genererad" ? " AI-genererad övningsuppgift, inte en riktig tentauppgift." : ""),
      "Kapitel i Adams: " + kapitelText(u) + ".",
      "", "Uppgift:", utanKommentarer(Bank.uppgiftText(u)),
    ];
    if (medLosning) {
      rader.push("", "Svar:");
      for (const s of u.svar) rader.push((s.del ? "(" + s.del + ") " : "") + Bank.visa(s, "korrekt"));
      if (u.losning && u.losning.text_md) rader.push("", "Lösningsförslag (" + u.losning.rubrik + "):", utanKommentarer(Bank.visa(u.losning, "text")));
    }
    return rader.join("\n");
  }
  async function kopiera(knapp) {
    const text = kopieraText(knapp.dataset.kopiera, knapp.dataset.medLosning === "1");
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch (e) {
      const ta = document.createElement("textarea");
      ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
      ta.remove();
    }
    const mal = knapp.querySelector(".knapp-text") || knapp;   // knappen kan ha en tangent (kbd) bredvid texten
    const etikett = mal.textContent;
    mal.textContent = ok ? "Kopierat" : "Kunde inte kopiera";
    setTimeout(() => { if (knapp.isConnected) mal.textContent = etikett; }, 1600);
  }

  // Statusknappar och bokmärken i det som visas, efter statusen just nu. Används när en annan flik
  // ändrat statusen: en öppen uppgift ritas inte om, så att en öppnad lösning står kvar (FUNKTIONER rad 44).
  function uppdateraKnappar(rot) {
    rot.querySelectorAll(".statusval").forEach((b) => b.setAttribute("aria-pressed", String(Status.status(b.dataset.uppgift) === b.dataset.status)));
    rot.querySelectorAll("[data-spara]").forEach((k) => {
      const p = Status.arSparad(k.dataset.spara);
      k.setAttribute("aria-pressed", String(p));
      k.setAttribute("aria-label", p ? "Sparad. Tryck för att ta bort" : "Spara uppgiften");
      k.title = p ? "Sparad (S)" : "Spara uppgiften (S)";
    });
  }

  // ---------- Klick som gäller överallt ----------
  document.addEventListener("click", (e) => {
    const sp = e.target.closest("[data-spara]");
    if (sp) {
      const p = Status.vaxlaSparad(sp.dataset.spara);
      sp.setAttribute("aria-pressed", String(p));
      sp.setAttribute("aria-label", p ? "Sparad. Tryck för att ta bort" : "Spara uppgiften");
      sp.title = p ? "Sparad (S)" : "Spara uppgiften (S)";
      return;
    }
    const st = e.target.closest(".statusval");
    if (st) {
      Status.vaxla(st.dataset.uppgift, st.dataset.status);
      const s = Status.status(st.dataset.uppgift);
      document.querySelectorAll('.statusval[data-uppgift="' + CSS.escape(st.dataset.uppgift) + '"]')
        .forEach((b) => b.setAttribute("aria-pressed", String(s === b.dataset.status)));
      return;
    }
    const ko = e.target.closest("[data-kopiera]");
    if (ko) { kopiera(ko); return; }
    const tb = e.target.closest("[data-tillbaka]");
    if (tb && !e.ctrlKey && !e.metaKey && !e.shiftKey) { e.preventDefault(); Router.tillbaka(tb.dataset.tillbaka); }
  });

  // ---------- Sidfot: en tyst rad (DESIGNLAG L5, L6). Fel syns tills de är lösta. ----------
  // Sidfoten (layout.md §7): Hjälp · Strategi · Inställningar, sparläget och varningar tills de är lösta.
  function sidfot(el) {
    const l = Status.lage;
    let text;
    if (l.fel === "blockerad") text = '<span class="varning">Webbläsaren tillåter inte sparande. Det du markerar försvinner när fliken stängs.</span>';
    else if (l.fel === "full") text = '<span class="varning">Lagringen i webbläsaren är full. Det senaste sparades inte.</span>';
    else text = l.senast ? "Sparad i webbläsaren " + tid(l.senast) : "Sparas i webbläsaren";
    // Kopian på disken: syns här bara när den behöver något.
    let kopia = "";
    if (window.Sparfil && Sparfil.lage === "behover-ok") kopia = '<span>Kopian på disken väntar. <button type="button" class="lank" data-inst="sparfil-ateranslut">Fortsätt kopiera</button></span>';
    else if (window.Sparfil && Sparfil.lage === "fel") kopia = '<span class="varning">Kopian på disken kunde inte skrivas. <a href="#/installningar">Inställningar</a></span>';
    const sep = '<span class="sep" aria-hidden="true">·</span>';
    el.innerHTML = '<nav class="sidfot-lankar" aria-label="Mer"><button type="button" class="lank" data-hjalp>Hjälp</button>' + sep
      + '<a href="#/strategi">Strategi</a>' + sep + '<a href="#/installningar">Inställningar</a></nav>'
      + '<p class="sidfot-lage"><span role="status">' + text + "</span>" + (kopia ? sep + kopia : "") + "</p>";
  }

  // Studietips (layout.md §7): ett strategiblock som en tyst, hopfälld rad. Tom om studietipsen är av.
  function strategiRad(nr) {
    const b = (window.STRATEGI || []).find((x) => x.nr === nr);
    if (!b || installning.las("studietips", "pa") !== "pa") return "";
    return '<details class="strategi"><summary><span class="strategi-titel">' + esc(b.titel) + ".</span> " + mdRad(b.kort, "strategi " + nr) + "</summary>"
      + '<div class="text">' + md(b.text, "strategi " + nr) + '</div><p class="kalla"><a href="#/strategi">Alla studietips</a></p></details>';
  }

  window.Delar = {
    esc, ochLista, tagg, installning, md, mdRad, mdFig, harFigur, figurHtml, pdfHref, pdfLank, tillfalleNamn, tillfalleKort, titelHtml, uppgiftNamn, kapitelText,
    statusMarkor, statusKnappar, uppdateraKnappar, framsteg, inteKlarad, bokmarke, kontext, uppgiftHref, kontextrad, chili, kopieraText, sidfot, strategiRad, uppgiftsrad, uppgiftslista,
  };
})();
