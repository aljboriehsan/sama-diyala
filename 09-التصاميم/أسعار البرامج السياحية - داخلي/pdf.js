// A4 portrait PDF (vector text). node pdf.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.join(__dirname, 'أسعار البرامج السياحية.html'));
  await p.waitForSelector('body[data-ready="1"]'); await p.waitForTimeout(200);
  await p.pdf({ path: path.join(__dirname, 'أسعار البرامج السياحية.pdf'), format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close(); console.log('ok pdf');
})();
