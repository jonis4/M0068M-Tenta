// Schema: Jonatans pluggschema fram till tentan 13 jan 2027, byggt som Idag i hans gamla tentaapp
// (Documents/tentor/sida, js/app.js vyIdag/vySchema, AI/tentasida-layout.md §4.1). Jonatan 2026-12-20.
//   #/schema               idag (före första dagen: första dagen)
//   #/schema/ÅÅÅÅ-MM-DD    en annan dag, pilar ← → mellan dagarna
//   #/schema/hela          hela schemat som en enkel lista
// Dag → pass (rubrik, beskrivning, uppgifter, tenta). Passet man står på är "Nu" med Starta; klara och kommande
// pass är hopfällda. Ett tentapass startar tentaläget och listar inte uppgifterna. Repetera räknas fram ur statusen
// (gjord med hjälp: dagen efter, gjord själv: efter 3 dagar) och står inte i schemat; en repetitionsuppgift läggs
// till dagens sista vanliga pass och sparas för dagen.
// Innehåll: ämnesordningen från intervjun (inlarningsmetod-intervju.md), 2 pass à 2 uppgifter, ledigt 24–26 dec och
// 31 dec–1 jan, två hela tentor (Thomas 27 aug och 20 okt 2026, sparas orörda till dess). Inga föreläsningar.
(function () {
  "use strict";
  const T = (d, u) => "M0068M_" + d + "_u" + u, O = (d, u) => "M0055M_" + d + "_u" + u, S = (p, u) => "M0068M_seminarie_" + p + "_u" + u;
  const hela = (d) => [1, 2, 3, 4, 5, 6].map((u) => T(d, u));
  const P = (rubrik, beskrivning, uppgifter) => ({ rubrik, beskrivning, uppgifter });
  const tvaPass = (tema, a, b) => [P("Pass 1", tema + ", grunden", a), P("Pass 2", tema + ", tentanivå", b)];
  const tentaPass = (nr, d, namn) => Object.assign(P("Tenta " + nr, namn + ", uppgift 1–6 under tentaliknande former. Gå igenom och sätt status direkt efteråt.", hela(d)), { tenta: "M0068M_" + d });

  const SCHEMA = {
    tentadatum: "2027-01-13",
    dagar: [
      { datum: "2026-12-21", pass: tvaPass("Trippelintegraler (15.5)", [S("PS3b", 1), O("2024-08-29", 5)], [S("PS3b", 2), O("2024-01-09", 5)]) },
      { datum: "2026-12-22", pass: tvaPass("Cylindriska och sfäriska koordinater (15.6)", [S("PS3b", 3), S("PS3b", 4)], [T("2026-05-29", 4), O("2024-03-14", 5)]) },
      { datum: "2026-12-23", pass: tvaPass("Extremvärden på kompakt område (14.2)", [S("PS2", 6), S("PS2", 7)], [T("2026-05-29", 1), O("2025-08-28", 2)]) },
      { datum: "2026-12-24", notis: "Ledigt, jul." },
      { datum: "2026-12-25", notis: "Ledigt, jul." },
      { datum: "2026-12-26", notis: "Ledigt, jul." },
      { datum: "2026-12-27", pass: tvaPass("Kurvintegraler och konservativa fält (16.2–16.4)", [S("PS4", 3), S("PS4", 1)], [O("2025-05-28", 6), O("2024-01-09", 6)]) },
      { datum: "2026-12-28", pass: tvaPass("Greens sats (17.3)", [S("PS4", 6), O("2026-01-13", 6)], [T("2026-05-29", 5), O("2025-03-13", 6)]) },
      { datum: "2026-12-29", pass: tvaPass("Flödesintegraler och parametriserade ytor (16.5–16.6)", [S("PS5", 4), S("PS5", 6)], [O("2024-08-29", 7), O("2025-03-13", 7)]) },
      { datum: "2026-12-30", pass: tvaPass("Gauss sats (17.4)", [S("PS5", 7), O("2025-08-28", 7)], ["AI_A_u4", O("2025-01-14", 7)]) },
      { datum: "2026-12-31", notis: "Ledigt, nyår." },
      { datum: "2027-01-01", notis: "Ledigt, nyår." },
      { datum: "2027-01-02", pass: tvaPass("Gradient, riktningsderivata och kritiska punkter (13.7, 14.1)", [S("PS1", 8), T("2026-05-29", 2)], [O("2024-05-28", 3), O("2025-10-21", 1)]) },
      { datum: "2027-01-03", pass: tvaPass("Dubbelintegraler i polära koordinater (15.4)", [S("PS3a", 5), S("PS3a", 6)], [S("PS1", 10), O("2024-10-23", 4)]) },
      { datum: "2027-01-04", pass: [P("Pass 1", "Blandat", ["AI_B_u1", "AI_B_u4"]), P("Pass 2", "Blandat", ["AI_B_u6", "AI_B_u2"])] },
      { datum: "2027-01-05", pass: [P("Pass 1", "Blandat", ["AI_B_u5", "AI_C_u1"]), P("Pass 2", "Blandat", ["AI_C_u3", "AI_C_u5"])] },
      { datum: "2027-01-06", pass: [tentaPass(1, "2026-08-27", "Thomas tenta 27 aug 2026")] },
      { datum: "2027-01-07", pass: [P("Pass 1", "Räkna om de uppgifter från tenta 1 som inte är gjorda själv.", hela("2026-08-27")), P("Pass 2", "Blandat", ["AI_C_u2", "AI_C_u4"])] },
      { datum: "2027-01-08", pass: [P("Pass 1", "Blandat", ["AI_A_u1", "AI_A_u6"]), P("Pass 2", "Blandat", [O("2026-03-12", 5), O("2026-01-13", 7)])] },
      { datum: "2027-01-09", pass: [tentaPass(2, "2026-10-20", "Thomas tenta 20 okt 2026")] },
      { datum: "2027-01-10", pass: [P("Pass 1", "Räkna om de uppgifter från tenta 2 som inte är gjorda själv.", hela("2026-10-20")), P("Pass 2", "Blandat", [O("2026-01-13", 5), O("2024-03-14", 6)])] },
      { datum: "2027-01-11", pass: [P("Pass 1", "Blandat, gärna de typer som gick sämst på tentorna", [O("2025-01-14", 4), O("2026-03-12", 6)]), P("Pass 2", "Blandat", [O("2025-10-21", 5), "AI_A_u5"])] },
      { datum: "2027-01-12", pass: [P("Lätt dag", "Inga nya uppgifter. Läs igenom felloggen och formlerna, och lägg dig i tid.", [])] },
    ],
  };
  const dagMap = Object.fromEntries(SCHEMA.dagar.map((d) => [d.datum, d]));
  const forstaDag = SCHEMA.dagar[0].datum;

  const DAG = 86400000;
  const isoAv = (d) => d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0");
  const datumAv = (s) => { const [y, m, d] = s.split("-").map(Number); return new Date(y, m - 1, d); };
  const idagIso = () => isoAv(Kurs.idag());
  const plusDagar = (iso, n) => isoAv(Kurs.plus(datumAv(iso), n));
  const dagarMellan = (a, b) => Math.round((datumAv(b) - datumAv(a)) / DAG);
  const VECKODAG = ["Söndag", "Måndag", "Tisdag", "Onsdag", "Torsdag", "Fredag", "Lördag"];
  const datumText = (iso) => VECKODAG[datumAv(iso).getDay()] + " " + Kurs.kort(datumAv(iso));
  const klarad = (id) => { const s = Status.status(id); return s === "sjalv" || s === "hjalp"; };

  // ---------- Repetera (spridd repetition) ----------
  // Gjord med hjälp (tidigast dagen efter) eller gjord själv för minst tre dagar sedan. Uppgifter i dagens pass tas inte med.
  function repeteraLista(dag) {
    const idag = idagIso();
    const iDagensPass = new Set(dag && dag.pass ? dag.pass.flatMap((ps) => ps.uppgifter) : []);
    return Status.markerade().map((id) => ({ id, s: Status.status(id), tid: Status.tid(id) }))
      .filter(({ id, s, tid }) => {
        if (!s || !tid || iDagensPass.has(id) || !Bank.uppgift(id)) return false;
        const sedan = dagarMellan(isoAv(new Date(tid)), idag);
        return (s === "hjalp" && sedan >= 1) || (s === "sjalv" && sedan >= 3);
      })
      .sort((a, b) => (a.s === "hjalp" ? 0 : 1) - (b.s === "hjalp" ? 0 : 1) || Date.parse(a.tid) - Date.parse(b.tid))
      .map(({ id }) => id);
  }
  // Dagens sista pass med uppgifter (inte tentapass) får en repetitionsuppgift.
  function repPassIndex(dag) {
    let r = -1;
    if (dag && dag.pass) dag.pass.forEach((ps, i) => { if (ps.uppgifter.length && !ps.tenta) r = i; });
    return r;
  }
  // Väljs en gång per dag och sparas, så att den inte byts ut medan man räknar.
  function dagensRepetition(dag, datum) {
    if (datum !== idagIso() || repPassIndex(dag) < 0) return null;
    const nyckel = "m0068m.repetition." + datum;
    try { const sparad = localStorage.getItem(nyckel); if (sparad && Bank.uppgift(sparad)) return sparad; } catch (e) { /* väljs igen */ }
    const forsta = repeteraLista(dag)[0] || null;
    if (forsta) { try { localStorage.setItem(nyckel, forsta); } catch (e) { /* ignoreras */ } }
    return forsta;
  }
  function passIds(datum, i) {
    const dag = dagMap[datum], ps = dag && dag.pass && dag.pass[i];
    if (!ps) return [];
    const ids = ps.uppgifter.slice();
    if (i === repPassIndex(dag)) { const r = dagensRepetition(dag, datum); if (r && !ids.includes(r)) ids.push(r); }
    return ids;
  }
  let repeteraFrys = [];

  // ---------- Kontext för uppgiftsvyn (Delar.kontextFor): "schema:ÅÅÅÅ-MM-DD.N" eller "schema:repetera" ----------
  function kontext(varde, uid) {
    if (varde === "repetera") {
      if (!repeteraFrys.length) {
        const dag = dagMap[idagIso()], r = dagensRepetition(dag, idagIso());
        repeteraFrys = repeteraLista(dag).filter((x) => x !== r);
      }
      return { ids: repeteraFrys.includes(uid) ? repeteraFrys : [uid].concat(repeteraFrys), foralder: "#/schema", namn: "Repetera" };
    }
    const m = /^(\d{4}-\d\d-\d\d)\.(\d+)$/.exec(varde || "");
    if (!m || !dagMap[m[1]] || !dagMap[m[1]].pass || !dagMap[m[1]].pass[m[2] - 1]) return null;
    const href = m[1] === idagIso() ? "#/schema" : "#/schema/" + m[1];
    return { ids: passIds(m[1], m[2] - 1), foralder: href, namn: datumText(m[1]) + " · " + dagMap[m[1]].pass[m[2] - 1].rubrik };
  }

  // ---------- En dags läge: passens uppgifter, vad som är klart, passet man står på och vart Starta leder ----------
  // Delas av Schema-vyn och rutan på Hem (S10), så att de alltid säger samma sak.
  function dagLage(dag, datum) {
    const lista = dag.pass.map((ps, i) => passIds(datum, i));
    const klart = (i) => lista[i].length > 0 && lista[i].every((id) => Status.status(id));
    const nu = datum === idagIso() ? dag.pass.findIndex((ps, i) => lista[i].length > 0 && !klart(i)) : -1;
    const start = (i) => {
      if (dag.pass[i].tenta) return "#/tentalage/ny/" + dag.pass[i].tenta;
      const forsta = lista[i].find((id) => !klarad(id)) || lista[i][0];
      return forsta ? Delar.uppgiftHref(forsta, "schema:" + datum + "." + (i + 1)) : null;
    };
    return { lista, klart, nu, start };
  }

  // ---------- Hem: toppen och rutan med dagens pass (S10; delat i två i S11, Jonatan 2026-12-23) ----------
  // Ger det Hem visar: rubrik (dagar till tentan), rad (HTML: dagens ämne eller läge), knapp ({ href, text } eller null,
  // sidans enda huvudhandling) och ruta (HTML: dagens pass eller nästa pass; tom när det inte finns något att visa).
  function hemLage() {
    const { esc } = Delar;
    const idag = idagIso(), dag = dagMap[idag], kvar = dagarMellan(idag, SCHEMA.tentadatum);
    const rubrik = kvar > 1 ? kvar + " dagar till tentan" : kvar === 1 ? "Tentan är i morgon" : kvar === 0 ? "Tentan är idag" : "Tentan har varit";
    if (kvar <= 0) return { rubrik, rad: "", knapp: null, ruta: "" };

    const grund = (t) => (t || "").replace(/, (grunden|tentanivå)$/, "");
    const passText = (ps) => ps.tenta ? ps.rubrik + ": " + Bank.tillfalle(ps.tenta).namn.replace(/^Tenta /, "Thomas tenta ") : /^Pass \d+$/.test(ps.rubrik) ? grund(ps.beskrivning) : ps.rubrik;
    const somRuta = (titel, datum, inne) => '<section class="uv-ruta hem-schema" aria-labelledby="hs-rubrik"><div class="hs-topp"><h2 id="hs-rubrik">' + titel + "</h2>"
      + (datum ? '<span class="tyst siffror">' + datum + "</span>" : "") + "</div>" + inne + '<p class="hs-lank"><a href="#/schema/hela">Hela schemat</a></p></section>';
    const nasta = SCHEMA.dagar.find((x) => x.datum > idag && x.pass);
    const nastaText = nasta ? '<a href="#/schema/' + nasta.datum + '">' + datumText(nasta.datum) + "</a>" + esc(passText(nasta.pass[0])) : "";

    if (!dag || dag.notis) {
      const rad = esc(dag ? dag.notis : idag < forstaDag ? "Schemat har inte börjat än." : "Inget inlagt idag.");
      return { rubrik, rad, knapp: null, ruta: nasta ? somRuta("Nästa pass", "", '<p class="hs-text">' + nastaText + "</p>") : "" };
    }

    const l = dagLage(dag, idag);
    const teman = [...new Set(dag.pass.map((ps) => grund(ps.beskrivning)))], ettTema = teman.length === 1 && dag.pass.length > 1;
    let rad = '<span class="tyst">Idag</span> ' + esc(passText(dag.pass[Math.max(l.nu, 0)])), knapp = null, inne = "";
    dag.pass.forEach((ps, i) => {
      const ids = l.lista[i], klart = l.klart(i), gjorda = ids.filter((id) => Status.status(id)).length;
      const lage = klart ? "Klart" : !ids.length ? "" : gjorda ? gjorda + " av " + ids.length : ids.length + (ids.length === 1 ? " uppgift" : " uppgifter");
      inne += '<div class="hs-pass"><div class="hs-pass-topp"><h3>' + esc(ps.rubrik) + '</h3><span class="tyst siffror">' + lage + "</span></div>"
        // Har passen samma ämne står det i toppen och upprepas inte här.
        + (klart || ettTema ? "" : '<p class="hs-besk">' + esc(ps.beskrivning) + "</p>")
        // Ett tentapass listar inte uppgifterna (samma regel som i Schema). Klara pass är bara en rad.
        + (klart || ps.tenta || !ids.length ? "" : '<ul class="hs-lista">' + ids.map((id) => '<li><a href="' + esc(Delar.uppgiftHref(id, "schema:" + idag + "." + (i + 1))) + '">'
          + Delar.statusMarkor(id) + "<span>" + Delar.titelHtml(Bank.uppgift(id)) + "</span></a></li>").join("") + "</ul>") + "</div>";
    });
    if (l.nu >= 0) {
      const ps = dag.pass[l.nu], borjat = l.lista[l.nu].some((id) => Status.status(id));
      knapp = { href: l.start(l.nu), text: ps.tenta ? "Starta tentaläge" : (borjat ? "Fortsätt " : "Starta ") + ps.rubrik.toLowerCase() };
    } else if (l.lista.some((ids) => ids.length)) {
      const rep = repeteraLista(dag).filter((id) => id !== dagensRepetition(dag, idag));
      rad = "Dagens pass är klara.";
      if (rep.length) {
        repeteraFrys = rep;
        rad += " " + rep.length + (rep.length === 1 ? " uppgift" : " uppgifter") + " att repetera.";
        knapp = { href: Delar.uppgiftHref(rep[0], "schema:repetera"), text: "Repetera" };
      }
      if (nasta) inne += '<p class="hs-text"><span class="tyst">Nästa pass</span>' + nastaText + "</p>";
    }
    return { rubrik, rad, knapp, ruta: somRuta("Idag", Kurs.medDag(datumAv(idag)), inne) };
  }

  // ---------- Idag / en dag ----------
  function vyDag(visad) {
    const { esc, uppgiftsrad } = Delar;
    const idag = idagIso();
    const fore = idag < forstaDag;
    if (!visad) {
      if (idag > SCHEMA.tentadatum) return '<h1>Tentan har varit</h1><p class="tyst"><a href="#/schema/hela">Visa hela schemat</a></p>';
      visad = fore ? forstaDag : idag;
    }
    const dag = dagMap[visad], arIdag = visad === idag;
    const kvar = dagarMellan(visad, SCHEMA.tentadatum);
    const forra = plusDagar(visad, -1), nasta = plusDagar(visad, 1);
    const finns = (iso) => dagMap[iso] || iso === SCHEMA.tentadatum;
    const pil = (iso, tecken, namn) => finns(iso)
      ? '<a class="dagpil" href="#/schema/' + iso + '" data-ersatt aria-label="' + namn + '">' + tecken + "</a>"
      : '<span class="dagpil av" aria-hidden="true">' + tecken + "</span>";

    let html = '<div class="daghuvud">' + pil(forra, "‹", "Föregående dag") + "<h1>" + datumText(visad) + "</h1>" + pil(nasta, "›", "Nästa dag")
      + '<span class="kvar">' + (kvar > 0 ? kvar + (kvar === 1 ? " dag kvar" : " dagar kvar") : kvar === 0 ? "Tentadag" : "") + "</span></div>";
    if (!arIdag) {
      html += '<p class="tyst annan-dag">' + (fore && visad === forstaDag ? "Schemat börjar " + datumText(forstaDag).toLowerCase() + "." : "Du tittar på en annan dag än idag.")
        + (dagMap[idag] ? ' <a href="#/schema" data-ersatt>Till idag</a>' : "") + "</p>";
    }

    const repId = arIdag ? dagensRepetition(dag, visad) : null;
    let nu = -1;
    if (visad === SCHEMA.tentadatum) html += '<p class="notis">Tentan.</p>';
    else if (!dag) html += '<p class="tyst">Inget inlagt den här dagen.</p>';
    else if (dag.notis) html += '<p class="notis">' + esc(dag.notis) + "</p>";
    else {
      const l = dagLage(dag, visad), { lista, klart } = l;
      nu = l.nu;
      dag.pass.forEach((ps, i) => {
        const nr = i + 1, ids = lista[i], fran = "schema:" + visad + "." + nr;
        const href = l.start(i);
        const etikett = ps.tenta ? "Starta tentaläge" : "Starta";
        const besk = ps.beskrivning ? '<p class="pass-beskrivning">' + esc(ps.beskrivning) + "</p>" : "";
        const antal = ids.length + (ids.length === 1 ? " uppgift" : " uppgifter");
        // Ett tentapass listar inte uppgifterna (kapitel och typ skulle avslöja metoden).
        const rader = ps.tenta || !ids.length ? "" : '<ul class="ulista">' + ids.map((id) => {
          const rad = uppgiftsrad(id, fran, { visaKalla: true });
          return id === repId && !ps.uppgifter.includes(id) ? rad.replace('<span class="pil"', '<span class="rad-rep">repetition</span><span class="pil"') : rad;
        }).join("") + "</ul>";
        if (!ids.length) {
          html += '<section class="pass text-pass"><h2 class="del">' + esc(ps.rubrik) + "</h2>" + besk + "</section>";
        } else if (i === nu) {
          html += '<section class="pass pass-nu"><div class="pass-huvud"><h2 class="del">Nu · ' + esc(ps.rubrik) + "</h2>"
            + '<span class="pass-antal">' + antal + "</span></div>" + besk + rader
            + '<p><a class="huvudhandling" href="' + href + '">' + etikett + "</a></p></section>";
        } else if (arIdag) {
          // Klara och kommande pass är hopfällda till en rad.
          const k = klart(i);
          html += '<details class="pass hopfallt' + (k ? " klart" : "") + '"><summary><span class="pass-rubrik">' + esc(ps.rubrik) + "</span>"
            + '<span class="pass-antal">' + (k ? "Klart" : antal) + "</span></summary>"
            + besk + rader + (k ? "" : '<p><a class="knapp" href="' + href + '">' + etikett + "</a></p>") + "</details>";
        } else {
          // En annan dag: allt synligt men lågmält.
          html += '<section class="pass"><div class="pass-huvud"><h2 class="del">' + esc(ps.rubrik) + "</h2>"
            + '<span class="pass-antal">' + antal + "</span></div>" + besk + rader
            + (href ? '<p><a class="knapp" href="' + href + '">' + etikett + "</a></p>" : "") + "</section>";
        }
      });
    }
    if (arIdag) html += repeteraRad(dag, repId, nu === -1);
    return html + '<p class="hela-schemat"><a href="#/schema/hela">Visa hela schemat</a></p>';
  }

  function repeteraRad(dag, repId, passKlara) {
    repeteraFrys = repeteraLista(dag).filter((id) => id !== repId);
    if (!repeteraFrys.length) return "";
    const href = Delar.uppgiftHref(repeteraFrys[0], "schema:repetera"), n = repeteraFrys.length;
    return passKlara
      ? '<section class="pass pass-nu repetera"><div class="pass-huvud"><h2 class="del">Repetera</h2><span class="pass-antal">'
        + n + (n === 1 ? " uppgift" : " uppgifter") + '</span></div><p class="pass-beskrivning">Sitter de fortfarande? Räkna dem från noll utan att titta.</p>'
        + '<p><a class="huvudhandling" href="' + href + '">Starta</a></p></section>'
      : '<p class="repetera repetera-rad"><span>Repetera · ' + n + (repId ? " till" : (n === 1 ? " uppgift" : " uppgifter")) + "</span>"
        + '<a class="knapp" href="' + href + '">Starta</a></p>';
  }

  // ---------- Hela schemat: en enkel lista ----------
  function vyHela() {
    const { esc } = Delar;
    const idag = idagIso();
    const rad = (datum, innehall, ar) => "<li" + (ar ? ' class="idag"' : "") + '><a href="#/schema/' + datum + '">'
      + '<span class="schema-datum">' + datumText(datum) + (ar ? ' <span class="nu">idag</span>' : "") + "</span>"
      + '<span class="schema-innehall">' + innehall + "</span></a></li>";
    const rader = SCHEMA.dagar.map((d) => {
      if (d.notis) return rad(d.datum, esc(d.notis), d.datum === idag);
      const ids = [...new Set(d.pass.flatMap((ps) => ps.uppgifter))];
      const kort = (ps) => ps.tenta ? ps.rubrik + ": " + Bank.tillfalle(ps.tenta).namn : /^Pass \d+$/.test(ps.rubrik) ? ps.beskrivning : ps.rubrik;
      const texter = [...new Set(d.pass.map(kort).map((t) => t.replace(/, (grunden|tentanivå)$/, "")))];
      return rad(d.datum, texter.map(esc).join("<br>") + (ids.length ? ' <span class="tyst">· ' + ids.filter(klarad).length + "/" + ids.length + " gjorda</span>" : ""), d.datum === idag);
    }).join("") + rad(SCHEMA.tentadatum, "Tentan", SCHEMA.tentadatum === idag);
    return Delar.kontextrad("#/schema", "") + "<h1>Hela schemat</h1>"
      + '<p class="tyst">' + datumText(forstaDag) + " – " + datumText(SCHEMA.tentadatum).toLowerCase() + "</p>"
      + '<ul class="schemalista">' + rader + "</ul>";
  }

  function rita(el, adr) {
    const dag = adr && adr.dag;
    document.title = (dag === "hela" ? "Hela schemat" : dag ? datumText(dag) : "Schema") + " · M0068M";
    el.innerHTML = dag === "hela" ? vyHela() : vyDag(dag && /^\d{4}-\d\d-\d\d$/.test(dag) && dag >= forstaDag && dag <= SCHEMA.tentadatum ? dag : null);
  }
  window.Schema = { SCHEMA, kontext, hemLage };
  window.Vyer = window.Vyer || {};
  window.Vyer.schema = { rita };
})();
