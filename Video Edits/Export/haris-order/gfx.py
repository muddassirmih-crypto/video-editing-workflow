"""Graphics for haris-order (order-voicenote style): Urdu pills, hook, farm card, dispatch card.
Rendered with Chromium as transparent PNGs at 4K scale (canvas width 2160 = full frame).
Run: python3 "Video Edits/Export/haris-order/gfx.py"
"""
import pathlib
import json, subprocess
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[3]
OUT = ROOT / "Video Edits/Raw/haris-order/gfx"
OUT.mkdir(parents=True, exist_ok=True)
F = ROOT / "fonts/Urdu Fonts"

CSS = f"""
html,body{{margin:0;background:transparent}}
.wrap{{display:inline-block;padding:60px}}
.pill{{direction:rtl;display:inline-block;background:#fff;color:#1b1b1b;font-family:Noori;
  font-size:118px;line-height:1.55;padding:6px 64px 22px;border-radius:30px;
  box-shadow:0 14px 40px rgba(0,0,0,.35);white-space:nowrap}}
.pill b{{font-weight:normal;color:#D92B2B}}
.small{{font-size:92px;padding:2px 50px 16px;border-radius:24px}}
.cream{{background:#F3E3B0;color:#2a2208}}
.red{{background:#D92B2B;color:#fff}}
.plate{{direction:rtl;display:inline-block;background:#D92B2B;color:#fff;font-family:Aslam;word-spacing:.22em;
  font-size:205px;line-height:1.3;padding:10px 70px 34px;border-radius:30px;
  box-shadow:0 18px 50px rgba(0,0,0,.4);white-space:nowrap}}
.check{{display:inline-block;width:96px;height:96px;border-radius:50%;background:#1FA855;color:#fff;
  font-family:Arial;font-weight:900;font-size:70px;line-height:96px;text-align:center;
  margin-left:30px;vertical-align:middle;position:relative;top:-10px}}
"""

STATES, FULL = [], set()
def shot(_page, name, html, full=False):
    STATES.append({"file": str(OUT / f"{name}.png"), "html": html})
    if full:
        FULL.add(name)

GREEN_BG = "background:radial-gradient(ellipse at 50% 38%,#2C7A4E 0%,#14492D 55%,#0A2A19 100%);"

def sunburst():
    rays = ",".join(f"rgba(255,255,255,{0.06 if i % 2 else 0}) {i*10}deg {(i+1)*10}deg" for i in range(36))
    return (f"<div style='position:absolute;inset:-40%;background:conic-gradient(from 0deg at 50% 50%,{rays});'></div>"
            "<div style='position:absolute;inset:0;background:radial-gradient(circle at 50% 50%,rgba(0,0,0,0) 30%,rgba(0,0,0,.45) 100%)'></div>")

pills = {
    "hook_top": "<span class='pill small'>قربانی کے جانوروں کے لیے</span>",
    "c1": "<span class='pill'>قربانی کے جانوروں کے لیے</span>",
    "c2": "<span class='pill'><b>ملٹی وٹامن</b> کے زبردست</span>",
    "c3": "<span class='pill'>بورے جا رہے ہیں</span>",
    "c4": "<span class='pill'><b>میگا وی مکس</b>، ترکی کا</span>",
    "c5": "<span class='pill'>اور <b>ہیوی گولڈ</b></span>",
    "c6": "<span class='pill'>پاکستان کا زبردست</span>",
    "c7": "<span class='pill'><b>منرل</b> مکسچر</span>",
    "c8": "<span class='pill'>جس میں <b>جاپان</b> والا</span>",
    "c9": "<span class='pill'><b>ڈی سی پی</b> ڈالا ہوا ہے</span>",
    "c10": "<span class='pill'>تو بیماریاں بھی <b>کم</b> آتی ہیں</span>",
    "s1": "<span class='pill'><span class='check'>✓</span>ڈھانچہ مضبوط</span>",
    "s2": "<span class='pill'><span class='check'>✓</span>ہڈیاں مضبوط</span>",
    "s3": "<span class='pill'><span class='check'>✓</span>امیون سسٹم مضبوط</span>",
    "farm_pill": "<span class='pill small cream'>قربانی کے جانوروں کا آرڈر</span>",
    "farm_new": "<span class='pill red'>نیا آرڈر آیا!</span>",
    "d_top": "<span class='pill small cream'>حارث بھائی کے فارم کا آرڈر</span>",
    "d_prod": "<span class='pill small'>میگا وی مکس + ہیوی گولڈ</span>",
    "d_thanks": "<span class='pill red'>حارث بھائی، اعتماد کا شکریہ!</span>",
}

if True:
    page = None
    for k, v in pills.items():
        shot(page, k, f"<div class='wrap'>{v}</div>")
    shot(page, "hook", "<div class='wrap'><span class='plate' style='text-align:center;line-height:1.25'>جانور ونڈا<br>کھینچ کے کھائے گا!</span></div>")
    # farm card background with gold monogram ring + gold name (full frame)
    shot(page, "farm_card", f"""
    <div style="position:relative;width:2160px;height:3840px;overflow:hidden;{GREEN_BG}">
      <div style="position:absolute;left:50%;top:1150px;transform:translate(-50%,-50%);width:720px;height:720px;
           border-radius:50%;border:14px solid #D4AF37;box-shadow:0 0 0 22px rgba(212,175,55,.18),0 30px 80px rgba(0,0,0,.45);
           background:radial-gradient(circle,#1E5A3A,#0F3B26);display:flex;align-items:center;justify-content:center;">
        <div style="font-family:Aslam;word-spacing:.22em;color:#D4AF37;font-size:400px;line-height:1;margin-top:40px">ح</div>
      </div>
      <div style="position:absolute;left:300px;right:300px;top:1640px;height:3px;background:linear-gradient(90deg,transparent,#D4AF37,transparent)"></div>
      <div dir="rtl" style="position:absolute;width:100%;top:1700px;text-align:center;font-family:Aslam;word-spacing:.22em;font-size:250px;
           color:#E9C766;text-shadow:0 10px 30px rgba(0,0,0,.5)">حارث بھائی کا فارم</div>

    </div>""", full=True)
    shot(page, "dispatch_bg", f"""
    <div style="position:relative;width:2160px;height:3840px;overflow:hidden;{GREEN_BG}">{sunburst()}
      <div dir="rtl" style="position:absolute;width:100%;top:740px;text-align:center;font-family:Aslam;word-spacing:.22em;font-size:300px;
           color:#FFF6DC;text-shadow:0 12px 36px rgba(0,0,0,.5)">آرڈر روانہ!</div>
    </div>""", full=True)

fonts = [{"family": "Lalezar", "path": str(F / "Lalezar-400.ttf"), "weight": 400, "style": "normal"},
         {"family": "Noori", "path": str(F / "JameelNooriNastaleeq-400.ttf"), "weight": 400, "style": "normal"},
         {"family": "Aslam", "path": str(F / "Aslam-400.ttf"), "weight": 400, "style": "normal"}]
job = OUT / "job.json"
job.write_text(json.dumps({"width": 2160, "height": 3840, "css": CSS, "fonts": fonts, "states": STATES}), encoding="utf-8")
subprocess.run(["node", str(ROOT / "tools/htmlcaps/render.js"), str(job)], check=True)
for st in STATES:
    n = pathlib.Path(st["file"]).stem
    if n not in FULL:
        im = Image.open(st["file"]); im.crop(im.getbbox()).save(st["file"])
