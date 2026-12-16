// huzaifa-grapewater: renders the static plates and the animated graphics layer (transparent PNG frames).
// usage: node build.js <scale 1|2> <outdir> [onlyFrame t]
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '../../../..');
const RAW = path.join(ROOT, 'Video Edits/Raw/huzaifa-grapewater');
const FONTS = path.join(ROOT, 'fonts');
const SCALE = +process.argv[2] || 1;
const OUT = path.resolve(process.argv[3]);
const ONLY = process.argv[4] !== undefined ? +process.argv[4] : null;
const FPS = 30, DUR = 21.6;
const WIN = {x: 90, y: 600, w: 900, h: 1100, r: 48};
const PURPLE = '#3b23a8', YEL = '#ffd400', GREEN = '#14a24a';
fs.mkdirSync(OUT, {recursive: true});

const font = `
@font-face{font-family:Noori;src:url('file://${FONTS}/Urdu Fonts/JameelNooriNastaleeq-400.ttf')}
@font-face{font-family:Aslam;src:url('file://${FONTS}/Urdu Fonts/Aslam-400.ttf')}
@font-face{font-family:Pop;src:url('file://${FONTS}/Subtitle Fonts/Poppins-900.ttf')}
html,body{margin:0;overflow:hidden;background:transparent}
body{width:1080px;height:1920px;position:relative;direction:rtl;font-family:Aslam}`;

// ---------- static plates ----------
const plates = {
  bg: `<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 30%,#5a3ee0 0%,#33208f 45%,#140a40 100%)"></div>
  <div style="position:absolute;inset:0;background-image:radial-gradient(#ffffff22 2px,transparent 2.6px);background-size:36px 36px;-webkit-mask:linear-gradient(#000,#0000 60%)"></div>
  <div style="position:absolute;left:120px;right:120px;top:1650px;height:260px;background:#b9f23a40;filter:blur(90px)"></div>
  <div style="position:absolute;left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;border-radius:${WIN.r}px;box-shadow:0 50px 90px #000a,0 0 0 16px #ffffff1c;background:#000"></div>`,
  mask: `<div style="position:absolute;inset:0;background:#000"></div><div style="position:absolute;left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;border-radius:${WIN.r}px;background:#fff"></div>`,
  // window-sized plates (900x1100) drawn at the window position, cropped later
  sun: `<div style="position:absolute;left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;overflow:hidden;background:repeating-conic-gradient(from 0deg at 50% 58%,#4a2fc4 0 7.5deg,#35209a 7.5deg 15deg)">
    <div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 58%,#8f78ff88,#0000 60%)"></div>
    <img src="file://${RAW}/gripe-render.png" style="position:absolute;left:190px;top:250px;width:520px;filter:drop-shadow(0 40px 40px #0009)">
  </div>`,
  dark: `<div style="position:absolute;left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;background:radial-gradient(ellipse at 50% 30%,#3c1a24,#120709)"></div>`,
};

