#!/usr/bin/env python3
"""Builds the Noori Nastaleeq graphics and edit.json for hepta-safe. Run from the repo root."""
import json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
P="hepta-safe"; RAW=Path("Video Edits/Raw")/P; EXP=Path("Video Edits/Export")/P
FONT=(Path("fonts/Urdu Fonts/JameelNooriNastaleeq-400.ttf")).resolve()
HOT="#9A2BAE"; INK="#2A1330"; LAV="#E9CDF1"
CSS=f"""@font-face{{font-family:N;src:url("file://{FONT}")}}*{{box-sizing:border-box}}
body{{margin:0;background:transparent;font-family:N;direction:rtl;white-space:nowrap;word-spacing:.16em}}
#g{{display:inline-block;padding:30px;text-align:center}}
.cap{{display:inline-block;background:#fff;color:{INK};font-size:94px;line-height:1;padding:34px 34px 26px;border-radius:20px;box-shadow:0 8px 22px #0004;-webkit-text-stroke:1.4px currentColor}}
.cap b,.chip b{{color:{HOT};font-weight:400;margin:0 .07em}}
.head1{{display:block;width:max-content;margin:0 auto;background:{LAV};color:#6A1A7A;font-size:62px;line-height:1.3;padding:2px 30px 14px;border-radius:14px;-webkit-text-stroke:.8px #6A1A7A}}
.head2{{display:block;width:max-content;margin:10px auto 0;background:#fff;color:{HOT};font-size:148px;line-height:1;padding:30px 36px 14px;border-radius:22px;box-shadow:0 8px 26px #0004;-webkit-text-stroke:2.5px {HOT}}}
.chip{{display:inline-flex;align-items:center;gap:22px;background:#fff;color:{INK};font-size:86px;line-height:1;padding:30px 28px 24px;border-radius:20px;box-shadow:0 8px 22px #0004;-webkit-text-stroke:1.2px currentColor}}
.chip svg{{width:58px;height:58px;flex:none;margin-top:-6px}}
.name{{display:inline-block;background:#fff;color:{HOT};font-size:170px;line-height:1;padding:30px 46px 50px;border-radius:24px;box-shadow:0 8px 26px #0004;-webkit-text-stroke:2.5px {HOT}}}
"""
TICK=f'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="12" fill="{HOT}"/><path d="M6.5 12.5l3.6 3.6 7.4-7.6" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
cap=lambda t:f'<div class=cap>{t}</div>'
chip=lambda t:f'<div class=chip>{TICK}<span>{t}</span></div>'
RAYS='<div id=g style="padding:0;width:1080px;height:1920px;background:repeating-conic-gradient(from 0deg at 50% 41%,#ffffff66 0 9deg,#ffffff00 9deg 18deg),radial-gradient(circle at 50% 41%,#fff 0,#F3E2F8 45%,#DDB6E8 100%)"></div>'
# name, html, start, end, y, animation
G=[("head","<div class=head1>قربانی والے جانوروں کے لیے</div><div class=head2>بھوک، وزن اور ہاضمہ</div>",0,3.6,.662,"none"),
 ("c1",cap("ہاضمہ بھی <b>اچھا</b> ہو"),3.8,5.1,.70,"pop"),
 ("c2",cap("اور <b>وزن</b> بھی بڑھے؟"),5.1,6.5,.70,"pop"),
 ("c3",cap("تو یہ ہے"),6.6,7.5,.20,"pop"),
 ("name","<div class=name>ہیپٹا سیف</div>",7.55,8.75,.19,"pop"),
 ("c4",cap("ہمارے <b>کامران قیوم</b> بھائی کے"),8.9,10.36,.70,"pop"),
 ("c5",cap("بکرے کو <b>ہیپٹا سیف</b>"),10.36,11.4,.70,"pop"),
 ("c6",cap("پلایا جا رہا ہے"),11.4,12.1,.70,"pop"),
 ("k1",chip("<b>بھوک</b> بہتر ہوگی"),12.2,15.4,.612,"pop"),
 ("k2",chip("جانور کا <b>ہاضمہ</b> اچھا ہوگا"),13.66,15.4,.705,"pop"),
 ("c7",cap("اور جو آپ <b>ونڈا</b> دے رہے ہیں"),15.48,17.3,.70,"pop"),
 ("c8",cap("اُسی سے جانور کا"),17.33,18.56,.70,"pop"),
 ("c9",cap("<b>وزن</b> بڑھنا شروع ہوگا"),18.58,20.2,.70,"pop"),
 ("c10",cap("<b>ونڈا</b> وہی"),20.3,21.42,.70,"pop"),
 ("end",cap("فرق صرف <b>ہیپٹا سیف</b> کا"),21.5,24,.70,"pop"),
 ("rays",RAYS,21.42,24,.5,"fade")]
