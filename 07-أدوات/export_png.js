// Export HTML pages to PNG at ×2 (1080×1350 → 2160×2700).
// node 07-أدوات/export_png.js <page.html> [more.html ...]   (PNG written next to each page)
// Optional env: W, H (CSS size, default 1080×1350), SCALE (default 2).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const W = +(process.env.W || 1080), H = +(process.env.H || 1350), S = +(process.env.SCALE || 2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: S });
  for (const f of process.argv.slice(2)) {
    const abs = path.resolve(f);
    await page.goto('file://' + abs);
    await page.waitForSelector('body[data-ready="1"]', { timeout: 20000 });
    await page.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))));
    await page.waitForTimeout(150);
    const out = abs.replace(/\.html$/, '.png');
    await page.screenshot({ path: out });
    console.log('ok', path.basename(out));
  }
  await browser.close();
})();
