// Draws an animated page (window.draw(t)) to transparent PNG frames; see tools/mograph.py.
const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");
const { chromium } = require("playwright");

(async () => {
  const job = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
  const faces = job.fonts.map((f) =>
    `@font-face{font-family:"${f.family}";src:url("${pathToFileURL(f.path)}");font-weight:${f.weight};font-style:${f.style};}`).join("\n");
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>${faces}
    html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}</style>
    <script>window.ASSET=(n)=>${JSON.stringify(pathToFileURL(job.raw).href)}+"/"+encodeURIComponent(n);</script>
    </head><body>${fs.readFileSync(job.page, "utf8")}</body></html>`;
  const file = path.join(job.out, "page.html");
  fs.writeFileSync(file, html);
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  let next = 0;
  const worker = async () => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: job.scale });
    let err = null;
    page.on("pageerror", (e) => { err = e; });
    await page.goto(pathToFileURL(file).href, { waitUntil: "load" });
    await page.evaluate(() => window.draw(0));
    await page.evaluate(() => Promise.all([...document.fonts].map((f) => f.load().catch(() => 0))));
    while (next < job.times.length) {
      const i = next++;
      await page.evaluate(async (t) => {
        window.draw(t);
        await Promise.all([...document.images].map((im) => im.decode().catch(() => 0)));
      }, job.times[i]);
      if (err) throw err;
      await page.screenshot({ path: path.join(job.out, String(i).padStart(5, "0") + ".png"), omitBackground: true });
    }
  };
  await Promise.all(Array.from({ length: job.workers }, worker));
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
