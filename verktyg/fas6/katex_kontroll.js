// Fas 6, steg 7: renderar all text i databasen med M0067M-sidans text.js och KaTeX 0.16.11.
//
// Läser (ändrar aldrig) C:/Users/jonat/Documents/tentor/sida/vendor/katex/katex.min.js och js/text.js.
// Går igenom alla strängfält vars nyckel slutar på "_md" i databas/ (uppgifter, tillfällen, relationer,
// taxonomi). För varje fält:
//   - varje formel som KaTeX inte kan rendera (throwOnError: true, samma inställningar som sidan)
//   - "$" som blir kvar när matten plockats ut på sidans sätt (ensamt dollartecken, visas som text)
//   - "**" som blir kvar efter sidans fetstilsregel (ensam fetstilsmarkör, visas som text)
// Skriver verktyg/fas6/ut/katex.txt. Felkod 0 även vid fynd: fynden listas och tas upp i rapporten.
//
// Kör:  node verktyg/fas6/katex_kontroll.js
//       node verktyg/fas6/katex_kontroll.js <export.json>   (build.py: kontrollerar exporten; ett fält med en
//       <fält>_visning_md bredvid sig hoppas över, eftersom sidan visar visningsfältet; skriver ingen fil)
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROT = path.resolve(__dirname, "..", "..");
const SIDA = "C:/Users/jonat/Documents/tentor/sida";
global.window = global;
global.katex = require(path.join(SIDA, "vendor/katex/katex.min.js"));
vm.runInThisContext(fs.readFileSync(path.join(SIDA, "js/text.js"), "utf8"));
const F = window.Format;

const EXPORT = process.argv[2] || null;
const filer = [];
if (!EXPORT) for (const mapp of ["uppgifter", "tillfallen"]) {
  for (const f of fs.readdirSync(path.join(ROT, "databas", mapp)).sort()) filer.push(path.join("databas", mapp, f));
}
if (!EXPORT) for (const mapp of ["relationer", "taxonomi"]) {
  for (const f of fs.readdirSync(path.join(ROT, "databas", mapp)).sort()) if (f.endsWith(".json")) filer.push(path.join("databas", mapp, f));
}

const fynd = [];
let nFalt = 0, nFormler = 0;

function kontrollera(text, kalla) {
  nFalt++;
  const fore = F.fel.length;
  // samma uttagning som text.js, för att räkna formler och hitta det som blir kvar
  let rest = text.replace(/\$\$([\s\S]+?)\$\$/g, () => { nFormler++; return " "; })
                 .replace(/\$([^$\n]+?)\$/g, () => { nFormler++; return " "; });
  F.formatera(text, null, kalla);
  for (const e of F.fel.slice(fore)) fynd.push({ kalla, slag: "KaTeX", tex: e.tex, fel: e.fel.split("\n")[0] });
  if (rest.includes("$")) {
    const i = rest.indexOf("$");
    fynd.push({ kalla, slag: "ensamt $", tex: rest.slice(Math.max(0, i - 40), i + 40).replace(/\n/g, "⏎") });
  }
  const fet = rest.replace(/\*\*(.+?)\*\*/g, " ");
  if (fet.includes("**")) {
    const i = fet.indexOf("**");
    fynd.push({ kalla, slag: "ensamt **", tex: fet.slice(Math.max(0, i - 40), i + 40).replace(/\n/g, "⏎") });
  }
}

function ga(obj, fil, vag) {
  if (Array.isArray(obj)) obj.forEach((v, i) => ga(v, fil, `${vag}[${i}]`));
  else if (obj && typeof obj === "object") {
    for (const [k, v] of Object.entries(obj)) {
      const ny = vag ? `${vag}.${k}` : k;
      if (typeof v === "string" && k.endsWith("_md")) {
        if (EXPORT && !k.endsWith("_visning_md") && (k.slice(0, -3) + "_visning_md") in obj) continue;
        kontrollera(v, `${fil}:${ny}`);
      }
      else ga(v, fil, ny);
    }
  }
}

if (EXPORT) { filer.push(EXPORT); ga(JSON.parse(fs.readFileSync(EXPORT, "utf8")), "export", ""); }
else for (const f of filer) ga(JSON.parse(fs.readFileSync(path.join(ROT, f), "utf8")), f.replace(/\\/g, "/"), "");

const rader = fynd.map((x) => `${x.slag}\t${x.kalla}\t${x.tex}${x.fel ? "\t" + x.fel : ""}`);
const per = {};
for (const x of fynd) per[x.slag] = (per[x.slag] || 0) + 1;
const sammanf = `${filer.length} filer, ${nFalt} textfält, ${nFormler} formler. Fynd: ${fynd.length} ${JSON.stringify(per)}.`;
if (!EXPORT) fs.writeFileSync(path.join(ROT, "verktyg/fas6/ut/katex.txt"), rader.concat(["", sammanf]).join("\n") + "\n", "utf8");
console.log(rader.join("\n"));
console.log(sammanf);