// ---------- graphics timeline ----------
function ext(c, n){let s=[];for(let i=1;i<=n;i++)s.push(`0 ${i*2}px 0 ${c}`);return s.join(',')}
const css = `${font}
.el{position:absolute;opacity:0;will-change:transform}
.row{left:0;right:0;display:flex;justify-content:center}
.wp{background:#fff;color:#151515;font-family:Noori;font-size:76px;border-radius:22px;padding:4px 36px 22px;line-height:1.5;box-shadow:0 10px 24px #0006}
.pp{background:linear-gradient(#6d43ea,#4422b8);color:#fff;font-size:116px;border-radius:24px;padding:4px 40px 22px;line-height:1.35;box-shadow:0 16px 34px #0008,inset 0 -7px 0 #2d1580}
.pp b,.big b{font-weight:normal;color:${YEL}}
.sm{font-family:Noori;font-size:84px;color:#fff;text-shadow:3px 3px 0 #2d1a7a,0 6px 16px #000b;line-height:1.5;white-space:nowrap}
.big{font-size:118px;color:#fff;white-space:nowrap;line-height:1.25;-webkit-text-stroke:5px ${PURPLE};paint-order:stroke fill;text-shadow:${ext(PURPLE,8)},0 24px 26px #000a}
.yp{background:${YEL};color:#111;font-size:76px;border-radius:20px;padding:2px 34px 16px;line-height:1.4;box-shadow:0 10px 22px #0007;white-space:nowrap}
.ok{display:flex;align-items:center;gap:22px;background:#fff;border-radius:24px;padding:4px 32px 18px 32px;font-size:74px;color:#111;box-shadow:0 12px 26px #0008;line-height:1.4;white-space:nowrap}
.ok b{font-weight:normal;color:${GREEN}}
.tick{width:66px;height:66px;border-radius:50%;background:${GREEN};color:#fff;font:900 42px Pop;display:flex;align-items:center;justify-content:center;margin-top:14px;flex:none}
.chip{width:720px;border:4px solid #d42a3d;background:#2a0d12e6;border-radius:28px;display:flex;align-items:center;justify-content:space-between;padding:10px 40px 26px;box-sizing:border-box;color:#fff;font-size:96px;line-height:1.35}
.x{width:84px;height:84px;border-radius:50%;background:#e0182d;color:#fff;font:900 56px Pop;display:flex;align-items:center;justify-content:center;flex:none;margin-top:16px}
.ico{font-size:74px;margin-top:14px}
.door{background:${GREEN};color:#fff;font-size:110px;border-radius:24px;padding:2px 44px 20px;line-height:1.35;box-shadow:0 14px 30px #0008,inset 0 -7px 0 #0b6b30}
.card{display:flex;align-items:center;gap:26px;background:#fff;border-radius:28px;border-right:14px solid ${YEL};padding:8px 40px 20px;box-shadow:0 14px 30px #0008}
.card .nm{font-size:100px;color:#4422b8;line-height:1.3;white-space:nowrap}
.card .sub{font-family:Noori;font-size:48px;color:#444;line-height:1.3;white-space:nowrap}
.can{width:150px;filter:drop-shadow(0 12px 16px #0008)}
.frame{left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;border-radius:${WIN.r}px;box-shadow:inset 0 0 0 5px #ffffffd8;opacity:1}
.vig{left:${WIN.x}px;top:${WIN.y}px;width:${WIN.w}px;height:${WIN.h}px;border-radius:${WIN.r}px;background:linear-gradient(#0000 55%,#0008);opacity:1}
`;
// each element: [in, out, top, html, anim, punches]
const T = 'style="top:%px"';
const E = [];
const add = (tin, tout, top, html, opt={}) => E.push({tin, tout, top, html, ...opt});
const cans = [0,1,2,3].map(i=>`<img class=can src="file://${RAW}/gripe-render.png">`);
// 1 hook (fully visible on frame 1)
add(0, 4.24, 215, `<div class=wp>ونڈے کے سوا کچھ نہیں،</div>`, {anim:'none'});
add(0, 4.24, 345, `<div class=pp style="transform:rotate(-2deg)">پر گرائپ واٹر <b>ضرور!</b></div>`, {anim:'none', punch:[2.16, 3.22]});
// 2 Huzaifa bhai
add(4.24, 6.96, 235, `<div class=sm>چھت پر بکروں کے بڑے شوقین</div>`);
add(5.80, 6.96, 370, `<div class=card><div><div class=nm>حذیفہ بھائی</div></div><span style="font-size:80px">🐐</span></div>`);
// 3 aaj phir
add(6.96, 8.58, 225, `<div class=yp>🔁 آج پھر</div>`);
add(7.30, 8.58, 360, `<div class=big>گرائپ واٹر جا رہا ہے</div>`);
// 4 kitne can
add(8.58, 10.38, 225, `<div class=sm>نہ جانے اب تک</div>`);
add(9.14, 10.38, 355, `<div class=big>کتنے <b>کین</b> لے چکے!</div>`, {punch:[9.44]});
[9.44, 9.62, 9.80, 9.98].forEach((t,i)=> E.push({tin:t, tout:10.38, top:1420, left: 130 + i*215, html:cans[i], abs:true}));
// 5 cheez hi aisi
add(10.38, 11.82, 300, `<div class=big style="font-size:108px">چیز ہی <b>ایسی</b> ہے بھائی!</div>`, {punch:[11.16]});
// 6 subah nihar munh
add(11.82, 16.46, 250, `<div class=yp>☀️ صبح نہار منہ پلاؤ</div>`);
add(12.94, 16.46, 1110, `<div class=ok><span class=tick>✓</span><span>جانور <b>فریش</b> فیل کرے</span></div>`);
add(15.36, 16.46, 1250, `<div class=ok><span class=tick>✓</span><span><b>ہاضمہ</b> بہتر ہو</span></div>`);
// 7 shikayat door
add(16.46, 18.94, 760, `<div class=chip><span class=ico>💨</span><span>گیس</span><span class=x>✕</span></div>`);
add(17.02, 18.94, 935, `<div class=chip><span class=ico>🎈</span><span>اپھارہ</span><span class=x>✕</span></div>`);
add(17.78, 18.94, 1110, `<div class=chip><span class=ico>🤢</span><span>بدہضمی</span><span class=x>✕</span></div>`);
add(18.18, 18.94, 300, `<div class=door>شکایت دور ✓</div>`, {punch:[18.48]});
// 8 ending
add(18.94, DUR, 235, `<div class=sm>مناسب پیسوں میں</div>`);
add(20.06, DUR, 365, `<div class=big><b>زبردست</b> چیز ہے!</div>`, {punch:[20.5]});

