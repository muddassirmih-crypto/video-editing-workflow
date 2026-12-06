#!/usr/bin/env python3
"""Haroonabad: 2 cans Life Gripe Water. HTML timeline window.setT(t), Playwright 2x -> 4K frames."""
import base64, sys
from pathlib import Path

D = Path(__file__).resolve().parent
FD = Path("/home/user/video-editing-workflow/fonts/Urdu Fonts")
SF = Path("/home/claude/vew/fonts/Subtitle Fonts")
DUR, FPS = 16.0, 30

def face(fam, path, w=400):
    return f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{base64.b64encode(Path(path).read_bytes()).decode()});font-weight:{w}}}"

fonts = (face("Noori", FD / "JameelNooriNastaleeq-400.ttf") + face("Aslam", FD / "Aslam-400.ttf")
         + face("Mont", SF / "Montserrat-900.ttf", 900) + face("Mont", SF / "Montserrat-800.ttf", 800))

BLUE, NAVY, SKY, RED, GREEN, INK = "#1D4FA3", "#0B2A63", "#4FA8E8", "#D7232E", "#2E9B47", "#111827"
C = [2.98, 4.66, 5.64, 7.46, 10.14, 11.88, 13.64]

def seq(name, start):
    n = len(list((D / "seq" / name).glob("*.jpg")))
    return f'<img class="ft" data-seq="{D}/seq/{name}" data-start="{start}" data-n="{n}" src="file://{D}/seq/{name}/0001.jpg">'

def W(spec, times):
    return " ".join(f'<span class="w k{k}" data-in="{t:.2f}" data-a="blur">{tx}</span>' for (tx, k), t in zip(spec, times))

