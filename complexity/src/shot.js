// node shot.js <page.html> <out.png> [width] [light|dark] [selector to scroll to] [1 = open all solutions]
const { chromium } = require("playwright");
(async () => {
  const [page, out, w = "1280", theme = "light", sel = "", openSol = ""] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: 900 }, deviceScaleFactor: 1 });
  await p.addInitScript(t => localStorage.setItem("tc-theme", t), theme);
  await p.goto("file://" + require("path").resolve(__dirname, "..", page));
  await p.addStyleTag({ content: "html{scroll-behavior:auto!important}" });
  if (openSol) await p.evaluate(() => document.querySelectorAll("details.sol").forEach(d => d.open = true));
  if (sel) await p.evaluate(s => { const e = document.querySelector(s); if (e) { e.scrollIntoView(); window.scrollBy(0, -64); } }, sel);
  await p.waitForTimeout(300);
  await p.screenshot({ path: out });
  await b.close();
})();
