// node shot2.js <page.html> <outprefix> [th] [dark] [w=1280] sel1 sel2 ... : viewport shots with the selector at the top ("top" = page top)
const { chromium } = require('playwright');
(async () => {
  const [page_, out, ...opts] = process.argv.slice(2);
  const w = +(opts.find(o => o.startsWith('w=')) || 'w=1280').slice(2);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: w, height: 860 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.addInitScript(o => { localStorage.setItem('alg-lang', o.includes('th') ? 'th' : 'en'); localStorage.setItem('alg-theme', o.includes('dark') ? 'dark' : 'light'); }, opts);
  await p.goto('file://' + require('path').resolve('out/algorithms/' + page_)); await p.waitForTimeout(300); await p.addStyleTag({ content: 'html{scroll-behavior:auto!important}' });
  let i = 0;
  for (const s of opts.filter(o => !['th', 'dark'].includes(o) && !o.startsWith('w='))) {
    if (s === 'top') await p.evaluate(() => window.scrollTo(0, 0));
    else await p.evaluate(s => { const e = [...document.querySelectorAll(s)].find(e => e.offsetParent); window.scrollTo(0, e.getBoundingClientRect().top + scrollY - 60); }, s);
    await p.waitForTimeout(100); await p.screenshot({ path: `${out}${i++}.png` });
  }
  console.log(errs.length ? 'ERRORS: ' + errs.join(' | ') : 'no errors'); await b.close();
})();
