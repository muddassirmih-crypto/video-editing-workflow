const {chromium}=require('playwright');const path=require('path');
const F=path.resolve('../../../fonts');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});
const css=`@font-face{font-family:Pop;src:url('file://${F}/Subtitle Fonts/Poppins-900.ttf')}html,body{margin:0;background:transparent}
.l{position:absolute;left:125px;top:635px;display:flex;align-items:center;gap:14px;background:#000000b0;border:2px solid #ffffff55;border-radius:40px;padding:10px 26px 10px 20px;font:900 34px Pop;color:#fff;letter-spacing:3px}
.d{width:22px;height:22px;border-radius:50%;background:#ff2a3d;box-shadow:0 0 12px #ff2a3d}`;
for(const [n,dot] of [['on','#ff2a3d'],['off','#5a0d14']]){
require('fs').writeFileSync(path.resolve('work/teaser/l.html'),`<meta charset=utf-8><style>${css}</style><div class=l><span class=d style="background:${dot}"></span>HIGHLIGHTS</div>`);await p.goto('file://'+path.resolve('work/teaser/l.html'));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:`work/teaser/label_${n}.png`,omitBackground:true});}
await b.close();})();
