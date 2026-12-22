// Urdu graphics for power-vimix-2 (Noori Nastaleeq). Run from the repo root: node "<this file>"
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const root=process.cwd(),out=path.join(root,'Video Edits/Raw/power-vimix-2');
const font=fs.readFileSync(path.join(root,'fonts/Urdu Fonts/JameelNooriNastaleeq-400.ttf')).toString('base64');
const anton=fs.readFileSync(require('child_process').execSync('find fonts -name "Anton*.ttf" | head -1').toString().trim()).toString('base64');
const tick='<svg viewBox="0 0 24 24" width="44" height="44" style="flex:none"><circle cx="12" cy="12" r="12" fill="#1E3FA0"/><path d="M6.5 12.5l3.6 3.6 7.4-8" fill="none" stroke="#FFD400" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const chip=(t,w=400)=>`<div class="chip" style="width:${w}px">${tick}<span>${t}</span></div>`;
const plate=(t,bg,fg,s)=>`<div class="plate" style="background:${bg};color:${fg};font-size:${s}px">${t}</div>`;
const title=(h,s)=>`<div class="title" style="font-size:${s}px">${h}</div>`;
const items={
 'g-name':title('پاور <b>وی مکس</b>',150),
 'g-vit':chip('وٹامنز'),'g-min':chip('منرلز'),'g-yeast':chip('ییسٹ'),'g-bio':chip('بایوٹن'),'g-tox':chip('ٹاکسن بائنڈر',820),
 'g-all':plate('سب ایک ہی پاؤڈر میں!','#E3121B','#fff',84),
 'g-van':plate('اوپر سے ونیلا فلیور','#FFF1C9','#1a1200',84),
 'g-feed1':title('دانہ ڈالتے ہی',118),'g-feed2':title('<b>لپک کے</b> کھاتے ہیں!',142),
 'g-farm':title('سلمان <b>گوٹ فارم</b>',146),
 'g-cta':plate('اپنے بکروں کو بھی دیں!','#FFD400','#111',96),
 'g-kg':'<div class="kg"><i>5</i><span>کلو</span></div>',
};
(async()=>{
 const b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:700},deviceScaleFactor:3});
 const css=`@font-face{font-family:N;src:url(data:font/ttf;base64,${font})}@font-face{font-family:A;src:url(data:font/ttf;base64,${anton})}
 body{margin:0;background:transparent}#x{display:inline-block;padding:36px;direction:rtl;font-family:N;word-spacing:.12em;white-space:nowrap}
 .title{color:#fff;line-height:1.45;-webkit-text-stroke:2px #fff;filter:drop-shadow(0 4px 3px rgba(0,0,0,.65)) drop-shadow(0 8px 20px rgba(0,0,0,.55))}
 .title b{color:#FFD400;-webkit-text-stroke:2px #FFD400;font-weight:400}
 .plate{line-height:1.3;padding:.12em .5em .08em;border-radius:.2em;box-shadow:0 8px 24px rgba(0,0,0,.35)}
 .chip{box-sizing:border-box;height:116px;background:#fff;color:#111;border-radius:22px;display:flex;align-items:center;justify-content:center;gap:22px;font-size:84px;line-height:1;box-shadow:0 8px 22px rgba(0,0,0,.3)}
 .chip span{padding-top:4px}
 .kg{width:230px;height:230px;border-radius:50%;background:#E3121B;border:9px solid #fff;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.4)}
 .kg i{font:400 118px/1 A}.kg span{font-size:58px;line-height:1.15}`;
 for(const [n,h] of Object.entries(items)){
  await p.setContent(`<style>${css}</style><div id=x>${h}</div>`);await p.evaluate(()=>document.fonts.ready);
  await p.locator('#x').screenshot({path:path.join(out,n+'.png'),omitBackground:true});
 }
 await p.setViewportSize({width:1080,height:1920});
 let r='';for(let i=0;i<20;i++){const a=i*18*Math.PI/180,c=(i*18+9)*Math.PI/180,L=2200;r+=`<path d="M540 800L${540+L*Math.cos(a)} ${800+L*Math.sin(a)}L${540+L*Math.cos(c)} ${800+L*Math.sin(c)}Z"/>`}
 await p.setContent(`<style>body{margin:0;background:radial-gradient(circle at 50% 42%,#2B55CC,#1E3FA0 45%,#0E2466)}</style><svg width=1080 height=1920 style="display:block"><g fill="#fff" opacity=".07">${r}</g></svg>`);
 await p.screenshot({path:path.join(out,'g-endbg.png')});
 await b.close();
})();
