// node shoot.js stills <outdir> t1 t2 ...   |   node shoot.js video <outdir> <dur> <workers> <scale>
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [mode,out,...a]=process.argv.slice(2);fs.mkdirSync(out,{recursive:true});
const clips={};const cd=path.join(__dirname,'clips');if(fs.existsSync(cd))for(const d of fs.readdirSync(cd))clips[d]={n:fs.readdirSync(path.join(cd,d)).length};
const W=mode=='video'?+a[1]:1,sc=mode=='video'?+a[2]:1;
const jobs=mode=='video'?Array.from({length:Math.round(a[0]*30)},(_,i)=>[i/30,String(i).padStart(5,'0')]):a.map(t=>[+t,t]);
await Promise.all(Array.from({length:W},async(_,w)=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:sc});
await p.addInitScript(c=>window.CLIPS=c,clips);await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>document.fonts.ready);
for(let i=w;i<jobs.length;i+=W){await p.evaluate(t=>seek(t),jobs[i][0]);await p.screenshot({path:path.join(out,jobs[i][1]+'.jpg'),type:'jpeg',quality:97})}await b.close()}))})();
