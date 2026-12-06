#!/usr/bin/env python3
"""Hepta Sef + Gripe Water for Asif bhai (New Karachi). HTML timeline window.setT(t), Playwright 2x -> 4K frames."""
import base64, sys
from pathlib import Path

D = Path(__file__).resolve().parent
FD = Path("/home/user/video-editing-workflow/fonts/Urdu Fonts")
SF = Path("/home/claude/vew/fonts/Subtitle Fonts")
DUR, FPS = 30.5, 30

def face(fam, path, w=400):
    return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{base64.b64encode(Path(path).read_bytes()).decode()});font-weight:{w}}}"

fonts = (face("Noori", FD / "JameelNooriNastaleeq-400.ttf") + face("Aslam", FD / "Aslam-400.ttf")
         + face("Mont", SF / "Montserrat-900.ttf", 900) + face("Mont", SF / "Montserrat-800.ttf", 800))

PUR, PURD, PURL, YEL = "#7B2D8E", "#3E1150", "#A64BBE", "#FFD21F"
BLUE, NAVY, SKY = "#1D4FA3", "#0B2A63", "#4FA8E8"
RED, GREEN, INK = "#D7232E", "#2E9B47", "#111827"
C = [4.92, 6.42, 9.96, 11.76, 15.16, 17.28, 19.72, 23.52, 26.34]

def seq(name, start):
    n = len(list((D / "seq" / name).glob("*.jpg")))
    return f'<img class="ft" data-seq="{D}/seq/{name}" data-start="{start}" data-n="{n}" src="file://{D}/seq/{name}/0001.jpg">'

def W(spec, times):
    return " ".join(f'<span class="w k{k}" data-in="{t:.2f}" data-a="blur">{tx}</span>' for (tx, k), t in zip(spec, times))