with tempfile.TemporaryDirectory() as d:
    d=Path(d); jobs=[]
    for n,h,*_ in G:
        (d/f"{n}.html").write_text(f"<meta charset=utf8><style>{CSS}</style>"+(h if h.startswith("<div id=g") else f"<div id=g>{h}</div>"))
        jobs.append([str(d/f"{n}.html"),str((RAW/f"t-{n}.png").resolve())])
    (d/"r.js").write_text("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1300,height:1920},deviceScaleFactor:2});for(const [h,o] of "+json.dumps(jobs)+"){await p.goto('file://'+h);await p.evaluate(()=>document.fonts.ready);await p.locator('#g').screenshot({path:o,omitBackground:true})}await b.close()})()")
    subprocess.run(["node",str(d/"r.js")],check=True)
ov=[]
def add(n,s,e,y,a,x=.5):
    w=Image.open(RAW/f"t-{n}.png").width/2160
    ov.append(dict(file=f"t-{n}.png",start=s,end=e,x=x,y=y,width=round(w,4),animation=a))
r=G[-1]; add("rays",r[2],r[3],r[4],r[5])
ov.append(dict(file="can.png",start=6.75,end=8.75,x=.5,y=.50,width=.46,animation="rise"))
ov.append(dict(file="can.png",start=21.45,end=24,x=.5,y=.41,width=.46,animation="rise"))
# text centred at .46 (safe zone is off-centre because of TikTok's buttons), product scenes at .5
for n,_,s,e,y,a in G[:-1]: add(n,s,e,y,a,.5 if n in("c3","name","end") else .46)
H="hepta-safe.mp4"; B="bakre.mov"
def shot(src,i,d,sp=1,**k):
    return dict(src=src,**{"in":i},speed=sp,mute=True,description=d,zoom=k.pop("zoom",1.025),motion=k.pop("motion",{"type":"none"}),**k)
zi=lambda a:{"type":"zoom_in","amount":a}
shots=[shot(H,1.90,"Hook: bakre ko syringe se pilaya ja raha hai (slow motion) + heading",.44),
 shot(B,.3,"Bachon ka jhund: hazma, wazan",motion=zi(.05)),
 shot(B,4.0,"Dhundla background, Hepta Sef ka can saamne aata hai"),
 shot(H,.05,"Katori mein Hepta Sef, syringe bhari ja rahi hai",motion=zi(.06)),
 shot(H,1.90,"Bakre ke munh ka close-up, pilaya ja raha hai",.68,zoom=1.35,focus_x=.85,focus_y=.12),
 shot(B,3.4,"Bachay: do faide tick ke saath",motion=zi(.05)),
 shot(H,6.05,"Bakra side se, poora jism (slow motion)",.5),
 shot(B,9.2,"Bachon ka close-up: wanda wahi"),
 shot(B,6.0,"End card: roshan background, can, aakhri line",.7)]
# lock the cut points to the voice
cuts=[0,3.6,6.5,8.8,10.33,12.1,15.42,20.22,21.42,24.0]
for s,a,b,f in zip(shots,cuts,cuts[1:],[.2,.3,.8,.4,.3,.85,.9,.6,.7]): s["out"]=round(s["in"]+(b-a)*s["speed"],3); s["frame_at"]=f
sfx=[dict(file="voice.wav",at=0,volume=1.0)]
S=lambda n,t,v:sfx.append(dict(sound=n,at=t,volume=v))
S("impact",0,.3);S("whoosh",3.5,.25);S("whoosh_fast",6.4,.25);S("swoosh_up",6.75,.22);S("ding",7.55,.2)
S("whoosh_fast",8.72,.2);S("whoosh_fast",12.0,.18);S("pop",12.2,.22);S("pop",13.66,.22);S("whoosh",15.3,.2)
S("swoosh_up",18.55,.2);S("riser",20.45,.14);S("whoosh",21.35,.28);S("ding",22.15,.2)
json.dump(dict(project=P,style="bold-clean",title="Hepta Sef",
 summary="Hepta Sef TikTok, 24 s: bakre ko pilane wala hook, can reveal, bhook/hazma ke tick, slow-motion bakra, end card. Owner ki AI voice.",
 reference_notes="Owner's Power Vimix TikTok: question hook + heading on frame 1, product reveal, tick chips, ray end card. Changed: Noori Nastaleeq only, white/lavender plates with bright purple.",
 shots=shots,captions=False,overlays=ov,backdrop=[dict(start=6.5,end=8.8,blur=20,dim=.12)],
 effects=[dict(type="blur_whip",at=6.44,dur=.12),dict(type="blur_whip",at=15.36,dur=.12)],sfx=sfx,sfx_bank="pro",
 look=dict(cinematic=.35,brightness=-.02,contrast=1.03,saturation=1.12,warmth=.02,denoise=.8,sharpen=.6,vignette=.3,grain=2),
 fade=dict(out=.25),**({"output":dict(width=1080,height=1920,fps=30,fit="crop")} if "--hd" in sys.argv else {})),open(EXP/"edit.json","w"),ensure_ascii=False,indent=1)
for o in ov: print(o["file"],o["width"])
