// node capture.js <outdir> <fps> <duration> [scale] [--times t1,t2,...]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const [out, fps = '30', dur = '26', scale = '2'] = process.argv.slice(2);
  const ti = process.argv.indexOf('--times');
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: +scale });
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  const times = ti > 0 ? process.argv[ti + 1].split(',').map(Number)
    : Array.from({ length: Math.round(+dur * +fps) }, (_, i) => i / +fps);
  for (let i = 0; i < times.length; i++) {
    await page.evaluate(t => window.seek(t), times[i]);
    await page.screenshot({ path: path.join(out, `f${String(i).padStart(5, '0')}.jpg`), type: 'jpeg', quality: 95 });
    if (i % 100 === 0) console.log(i, '/', times.length);
  }
  await browser.close();
})();