def card(name, start, x, y, w, h, tin, tout, a="slideR", rot=0):
    return (f'<div class="card" data-in="{tin}" data-out="{tout}" data-a="{a}" data-rot="{rot}" '
            f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{seq(name, start)}</div>')

def note(y, tin, tout, txt="Random photo for example"):
    return f'<div class="note" data-in="{tin}" data-out="{tout}" data-a="up" style="top:{y}px">{txt}</div>'

def bg(kind, tin, tout):
    return f'<div class="bg {kind}" data-in="{tin}" data-out="{tout}"></div>'

body = f"""
{bg("blue", -1, C[2])}{bg("light", C[2], C[5])}{bg("blue", C[5], 99)}
<div id="grid"></div>

<!-- S1 hook: place -->
<div class="pinwrap" data-in="-1" data-out="{C[0]}" data-a="drop" style="left:390px;top:560px">
  <svg width="300" height="380" viewBox="0 0 300 380"><circle cx="150" cy="150" r="138" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="18 14" class="spin"/>
  <path d="M150 40c-50 0-88 38-88 86 0 64 88 150 88 150s88-86 88-150c0-48-38-86-88-86z" fill="{RED}"/><circle cx="150" cy="126" r="34" fill="#fff"/>
  <ellipse cx="150" cy="352" rx="70" ry="16" fill="rgba(0,0,0,.25)"/></svg></div>
<div class="plate red" data-in="-1" data-out="{C[0]}" data-a="pop" style="top:1000px;font-size:200px;padding:0 70px 40px">ہارون آباد</div>
<div class="row wh" data-in="0.84" data-out="1.68" style="top:300px">{W([("چھوٹا","n"),("شہر،","n")],[0.84,1.12])}</div>
<div class="row wh" data-in="1.68" data-out="{C[0]}" style="top:300px">{W([("بڑے","n"),("دل","a"),("والے","n"),("لوگ","n")],[1.68,1.92,2.12,2.36])}</div>

<!-- S2 two cans going -->
{card("cans2", C[0], 150, 470, 780, 900, C[0], C[1], "slideL", -2)}
<div class="badge" data-in="3.78" data-out="{C[1]}" data-a="pop" style="left:560px;top:1180px"><b>2</b><span>کین</span></div>

<!-- S3 product -->
<div class="rings" data-t0="{C[1]}" data-c="{C[2]}" style="left:540px;top:960px"></div>
<img class="pack" src="file://{D}/pack.png" data-in="{C[1]}" data-out="{C[2]}" data-a="rise" style="left:340px;top:600px;height:760px">
<div class="row en" data-in="{C[1]}" data-out="{C[2]}" style="top:240px"><span class="w" data-in="{C[1]:.2f}" data-a="blur" style="font-size:150px">LIFE</span><br><span class="w sky" data-in="{C[1]+0.15:.2f}" data-a="blur" style="font-size:92px">GRIPE WATER</span></div>

<!-- S4 morning, empty stomach -->
{card("water", C[2], 130, 560, 820, 860, C[2], C[3], "pop", 1.5)}
<div class="sun" data-in="{C[2]}" data-out="{C[3]}" style="left:690px;top:430px"><div class="core"></div></div>
<div class="row sm" data-in="{C[2]}" data-out="{C[3]}" style="top:250px">{W([("صبح","n"),("نہار منہ","b")],[C[2],6.28])}</div>
{note(1330, C[2] + 0.3, C[3])}

<!-- S5 helps with -->
<img class="pack" src="file://{D}/pack.png" data-in="{C[3]}" data-out="{C[4]}" data-a="slideR" style="left:90px;top:560px;height:700px">
<div class="pill" data-in="7.46" data-out="{C[4]}" data-a="slideL" style="top:600px;left:470px">گیس</div>
<div class="pill" data-in="8.16" data-out="{C[4]}" data-a="slideL" style="top:760px;left:470px">اپھارا</div>
<div class="pill" data-in="8.84" data-out="{C[4]}" data-a="slideL" style="top:920px;left:470px">بدہضمی</div>
<div class="row" data-in="9.26" data-out="{C[4]}" style="top:260px">{W([("میں","n"),("مددگار","g")],[9.26,9.36])}</div>

<!-- S6 fresh -->
{card("fresh", C[4], 130, 520, 820, 900, C[4], C[5], "slideR", -1.5)}
<div class="row" data-in="{C[4]}" data-out="{C[5]}" style="top:250px">{W([("جانور","n"),("فریش!","a")],[C[4],10.62])}</div>
{note(1370, C[4] + 0.3, C[5])}

<!-- S7 every farmer -->
{card("cansclose", C[5], 170, 600, 740, 800, C[5], C[6], "pop", 2)}
<div class="row wh sm" data-in="{C[5]}" data-out="{C[6]}" style="top:250px">{W([("ہر","n"),("فارمر","n"),("کی","n")],[C[5],12.10,12.50])}</div>
<div class="row wh" data-in="12.64" data-out="{C[6]}" style="top:380px">{W([("اشد ضرورت","w2")],[12.64])}</div>

<!-- S8 tagline end -->
<div class="rings" data-t0="{C[6]}" data-c="99" style="left:540px;top:760px"></div>
<img class="pack" src="file://{D}/pack.png" data-in="{C[6]}" data-out="99" data-a="rise" style="left:350px;top:330px;height:760px">
<div class="plate red" data-in="{C[6]}" data-out="99" data-a="pop" style="top:1110px">چھوٹا شہر، <span class="ka2">بڑے دل</span></div>
<div class="plate white" data-in="15.54" data-out="99" data-a="pop" style="top:1300px">اور کوالٹی بھی <span class="kb">بڑی!</span></div>

<div id="flash"></div><div id="vig"></div>
"""

css = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:Noori;color:{INK};background:{NAVY}}}
.bg{{position:absolute;inset:0}}
.bg.blue{{background:radial-gradient(ellipse 80% 60% at 50% 45%,#3577D6 0%,{BLUE} 45%,{NAVY} 100%)}}
.bg.light{{background:radial-gradient(ellipse 80% 60% at 50% 45%,#FFFFFF 0%,#EDF5FD 55%,#CFE2F5 100%)}}
#grid{{position:absolute;inset:-90px;background-image:linear-gradient(rgba(255,255,255,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(255,255,255,.07) 2px,transparent 2px);background-size:90px 90px;mix-blend-mode:difference;opacity:.55}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse 75% 65% at 50% 48%,transparent 55%,rgba(0,0,0,.22) 100%)}}
#flash{{position:absolute;inset:0;background:#fff;opacity:0}}
.row{{position:absolute;left:70px;right:150px;text-align:center;direction:rtl;font-size:130px;line-height:1.35;white-space:nowrap}}
.row.sm{{font-size:100px}} .row.xs{{font-size:78px}}
.row.wh{{color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.25)}}
.row.en{{direction:ltr;font-family:Mont;font-weight:900;font-size:110px;line-height:1.1;letter-spacing:-2px;color:#fff;left:40px;right:40px}}
.sky{{color:{SKY}}}
.w{{display:inline-block}}
.ka,.kb,.kg,.kw2{{font-family:Aslam;color:#fff;padding:0 26px 18px;border-radius:22px;margin:0 6px;line-height:1.3}}
.ka{{background:{RED}}} .kb{{background:{BLUE}}} .kg{{background:{GREEN}}}
.kw2{{background:#fff;color:{NAVY}}}
.card{{position:absolute;border-radius:46px;overflow:hidden;border:10px solid #fff;box-shadow:0 30px 60px rgba(0,0,0,.35),0 6px 14px rgba(0,0,0,.2)}}
.card img{{width:100%;height:100%;object-fit:cover}}
.note{{position:absolute;left:0;right:0;margin:auto;width:max-content;font-family:Mont;font-weight:800;font-size:26px;letter-spacing:1px;background:rgba(17,24,39,.78);color:#fff;padding:8px 22px;border-radius:30px}}
.plate{{position:absolute;left:0;right:0;margin:auto;width:max-content;direction:rtl;font-size:104px;padding:0 54px 30px;border-radius:34px;box-shadow:0 18px 40px rgba(0,0,0,.3);white-space:nowrap}}
.plate.red{{background:{RED};color:#fff}} .plate.white{{background:#fff;color:{NAVY};font-size:86px}}
.ka2{{font-family:Aslam}} .plate .kb{{background:none;padding:0;margin:0;color:{RED};font-family:Aslam}}
.pack{{position:absolute;filter:drop-shadow(0 40px 40px rgba(0,0,0,.35))}}
.rings{{position:absolute;width:0;height:0}}
.rings i{{position:absolute;border-radius:50%;border:6px solid {SKY}}}
.pinwrap{{position:absolute}}
.badge{{position:absolute;direction:rtl;background:{RED};color:#fff;border-radius:40px;padding:0 40px 18px 46px;box-shadow:0 18px 40px rgba(0,0,0,.3);white-space:nowrap}}
.badge b{{font-family:Mont;font-weight:900;font-size:120px;vertical-align:middle;margin-left:20px}}
.badge span{{font-size:100px;vertical-align:middle}}
.pill{{position:absolute;direction:rtl;font-size:92px;color:#fff;background:{NAVY};padding:0 44px 22px;border-radius:30px;border-right:16px solid {SKY};box-shadow:0 14px 30px rgba(0,0,0,.2);white-space:nowrap;min-width:420px;text-align:center}}
.tick{{position:absolute;width:140px;height:140px;border-radius:50%;background:{GREEN};color:#fff;font-family:Mont;font-weight:900;font-size:86px;line-height:140px;text-align:center;box-shadow:0 14px 30px rgba(0,0,0,.25)}}
.sun{{position:absolute;width:200px;height:200px}}
.sun .core{{position:absolute;inset:30px;border-radius:50%;background:radial-gradient(circle,#FFF4B8 0%,#FFD23F 55%,#FFA41B 100%);box-shadow:0 0 60px 20px rgba(255,200,60,.55)}}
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
    else if(a==='drop'){const k=cl((t-i-1)/0.6);tr=`translateY(${(1-back(k))*-500}px)`;op=cl((t-i-1)/0.15);}
    else if(a==='rise'){const k=cl((t-i)/0.55);op=cl((t-i)/0.2);tr=`translateY(${(1-eo(k))*320+Math.sin((t-i)*2.2)*10}px) scale(${0.75+0.25*back(k)})`;}
    if(el.classList.contains('card')){el.querySelector('img').style.transform=`scale(${1+0.035*cl((t-i)/2.5)})`;}
    el.style.opacity=op;el.style.transform=tr;el.style.filter=fi;
  }
  for(const s of document.querySelectorAll('.spin'))s.style.transform=`rotate(${t*40}deg)`,s.style.transformOrigin='150px 150px';
  for(const s of document.querySelectorAll('.sun')){const i=+s.dataset.in;const k=eo(cl((t-i)/1.2));s.style.transform=`translateY(${(1-k)*120}px) scale(${0.6+0.4*k})`;s.style.opacity=k;}
  for(const r of document.querySelectorAll('.rings')){const t0=+r.dataset.t0,c=+r.dataset.c;let h='';
    if(t>=t0+0.15&&t<c){for(let k=0;k<3;k++){const ph=((t-t0-0.15)/1.6+k/3)%%1;const R=280+ph*420;h+=`<i style="left:${-R}px;top:${-R}px;width:${2*R}px;height:${2*R}px;opacity:${(1-ph)*0.6}"></i>`;}}
    r.innerHTML=h;}
  const ims=[...document.querySelectorAll('img[data-seq]')];
  await Promise.all(ims.map(im=>{const k=Math.max(0,Math.min(+im.dataset.n-1,Math.floor((t-+im.dataset.start)*30)));
    const src='file://'+im.dataset.seq+'/'+String(k+1).padStart(4,'0')+'.jpg';
    if(im.src===src)return 0;im.src=src;return new Promise(r=>{if(im.complete)r();else im.onload=im.onerror=r;});}));
};
""" % (C,)

import re, json
CUTS = json.load(open(D / "cuts.json"))
def M(t):
    t = float(t); r = t
    for a, b in CUTS:
        if t >= b: r -= (b - a)
        elif t > a: r -= (t - a)
    return round(r, 3)
body = re.sub(r'data-(in|out|start|t0|c)="(-?[\d.]+)"', lambda m: f'data-{m.group(1)}="{M(m.group(2)) if float(m.group(2)) < 90 else m.group(2)}"', body)
js = js.replace(str(C), str([M(x) for x in C]), 1)
(D / "index.html").write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{fonts}{css}</style></head><body>{body}<script>{js}</script></body></html>")

from playwright.sync_api import sync_playwright
only = [float(x) for x in sys.argv[1:]]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
    pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=2)
    pg.goto(f"file://{D}/index.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    ts = only or [i / FPS for i in range(int(DUR * FPS))]
    for k, t in enumerate(ts):
        pg.evaluate(f"setT({t})")
        out = D / (f"test_{k:02d}.jpg" if only else f"frames2/f{k:05d}.jpg")
        pg.screenshot(path=str(out), type="jpeg", quality=90 if only else 95)
    b.close()
print("done", len(ts))
