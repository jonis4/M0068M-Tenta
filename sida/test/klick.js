// Styr headless Edge via DevTools-protokollet: öppnar sidan, kör steg (JS i sidan, tangenter),
// tar skärmbilder och samlar konsolfel. Inget att installera (Node 24 har WebSocket).
//
//   node sida/test/klick.js <steg.json> <utmapp>
//
// steg.json: [{ "hash": "#/uppgift/…", "bredd": 1100, "hojd": 900, "js": "…", "tangent": "l", "bild": "namn", "vanta": 300, "helsida": true }]
// Varje steg kan ha hash (navigera), js (köra i sidan, resultatet skrivs ut), tangent, bild (PNG i utmappen).
"use strict";
const { spawn } = require("child_process");
const fs = require("fs"), path = require("path"), os = require("os");

const EDGE = "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const [stegFil, ut] = process.argv.slice(2);
const steg = JSON.parse(fs.readFileSync(stegFil, "utf8"));
fs.mkdirSync(ut, { recursive: true });
// KLICK_URL: testa en annan adress, t.ex. docs/ via http (bygg_webb.py).
const URL_ = process.env.KLICK_URL || "file:///" + path.resolve(__dirname, "..", "index.html").replace(/\\/g, "/").replace(/ /g, "%20");
const PORT = 9300 + Math.floor(Math.random() * 500);
const profil = fs.mkdtempSync(path.join(os.tmpdir(), "tentasida-cdp-"));
const vanta = (ms) => new Promise((r) => setTimeout(r, ms));

(async () => {
  const edge = spawn(EDGE, ["--headless=new", "--disable-gpu", "--remote-debugging-port=" + PORT, "--user-data-dir=" + profil, "--no-first-run", "about:blank"], { stdio: "ignore" });
  let mal = null;
  for (let i = 0; i < 50 && !mal; i++) {
    await vanta(200);
    try { mal = (await (await fetch("http://127.0.0.1:" + PORT + "/json")).json()).find((t) => t.type === "page"); } catch (e) { /* startar */ }
  }
  if (!mal) { console.log("Edge startade inte"); edge.kill(); process.exit(2); }
  const ws = new WebSocket(mal.webSocketDebuggerUrl);
  await new Promise((r) => ws.addEventListener("open", r));
  let id = 0; const svar = new Map(); const fel = [];
  ws.addEventListener("message", (m) => {
    const d = JSON.parse(m.data);
    if (d.id && svar.has(d.id)) { svar.get(d.id)(d); svar.delete(d.id); }
    if (d.method === "Runtime.exceptionThrown") fel.push("Undantag: " + (d.params.exceptionDetails.exception || {}).description);
    if (d.method === "Runtime.consoleAPICalled" && ["error", "warning", "log"].includes(d.params.type)) fel.push("console." + d.params.type + ": " + d.params.args.map((a) => a.value ?? a.description).join(" "));
    if (d.method === "Log.entryAdded" && d.params.entry.level === "error" && !/chrome-extension:/.test(d.params.entry.url || "")) fel.push("Logg: " + d.params.entry.text + " " + (d.params.entry.url || ""));
  });
  const cdp = (method, params = {}) => new Promise((r) => { const n = ++id; svar.set(n, r); ws.send(JSON.stringify({ id: n, method, params })); });
  await cdp("Runtime.enable"); await cdp("Log.enable"); await cdp("Page.enable");
  // Hjälprutan som visas första gången stängs av i testerna (testen av själva rutan slår på den igen).
  await cdp("Page.addScriptToEvaluateOnNewDocument", { source: "window.INGEN_HJALP = !/[?&]hjalptest/.test(location.search);" });
  await cdp("Page.navigate", { url: URL_ });
  await vanta(1200);

  for (const s of steg) {
    if (s.bredd) await cdp("Emulation.setDeviceMetricsOverride", { width: s.bredd, height: s.hojd || 900, deviceScaleFactor: 1, mobile: s.bredd < 500 });
    if (s.hash) { await cdp("Runtime.evaluate", { expression: "location.hash = " + JSON.stringify(s.hash) }); await vanta(s.vanta || 500); }
    if (s.js) {
      const r = await cdp("Runtime.evaluate", { expression: s.js, returnByValue: true, awaitPromise: true });
      const v = r.result && r.result.result;
      console.log("js> " + (r.result.exceptionDetails ? "UNDANTAG " + r.result.exceptionDetails.exception.description : JSON.stringify(v && v.value)));
      await vanta(s.vanta || 300);
    }
    if (s.tangent) {
      for (const typ of ["keyDown", "keyUp"]) await cdp("Input.dispatchKeyEvent", { type: typ, key: s.tangent, text: typ === "keyDown" && s.tangent.length === 1 ? s.tangent : undefined, windowsVirtualKeyCode: s.kod || 0 });
      await vanta(s.vanta || 400);
    }
    if (s.bild) {
      let clip;
      if (s.helsida) {
        const m = await cdp("Page.getLayoutMetrics");
        const c = m.result.cssContentSize || m.result.contentSize;
        clip = { x: 0, y: 0, width: s.bredd || 1100, height: Math.min(c.height, 8000), scale: 1 };
      }
      const b = await cdp("Page.captureScreenshot", Object.assign({ format: "png" }, clip ? { clip, captureBeyondViewport: true } : {}));
      fs.writeFileSync(path.join(ut, s.bild + ".png"), Buffer.from(b.result.data, "base64"));
      console.log("bild> " + s.bild + ".png");
    }
  }
  console.log(fel.length ? "KONSOL:\n  " + fel.join("\n  ") : "Konsol: inga fel");
  ws.close(); edge.kill();
  setTimeout(() => { try { fs.rmSync(profil, { recursive: true, force: true }); } catch (e) { /* låst */ } process.exit(fel.length ? 1 : 0); }, 500);
})();
