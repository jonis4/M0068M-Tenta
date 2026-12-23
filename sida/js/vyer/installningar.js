// Inställningar (AI/layout.md §7): tema, studietips, kopia på disken, flytta till en annan dator, rensa.
// Nås från sidfoten. Bygger på M0067M-sidans inställningar. Rensa och läs in frågar på plats och kan
// ångras i 15 sekunder (DESIGNLAG L5 och §5: ångra hellre än fråga, bekräftelseknappen säger vad den gör).
(function () {
  "use strict";
  const { esc } = Delar;
  let lage = null;   // null | { typ: "rensa" } | { typ: "import", granskning } | { typ: "meddelande", text, angra }

  // Samma flikar som i Uppgifter och filtret: ord där det valda är fetat (S11, Jonatan: inga reglage).
  const flikar = (etikett, val) => '<div class="flikar" role="group" aria-label="' + esc(etikett) + '">'
    + val.map(([handling, namn, vald]) => '<button type="button" class="flik" data-inst="' + handling + '" aria-pressed="' + vald + '">' + esc(namn) + "</button>").join("") + "</div>";
  const rad = (namn, hjalp, kontroll) => '<div class="inst-rad"><div class="inst-text"><p class="inst-namn">' + namn + "</p>"
    + (hjalp ? '<p class="inst-hjalp">' + hjalp + "</p>" : "") + "</div>" + (kontroll ? '<div class="inst-kontroll">' + kontroll + "</div>" : "") + "</div>";
  const lank = (h, t) => '<button type="button" class="lank" data-inst="' + h + '">' + esc(t) + "</button>";

  const tema = () => Delar.installning.las("tema", "auto");
  const studietips = () => Delar.installning.las("studietips", "pa") === "pa";

  // Hur mycket data som finns, ur samma export som Ladda ner ger.
  function sammanfattning() {
    const e = Status.exportera();
    const r = { sjalv: 0, hjalp: 0, inteklarad: 0 };
    for (const p of Object.values(e.uppgifter)) if (p && p.status in r) r[p.status]++;
    const n = r.sjalv + r.hjalp + r.inteklarad, sparade = Object.keys(e.sparade).length;
    return { n, sparade, text: n + " av " + Object.keys(Bank.data.uppgifter).length + " uppgifter har status"
      + (n ? " (" + r.sjalv + " själv, " + r.hjalp + " med hjälp, " + Delar.inteKlarad(r.inteklarad) + ")" : "")
      + (sparade ? " · " + sparade + (sparade === 1 ? " sparad" : " sparade") : "") };
  }

  function kopiaRad() {
    if (!window.Sparfil || !Sparfil.stod) return rad("Kopia på disken", "Finns bara i Edge och Chrome. Använd Ladda ner nedan i stället.", "");
    const namn = "<strong>" + esc(Sparfil.namn || "") + "</strong>";
    switch (Sparfil.lage) {
      case "aktiv":
        return rad("Kopia på disken", "Skrivs automatiskt till " + namn + " varje gång du markerar något.", lank("sparfil-valj", "Byt fil") + " · " + lank("sparfil-sluta", "Stäng av"));
      case "behover-ok":
        return rad("Kopia på disken", "Webbläsaren vill att du godkänner kopian till " + namn + " en gång per besök.",
          '<button type="button" class="knapp" data-inst="sparfil-ateranslut">Fortsätt kopiera</button> ' + lank("sparfil-sluta", "Stäng av"));
      case "fel":
        return rad("Kopia på disken", '<strong class="varning">Kunde inte skriva till ' + esc(Sparfil.namn || "filen") + ".</strong>", lank("sparfil-valj", "Välj fil igen") + " · " + lank("sparfil-sluta", "Stäng av"));
      default:
        return rad("Kopia på disken", "Sparar filen m0068m-tentasida-status.json i en mapp du väljer. Den uppdateras sedan automatiskt och skyddar om webbläsarens data rensas.",
          '<button type="button" class="knapp" data-inst="sparfil-valj">Spara kopia…</button>');
    }
  }

  function innehall() {
    const s = sammanfattning();
    const allmant = rad("Tema", "", flikar("Tema", [["tema:auto", "Auto", tema() === "auto"], ["tema:light", "Ljust", tema() === "light"], ["tema:dark", "Mörkt", tema() === "dark"]]))
      + rad("Studietips", 'Korta tips ur <em>A Mind for Numbers</em> där de passar: när du öppnat en lösning, innan en tenta och när du lämnar in. Alla finns under <a href="#/strategi">Strategi</a>.',
        flikar("Studietips", [["studietips:pa", "På", studietips()], ["studietips:av", "Av", !studietips()]]));
    let data;
    if (lage && lage.typ === "import") {
      const g = lage.granskning;
      data = '<div class="inst-fraga" role="alert"><p>Kopian innehåller status för ' + g.antal + " uppgifter. Den ersätter det du har nu (" + s.n + " uppgifter).</p>"
        + '<p class="tl-fraga-knappar"><button type="button" class="knapp" data-inst="importera-ok">Ersätt med kopian</button>' + lank("avbryt", "Avbryt") + "</p></div>";
    } else if (lage && lage.typ === "rensa") {
      data = '<div class="inst-fraga" role="alert"><p>Rensa status för alla ' + s.n + " uppgifter" + (s.sparade ? " och " + s.sparade + " sparade" : "") + "? Du kan ångra i 15 sekunder.</p>"
        + '<p class="tl-fraga-knappar"><button type="button" class="knapp-farlig" data-inst="rensa-ok">Rensa all data</button>' + lank("avbryt", "Avbryt") + "</p></div>";
    } else {
      data = (lage && lage.typ === "meddelande" ? '<p class="meddelande" role="status">' + esc(lage.text)
          + (lage.angra && Status.kanAngra() ? " " + lank("angra", "Ångra") : "") + "</p>" : "")
        + kopiaRad()
        + rad("Flytta till en annan dator", "Ladda ner ger filen m0068m-tentasida-status-&lt;datum&gt;.json. Läs in den på den andra datorn.",
          '<button type="button" class="knapp" data-inst="exportera">Ladda ner</button> <button type="button" class="knapp" data-inst="importera">Läs in</button>')
        + '<p class="rensa-rad">' + lank("rensa", "Rensa all data") + "</p>";
    }
    return '<section class="inst-grupp" aria-label="Allmänt">' + allmant + "</section>"
      + '<section class="inst-grupp" aria-labelledby="data-rubrik"><h2 id="data-rubrik" class="etikett">Din data</h2>'
      + '<p class="inst-sammanfattning">Allt du markerar sparas automatiskt i webbläsaren.<br><span class="tyst">' + esc(s.text) + "</span></p>"
      + data + '<p class="inst-hjalp">Uppgiftsbanken byggd ' + esc(Bank.data.meta.byggd) + ".</p></section>"
  }

  function rita(el) {
    document.title = "Inställningar · M0068M";
    el.innerHTML = Delar.kontextrad("#/hem", "", Router.tillbakaNamn("Hem")) + "<h1>Inställningar</h1>" + '<div id="installningar">' + innehall() + "</div>";
  }
  // Ritar bara om innehållet (fokus och scrolläge står kvar, DESIGNLAG §7.8).
  function ritaOm() {
    const d = document.getElementById("installningar");
    if (d) d.innerHTML = innehall();
    const f = d && d.querySelector(".inst-fraga button");
    if (f) f.focus();
  }

  // ---------- Ladda ner och läs in ----------
  function exportera() {
    const json = JSON.stringify(Status.exportera(), null, 1);
    const url = URL.createObjectURL(new Blob([json], { type: "application/json" }));
    const a = document.createElement("a");
    a.href = url;
    a.download = "m0068m-tentasida-status-" + new Date().toISOString().slice(0, 10) + ".json";
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  const filval = document.createElement("input");
  filval.type = "file"; filval.accept = ".json,application/json"; filval.hidden = true;
  document.body.appendChild(filval);
  // Läser en vald fil. Finns också som Installningar.lasText, så att testerna kan läsa in utan filväljaren.
  function lasText(text) {
    let g;
    try { g = Status.granska(JSON.parse(text)); } catch (e) { g = { ok: false, fel: "Filen gick inte att läsa som JSON." }; }
    lage = g.ok ? { typ: "import", granskning: g } : { typ: "meddelande", text: g.fel };
    ritaOm();
  }
  filval.addEventListener("change", () => {
    const fil = filval.files[0];
    if (!fil) return;
    fil.text().then((t) => { filval.value = ""; lasText(t); });
  });

  // ---------- Klick ----------
  let angraTimer = null;
  function visaMeddelande(text, angra) {
    lage = { typ: "meddelande", text, angra };
    ritaOm();
    clearTimeout(angraTimer);
    if (angra) angraTimer = setTimeout(ritaOm, Status.angraKvar + 50);   // Ångra försvinner när tiden gått ut
  }
  document.addEventListener("click", (e) => {
    const k = e.target.closest("[data-inst]");
    if (!k) return;
    const h = k.dataset.inst;
    if (k.getAttribute("aria-pressed") === "true") return;
    if (h.startsWith("tema:")) {
      const t = h.slice(5);
      Delar.installning.skriv("tema", t);
      if (t === "auto") delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme = t;
      return ritaOm();
    }
    if (h.startsWith("studietips:")) { Delar.installning.skriv("studietips", h.slice(11)); return ritaOm(); }
    if (h === "exportera") return exportera();
    if (h === "importera") return filval.click();
    if (h === "sparfil-valj") return Sparfil.valj();
    if (h === "sparfil-ateranslut") return Sparfil.ateranslut();
    if (h === "sparfil-sluta") return Sparfil.sluta();
    if (h === "rensa") lage = { typ: "rensa" };
    else if (h === "avbryt") lage = null;
    else if (h === "rensa-ok") { Status.rensa(); return visaMeddelande("All status och alla sparade uppgifter är rensade.", true); }
    else if (h === "importera-ok") { const g = lage.granskning; Status.ersattAllt(g.uppgifter, g.sparade); return visaMeddelande("Kopian är inläst.", true); }
    else if (h === "angra") { Status.angra(); return visaMeddelande("Ångrat.", false); }
    ritaOm();
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && lage && (lage.typ === "rensa" || lage.typ === "import") && document.getElementById("installningar")) { lage = null; ritaOm(); }
  });
  if (window.Sparfil) Sparfil.vidAndring(ritaOm);

  window.Installningar = { lasText };
  window.Vyer = window.Vyer || {};
  window.Vyer.installningar = { rita };
})();
