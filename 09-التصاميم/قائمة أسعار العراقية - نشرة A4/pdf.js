// A4 PDF of the flyer (vector text). node pdf.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
  await p.goto('file://' + path.join(__dirname, 'نشرة A4.html'));
  await p.waitForSelector('body[data-ready="1"]'); await p.waitForTimeout(200);
  await p.pdf({ path: path.join(__dirname, 'نشرة A4.pdf'), format: 'A4', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await b.close(); console.log('ok pdf');
})();
