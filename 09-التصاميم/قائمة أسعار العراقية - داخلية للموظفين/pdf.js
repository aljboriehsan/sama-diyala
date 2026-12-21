// Landscape A4 PDF of the internal sheet (vector text). node pdf.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1123, height: 794 } });
  await p.goto('file://' + path.join(__dirname, 'قائمة داخلية.html'));
  await p.waitForSelector('body[data-ready="1"]'); await p.waitForTimeout(200);
  await p.pdf({ path: path.join(__dirname, 'قائمة داخلية.pdf'), format: 'A4', landscape: true, printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await b.close(); console.log('ok pdf');
})();