function page(){
  let h = `<meta charset=utf-8><style>${css}</style><div class="el vig"></div>`;
  E.forEach((e,i)=>{
    const pos = e.abs ? `left:${e.left}px;top:${e.top}px` : `left:0;right:0;top:${e.top}px;display:flex;justify-content:center`;
    h += `<div class=el id=e${i} style="${pos}">${e.html}</div>`;
  });
  h += `<div class="el frame"></div>`;
  h += `<script>const E=${JSON.stringify(E.map(e=>({tin:e.tin,tout:e.tout,anim:e.anim||'pop',punch:e.punch||[]})))};
  const back=p=>{const c=1.9;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
  window.setT=t=>{E.forEach((e,i)=>{const d=document.getElementById('e'+i);
    if(t<e.tin||t>=e.tout){d.style.opacity=0;return}
    let p=Math.min(1,(t-e.tin)/0.30), s=1, o=1, y=0;
    if(e.anim==='pop'){s=0.55+0.45*back(p);o=Math.min(1,p*3);y=(1-Math.min(1,p*1.4))*30}
    const q=(e.tout-t); if(q<0.12 && e.tout<${DUR-0.01}){o*=q/0.12;s*=0.92+0.08*q/0.12}
    e.punch.forEach(pt=>{const k=(t-pt)/0.22;if(k>=0&&k<=1)s*=1+0.10*Math.sin(Math.PI*k)});
    d.style.opacity=o;d.style.transform='translateY('+y+'px) scale('+s+')';
  })};</script>`;
  return h;
}

(async()=>{
  const b = await chromium.launch();
  const p = await b.newPage({viewport:{width:1080,height:1920}, deviceScaleFactor:SCALE});
  {
    for (const k in plates) {
      const f = path.join(OUT, `plate_${k}.html`);
      fs.writeFileSync(f, `<meta charset=utf-8><style>${font}</style>${plates[k]}`);
      await p.goto('file://'+f); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(300);
      await p.screenshot({path: path.join(OUT, `${k}.png`)});
    }
  }
  const f = path.join(OUT, 'overlay.html');
  fs.writeFileSync(f, page());
  await p.goto('file://'+f); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
  fs.mkdirSync(path.join(OUT,'ov'), {recursive:true});
  const N = Math.round(DUR*FPS);
  const list = ONLY!==null ? [Math.round(ONLY*FPS)] : [...Array(N).keys()];
  for (const n of list) {
    await p.evaluate(t=>setT(t), n/FPS);
    await p.screenshot({path: path.join(OUT,'ov',`f${String(n).padStart(4,'0')}.png`), omitBackground:true});
  }
  await b.close();
})();
