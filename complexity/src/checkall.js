// node checkall.js : opens every page, fails on console errors, KaTeX errors, broken
// internal links, horizontal overflow on a phone, or a solutions button that does nothing.
const { chromium } = require("playwright");
const fs = require("fs"), path = require("path");
(async () => {
  const dir = path.resolve(__dirname, "..");
  const pages = fs.readdirSync(dir).filter(f => f.endsWith(".html"));
  const b = await chromium.launch();
  let bad = 0;
  for (const width of [1280, 390]) {
    const p = await b.newPage({ viewport: { width, height: 800 } });
    const errs = [];
    p.on("console", m => { if (m.type() === "error") errs.push(m.text()); });
    p.on("pageerror", e => errs.push(String(e)));
    for (const f of pages) {
      errs.length = 0;
      await p.goto("file://" + path.join(dir, f));
      const r = await p.evaluate(() => {
        const out = { katexErr: document.querySelectorAll(".katex-error").length, overflow: 0, links: [] };
        // page itself must not scroll sideways (wide tables/formulas scroll inside their own box)
        out.overflow = document.documentElement.scrollWidth - document.documentElement.clientWidth;
        document.querySelectorAll("a[href]").forEach(a => {
          const h = a.getAttribute("href");
          if (/^(https?:|mailto:)/.test(h)) return;
          out.links.push(h);
        });
        const sols = document.querySelectorAll("details.sol");
        const btn = document.getElementById("solBtn");
        if (sols.length) { btn.click(); out.opened = Array.from(sols).every(d => d.open); btn.click(); out.closed = Array.from(sols).every(d => !d.open); }
        else out.opened = out.closed = true;
        return out;
      });
      const problems = [];
      if (errs.length) problems.push("console: " + errs.join(" | "));
      if (r.katexErr) problems.push(r.katexErr + " KaTeX errors");
      if (r.overflow > 2) problems.push("page overflows by " + r.overflow + "px");
      if (!r.opened || !r.closed) problems.push("solutions button broken");
      for (const h of r.links) {
        const [file, hash] = h.split("#");
        const target = file ? path.resolve(dir, file) : path.join(dir, f);
        const t = fs.existsSync(target) ? target : (fs.existsSync(target + ".md") ? target + ".md" : null);
        if (!t && !fs.existsSync(path.join(target, "index.html")) && !fs.existsSync(path.join(target, "README.md"))) problems.push("broken link " + h);
        else if (hash && t && t.endsWith(".html")) {
          const html = fs.readFileSync(t, "utf8");
          if (!html.includes('id="' + decodeURIComponent(hash) + '"')) problems.push("missing anchor " + h);
        }
      }
      if (problems.length) { bad++; console.log(width + " " + f + ": " + problems.join("; ")); }
    }
    await p.close();
  }
  await b.close();
  console.log(bad ? bad + " page checks failed" : "all " + pages.length + " pages ok at 1280 and 390 px");
  process.exit(bad ? 1 : 0);
})();
