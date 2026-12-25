// node layer.js <outdir> <seconds>: transparent PNG per distinct state + list.txt for ffmpeg concat (30 fps)
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [out,dur]=process.argv.slice(2);fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.join(__dirname,'layer.html'));await p.evaluate(async()=>{await document.fonts.load('100px Noori','ا');await document.images[0].decode()});
let last=null,runs=[];for(let i=0;i<Math.round(dur*30);i++){const k=await p.evaluate(t=>seek(t),i/30+.001);if(k!==last){const f=`${String(i).padStart(5,'0')}.png`;await p.screenshot({path:path.join(out,f),omitBackground:true});runs.push([f,0]);last=k}runs[runs.length-1][1]++}
fs.writeFileSync(path.join(out,'list.txt'),runs.map(r=>`file '${r[0]}'\nduration ${(r[1]/30).toFixed(6)}`).join('\n')+`\nfile '${runs[runs.length-1][0]}'\n`);console.log(runs.length+' states');await b.close()})();