def card(inner, x, y, w, h, tin, tout, a="slideR", rot=0):
    return (f'<div class="card" data-in="{tin}" data-out="{tout}" data-a="{a}" data-rot="{rot}" '
            f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>')

def note(y, tin, tout, txt="Random photo for example", cls="note"):
    return f'<div class="{cls}" data-in="{tin}" data-out="{tout}" data-a="up" style="top:{y}px">{txt}</div>'

def bg(kind, tin, tout):
    return f'<div class="bg {kind}" data-in="{tin}" data-out="{tout}"></div>'

SUN = f'<svg viewBox="0 0 100 100" width="96" height="96"><circle cx="50" cy="56" r="22" fill="{YEL}"/><g stroke="{YEL}" stroke-width="7" stroke-linecap="round"><line x1="50" y1="10" x2="50" y2="22"/><line x1="14" y1="30" x2="23" y2="37"/><line x1="86" y1="30" x2="77" y2="37"/></g><rect x="0" y="78" width="100" height="22" fill="#fff"/></svg>'
PIN = f'<svg viewBox="0 0 60 80" width="46" height="60"><path d="M30 4C16 4 6 14 6 27c0 18 24 46 24 46s24-28 24-46C54 14 44 4 30 4z" fill="{RED}"/><circle cx="30" cy="27" r="9" fill="#fff"/></svg>'

body = f"""
{bg("light", -1, C[0])}{bg("purple", C[0], C[1])}{bg("light", C[1], C[2])}{bg("blue", C[2], C[4])}{bg("purple", C[4], C[6])}
{bg("light", C[6], C[7])}{bg("purple", C[7], C[8])}{bg("duo", C[8], 99)}
<div id="grid"></div>

<!-- S1 hook (frame 1 headline) -->
{card(f'<img class="kb" src="file://{D}/goats.jpg">', 150, 640, 780, 760, -1, C[0], "pop", -2)}
{note(1370, -1, C[0])}
<div class="row" data-in="-1" data-out="2.80" style="top:240px">{W([("جو","n"),("ونڈا","n"),("دیں،","n")],[-1,-1,-1])}</div>
<div class="plate red" data-in="-1" data-out="2.80" data-a="none" style="top:390px;font-size:132px">وہی جسم پر لگے!</div>
<div class="row" data-in="2.80" data-out="{C[0]}" style="top:240px">{W([("ہاضمے","n"),("کو","n"),("لے","n"),("کر","n")],[3.16,3.66,3.78,3.96])}</div>
<div class="plate ink" data-in="4.08" data-out="{C[0]}" data-a="pop" style="top:400px">پریشان؟</div>

<!-- S2 this video is for you -->
<div class="row wh big" data-in="{C[0]}" data-out="{C[1]}" style="top:640px">{W([("یہ","n"),("ویڈیو","n")],[C[0],5.24])}</div>
<div class="plate yel" data-in="5.74" data-out="{C[1]}" data-a="pop" style="top:860px;font-size:150px">آپ کے لیے!</div>

<!-- S3 Asif bhai, New Karachi -->
{card(seq("bike", C[1]), 140, 560, 800, 860, C[1], C[2], "slideL", -1.5)}
<div class="row" data-in="{C[1]}" data-out="{C[2]}" style="top:260px;font-size:84px;left:40px;right:40px">{W([("آصف","n"),("بھائی","n"),("کے","n"),("بکروں","a"),("کے","n"),("لیے","n")],[C[1],7.0,7.26,7.38,7.68,7.80])}</div>
<div class="loc" data-in="7.0" data-out="{C[2]}" data-a="pop" style="left:600px;top:1290px">{PIN}<span>نیو کراچی</span></div>

<!-- S4a morning: gripe water -->
{card(seq("cans", C[2]), 170, 600, 740, 800, C[2], C[3], "pop", 2)}
<div class="step" data-in="{C[2]}" data-out="{C[3]}" data-a="slideL" style="top:260px"><i style="background:{NAVY}">{SUN}</i><div><small>صبح</small><b>نہار منہ</b></div><em style="background:{SKY}">1</em></div>

<!-- S4b gripe helps -->
<img class="pack" src="file://{D}/gripe.png" data-in="{C[3]}" data-out="{C[4]}" data-a="slideR" style="left:80px;top:560px;height:720px">
<div class="pill blue" data-in="11.76" data-out="{C[4]}" data-a="slideL" style="top:600px;left:470px">گیس</div>
<div class="pill blue" data-in="12.56" data-out="{C[4]}" data-a="slideL" style="top:760px;left:470px">اپھارا</div>
<div class="pill blue" data-in="13.06" data-out="{C[4]}" data-a="slideL" style="top:920px;left:470px">بدہضمی</div>
<div class="row wh" data-in="14.58" data-out="{C[4]}" style="top:260px">{W([("میں","n"),("مددگار","g")],[14.58,14.66])}</div>

<!-- S5a evening: hepta sef -->
{card(seq("bh2", C[4]), 190, 620, 700, 800, C[4], C[5], "pop", -2)}
<div class="step" data-in="{C[4]}" data-out="{C[5]}" data-a="slideL" style="top:250px"><i class="ring" style="background:{PURD}"><svg viewBox="0 0 100 100" width="100" height="100"><circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="10"/><circle class="cd" cx="50" cy="50" r="40" fill="none" stroke="{YEL}" stroke-width="10" stroke-linecap="round" stroke-dasharray="251" stroke-dashoffset="251" transform="rotate(-90 50 50)" data-c0="{C[4]+0.3}" data-c1="16.9"/><text x="50" y="60" text-anchor="middle" font-family="Mont" font-weight="900" font-size="30" fill="#fff" class="cdn">30</text></svg></i><div><small>شام · ونڈے سے</small><b>آدھا گھنٹہ پہلے</b></div><em style="background:{PURL}">2</em></div>

<!-- S5b hepta pack + appetite -->
<div class="rings" data-t0="{C[5]}" data-c="{C[6]}" data-col="{YEL}" style="left:540px;top:900px"></div>
<img class="pack" src="file://{D}/hepta.png" data-in="{C[5]}" data-out="{C[6]}" data-a="rise" style="left:330px;top:480px;height:780px">
<div class="row en" data-in="{C[5]}" data-out="{C[6]}" style="top:250px"><span class="w" data-in="{C[5]:.2f}" data-a="blur">HEPTA</span> <span class="w yl" data-in="{C[5]+0.15:.2f}" data-a="blur">SEF</span></div>
<div class="plate yel" data-in="18.80" data-out="{C[6]}" data-a="pop" style="top:1290px">بھوک بہتر</div>

<!-- S6 feed -> digested -> body (real customer goats) -->
<div class="flow" data-in="{C[6]}" data-out="{C[7]}" style="top:250px">
  <span class="chip" data-in="20.14" data-a="pop">ونڈا</span><span class="arr" data-in="20.9" data-a="up">←</span>
  <span class="chip" data-in="21.42" data-a="pop">ہضم</span><span class="arr" data-in="22.1" data-a="up">←</span>
  <span class="chip hi" data-in="22.54" data-a="pop">جسم پر</span></div>
{card(seq("feroz", C[6]), 200, 470, 680, 920, C[6], C[7], "slideR", 1.5)}
{note(1360, C[6] + 0.3, C[7], "فیروز شاکر گوٹ فارم · ہیپٹا سیف استعمال کرتے ہیں", "credit")}

<!-- S7 same feed, only difference -->
<div class="row wh big" data-in="{C[7]}" data-out="{C[8]}" style="top:300px">{W([("ونڈا","n"),("وہی،","y")],[23.88,24.44])}</div>
<div class="row wh" data-in="24.72" data-out="{C[8]}" style="top:520px">{W([("فرق","n"),("صرف","n")],[24.72,25.12])}</div>
<div class="plate yel" data-in="25.40" data-out="{C[8]}" data-a="pop" style="top:700px">ہیپٹا سیف کا!</div>
<img class="pack" src="file://{D}/hepta.png" data-in="25.40" data-out="{C[8]}" data-a="rise" style="left:400px;top:900px;height:520px">

<!-- S8 end: both packs -->
<div class="rings" data-t0="{C[8]}" data-c="99" data-col="#fff" style="left:540px;top:820px"></div>
<img class="pack" src="file://{D}/gripe.png" data-in="{C[8]}" data-out="99" data-a="rise" style="left:560px;top:430px;height:720px">
<img class="pack" src="file://{D}/hepta.png" data-in="{C[8]+0.12}" data-out="99" data-a="rise" style="left:170px;top:420px;height:740px">
<div class="plate white" data-in="{C[8]}" data-out="99" data-a="pop" style="top:1170px"><b class="ck">✓</b> ہاضمہ بھی</div>
<div class="plate yel" data-in="27.82" data-out="99" data-a="pop" style="top:1310px"><b class="ck">✓</b> وزن بھی</div>

<div id="flash"></div><div id="vig"></div>
"""

css = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Noori;color:{INK};background:#EEE}}
.bg{{position:absolute;inset:0}}
.bg.light{{background:radial-gradient(ellipse 80% 60% at 50% 45%,#FFFFFF 0%,#F3F1F5 55%,#DCD6E0 100%)}}
.bg.purple{{background:radial-gradient(ellipse 80% 60% at 50% 45%,{PURL} 0%,{PUR} 45%,{PURD} 100%)}}
.bg.blue{{background:radial-gradient(ellipse 80% 60% at 50% 45%,#3577D6 0%,{BLUE} 45%,{NAVY} 100%)}}
.bg.duo{{background:radial-gradient(ellipse 60% 40% at 50% 45%,rgba(255,255,255,.25),transparent 70%),linear-gradient(115deg,{PURD} 0%,{PUR} 40%,{BLUE} 62%,{NAVY} 100%)}}
#grid{{position:absolute;inset:-90px;background-image:linear-gradient(rgba(128,128,128,.13) 2px,transparent 2px),linear-gradient(90deg,rgba(128,128,128,.13) 2px,transparent 2px);background-size:90px 90px}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 65% at 50% 48%,transparent 55%,rgba(0,0,0,.22) 100%)}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0}}
.row{{position:absolute;left:70px;right:150px;text-align:center;direction:rtl;font-size:120px;line-height:1.35;white-space:nowrap}}
.row.big{{font-size:170px}}
.row.wh{{color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.25)}}
.row.en{{direction:ltr;font-family:Mont;font-weight:900;font-size:140px;line-height:1.1;letter-spacing:-2px;color:#fff;left:40px;right:40px}}
.yl{{color:{YEL}}}
.w{{display:inline-block}}
.ka,.kg,.ky{{font-family:Aslam;color:#fff;padding:0 26px 18px;border-radius:22px;margin:0 6px;line-height:1.3}}
.ka{{background:{RED}}} .kg{{background:{GREEN}}} .ky{{background:{YEL};color:{PURD}}}
.card{{position:absolute;border-radius:46px;overflow:hidden;border:10px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.35),0 6px 14px rgba(0,0,0,.2)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.note,.credit{{position:absolute;left:0;right:0;margin:auto;width:max-content;color:#fff;border-radius:30px}}
.note{{font-family:Mont;font-weight:800;font-size:26px;letter-spacing:1px;background:rgba(17,24,39,.78);padding:8px 22px}}
.credit{{direction:rtl;font-size:40px;background:rgba(17,24,39,.85);padding:0 28px 12px}}
.plate{{position:absolute;left:0;right:0;margin:auto;width:max-content;direction:rtl;font-family:Aslam;font-size:120px;padding:0 54px 30px;border-radius:34px;box-shadow:0 18px 40px rgba(0,0,0,.3);white-space:nowrap}}
.plate.red{{background:{RED};color:#fff}} .plate.ink{{background:{INK};color:#fff}}
.plate.yel{{background:{YEL};color:{PURD}}} .plate.white{{background:#fff;color:{NAVY}}}
.ck{{font-family:Mont;font-weight:900;font-size:80px;color:{GREEN};margin-left:16px;vertical-align:middle}}
.plate.yel .ck{{color:{PURD}}}
.pack{{position:absolute;filter:drop-shadow(0 40px 40px rgba(0,0,0,.35))}}
.rings{{position:absolute;width:0;height:0}}
.rings i{{position:absolute;border-radius:50%;border:6px solid}}
.loc{{position:absolute;direction:rtl;background:#fff;border-radius:50px;padding:6px 34px 18px 26px;box-shadow:0 14px 30px rgba(0,0,0,.25);white-space:nowrap;font-size:72px}}
.loc svg{{vertical-align:middle;margin-left:12px}}
.step{{position:absolute;left:60px;right:60px;margin:auto;width:max-content;direction:rtl;display:flex;align-items:center;gap:26px;background:#fff;border-radius:40px;padding:22px 34px 22px 30px;box-shadow:0 20px 44px rgba(0,0,0,.3)}}
.step i{{width:140px;height:140px;border-radius:32px;display:flex;align-items:center;justify-content:center}}
.step small{{display:block;font-size:56px;color:#666;line-height:1.2}}
.step b{{display:block;font-family:Aslam;font-weight:400;font-size:84px;line-height:1.25;color:{INK}}}
.step em{{font-style:normal;font-family:Mont;font-weight:900;font-size:60px;color:#fff;width:96px;height:96px;border-radius:50%;text-align:center;line-height:96px}}
.pill{{position:absolute;direction:rtl;font-size:92px;color:#fff;padding:0 44px 22px;border-radius:30px;box-shadow:0 14px 30px rgba(0,0,0,.2);white-space:nowrap;min-width:420px;text-align:center}}
.pill.blue{{background:{NAVY};border-right:16px solid {SKY}}}
.flow{{position:absolute;left:40px;right:40px;text-align:center;direction:rtl;white-space:nowrap}}
.chip{{display:inline-block;font-family:Aslam;font-size:92px;background:{PUR};color:#fff;padding:0 34px 18px;border-radius:28px;box-shadow:0 12px 26px rgba(0,0,0,.2);vertical-align:middle}}
.chip.hi{{background:{YEL};color:{PURD}}}
.arr{{display:inline-block;font-family:Mont;font-weight:900;font-size:70px;color:{PUR};margin:0 14px;vertical-align:middle}}
.kb{{transform-origin:50% 40%}}
"""

js = """
const C=%s;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));const eo=x=>1-Math.pow(1-x,3);
const back=x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
window.setT=async function(t){
  document.getElementById('grid').style.transform=`translate(${(t*6)%%90}px,${(t*9)%%90}px)`;
  let fl=0;for(const c of C){const d=t-c;if(d>=0&&d<0.22)fl=Math.max(fl,0.85*(1-d/0.22));}
  document.getElementById('flash').style.opacity=fl;
  for(const el of document.querySelectorAll('[data-in]')){
    const i=+el.dataset.in,o=el.dataset.out!==undefined?+el.dataset.out:99;const a=el.dataset.a||'none';const rot=+(el.dataset.rot||0);
    if(t<i||t>=o){el.style.visibility='hidden';el.style.opacity=0;continue;}
    el.style.visibility='visible';
    const p=cl((t-i)/0.38),q=cl((t-i)/0.5);let op=1,tr='',fi='';
    if(a==='blur'){op=cl((t-i)/0.25);fi=`blur(${(1-eo(cl((t-i)/0.35)))*22}px)`;tr=`translateY(${(1-eo(p))*30}px) scale(${1.15-0.15*eo(p)})`;}
    else if(a==='pop'){op=cl((t-i)/0.15);tr=`scale(${0.4+0.6*back(p)}) rotate(${rot}deg)`;}
    else if(a==='slideR'){op=cl((t-i)/0.2);tr=`translateX(${(1-eo(q))*-600}px) rotate(${rot}deg)`;}
    else if(a==='slideL'){op=cl((t-i)/0.2);tr=`translateX(${(1-eo(q))*700}px) rotate(${rot}deg)`;}
    else if(a==='up'){op=cl((t-i)/0.25);tr=`translateY(${(1-eo(p))*40}px)`;}
    else if(a==='rise'){const k=cl((t-i)/0.55);op=cl((t-i)/0.2);tr=`translateY(${(1-eo(k))*320+Math.sin((t-i)*2.2)*10}px) scale(${0.75+0.25*back(k)})`;}
    else if(a==='none'){tr=`rotate(${rot}deg)`;}
    if(el.classList.contains('card')){const im=el.querySelector('img');im.style.transform=`scale(${1.02+0.05*cl((t-Math.max(i,0))/4.5)})`;}
    el.style.opacity=op;el.style.transform=tr;el.style.filter=fi;
  }
  for(const c of document.querySelectorAll('.cd')){const k=eo(cl((t-c.dataset.c0)/(c.dataset.c1-c.dataset.c0)));c.setAttribute('stroke-dashoffset',251*(1-k));
    c.parentNode.querySelector('.cdn').textContent=Math.round(30-30*k)||'✓';}
  for(const r of document.querySelectorAll('.rings')){const t0=+r.dataset.t0,c=+r.dataset.c;let h='';
    if(t>=t0+0.15&&t<c){for(let k=0;k<3;k++){const ph=((t-t0-0.15)/1.6+k/3)%%1;const R=300+ph*420;h+=`<i style="border-color:${r.dataset.col};left:${-R}px;top:${-R}px;width:${2*R}px;height:${2*R}px;opacity:${(1-ph)*0.55}"></i>`;}}
    r.innerHTML=h;}
  const ims=[...document.querySelectorAll('img[data-seq]')];
  await Promise.all(ims.map(im=>{const k=Math.max(0,Math.min(+im.dataset.n-1,Math.floor((t-+im.dataset.start)*30)));
    const src='file://'+im.dataset.seq+'/'+String(k+1).padStart(4,'0')+'.jpg';
    if(im.src===src)return 0;im.src=src;return new Promise(r=>{if(im.complete)r();else im.onload=im.onerror=r;});}));
};
""" % (C,)

(D / "index.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{fonts}{css}</style></head><body>{body}<script>{js}</script></body></html>")

from playwright.sync_api import sync_playwright
only = [float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
    pg.goto(f"file://{D}/index.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    import os
    R0,R1=[int(x) for x in os.environ.get("RANGE","0,99999").split(",")]
    ts = only or [i / FPS for i in range(int(DUR * FPS)) if R0<=i<R1]
    for k, t in enumerate(ts):
        pg.evaluate(f"setT({t})")
        out = D / (f"test_{k:02d}.jpg" if only else f"frames/f{int(round(t*FPS)):05d}.jpg")
        pg.screenshot(path=str(out), type="jpeg", quality=90 if only else 95)
    b.close()
print("done", len(ts))
