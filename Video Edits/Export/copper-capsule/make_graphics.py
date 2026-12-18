#!/usr/bin/env python3
"""copper-capsule graphics: Urdu heading, cards, end card and Jameel Noori subtitles as PNG overlays.
Rendered with Chromium (tools/htmlcaps/render.js) at 2x on a 1080x1920 page = 4K, trimmed, placed by bbox.
Writes Raw/copper-capsule/g-*.png and work/graphics.json (overlay entries for edit.json)."""
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "tools"))
from common import FONTS  # noqa: E402

P = "copper-capsule"
RAW = ROOT / "Video Edits" / "Raw" / P
WORK = Path(__file__).resolve().parent / "work" / "gfx"
WORK.mkdir(parents=True, exist_ok=True)

FONT_FILES = [("Noori", "JameelNooriNastaleeq-400", 400), ("Lalezar", "Lalezar-400", 400),
              ("MontBlack", "Montserrat-900", 900)]
fonts = [{"family": f, "path": str(next(FONTS.rglob(s + ".ttf"))), "weight": w, "style": "normal"} for f, s, w in FONT_FILES]

CREAM = "#FFF3D9"      # caption colour: warm cream, easy on the eyes
AMBER = "#FFD27A"      # soft gold for key words
RED = "#E3121B"
LIME = "#8CC63F"       # jar green
YEL = "#F4E21C"        # jar yellow
COPPER = "#C8743A"

X_SVG = ('<svg viewBox="0 0 40 40" width="1em" height="1em"><circle cx="20" cy="20" r="19" fill="#E3121B"/>'
         '<path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>')
V_SVG = ('<svg viewBox="0 0 40 40" width="1em" height="1em"><circle cx="20" cy="20" r="19" fill="#3FA535"/>'
         '<path d="M11 20.5 L17.5 27 L29 14" stroke="#fff" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAPSULE = ('<svg viewBox="0 0 34 80" height=".78em" style="vertical-align:-.02em;margin:0 .03em;transform:rotate(18deg)">'
           '<rect x="3" y="2" width="28" height="76" rx="14" fill="#fff"/><path d="M3 40 H31 V64 A14 14 0 0 1 3 64 Z" fill="#C8743A"/></svg>')

CSS = f"""
#cap{{position:absolute;inset:0;}}
.box{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:14px;}}
.ur{{direction:rtl;white-space:nowrap;}}
.pill{{font-family:Noori;font-size:62px;line-height:1.5;color:#151515;background:#fff;border-radius:18px;
       padding:0 .45em .08em;box-shadow:0 8px 24px rgba(0,0,0,.35);}}
.plate{{font-family:Lalezar;font-size:132px;line-height:1.25;color:#fff;background:{RED};border-radius:26px;
        padding:.02em .42em .1em;box-shadow:0 14px 34px rgba(0,0,0,.4), inset 0 -6px 0 rgba(0,0,0,.18);}}
.card{{background:rgba(22,14,12,.78);border-radius:34px;padding:34px 40px;display:flex;flex-direction:column;gap:22px;
       box-shadow:0 18px 50px rgba(0,0,0,.45);border:2px solid rgba(255,255,255,.12);}}
.row{{display:flex;align-items:center;gap:22px;font-family:Noori;font-size:70px;line-height:1.45;color:#fff;direction:rtl;
      background:rgba(255,255,255,.06);border:2px solid rgba(227,18,27,.55);border-radius:22px;padding:0 30px 6px;}}
.row svg{{font-size:58px;flex:none;margin-top:14px;}}
.good{{background:rgba(255,255,255,.95);color:#111;border:none;box-shadow:0 10px 28px rgba(0,0,0,.35);}}
.tag{{font-family:Lalezar;font-size:76px;line-height:1.35;color:#1b1400;background:{YEL};border-radius:18px;padding:0 .5em .06em;
      box-shadow:0 10px 26px rgba(0,0,0,.35);}}
.cap{{font-family:Noori;font-size:96px;line-height:1.75;color:{CREAM};direction:rtl;white-space:nowrap;text-align:center;
      -webkit-text-stroke:7px rgba(20,12,6,.88);paint-order:stroke fill;
      text-shadow:0 5px 16px rgba(0,0,0,.6);}}
.cap b{{font-weight:400;color:{AMBER};}}
"""


def page(html):
    return html


jobs = []   # (name, html, start, end, animation)


def add(name, html, start, end, anim="pop"):
    jobs.append((name, html, start, end, anim))


# 1. hook heading (frame 1, fully visible)
add("heading", f'<div class="box" style="top:300px"><div class="ur pill">اچھی خوراک، پھر بھی</div>'
               f'<div class="ur plate">رنگ پھیکا؟</div></div>', 0.0, 3.44, "none")
# 2. problem card
add("problem", f'<div class="box" style="top:900px"><div class="card">'
               f'<div class="row">{X_SVG}<span>رنگ پھیکا</span></div>'
               f'<div class="row">{X_SVG}<span>بال گرنا</span></div></div></div>', 8.0, 9.96, "pop")
# 3. cause
add("cause", f'<div class="box" style="top:900px"><div class="ur pill" style="font-size:54px">وجہ ہو سکتی ہے</div>'
             f'<div class="ur plate" style="background:{COPPER};font-size:118px">کاپر کی کمی</div></div>', 10.9, 12.46, "pop")
# 4. product name with a capsule for the I + imported badge
add("name", f'<div class="box" style="top:300px"><div style="font-family:MontBlack;font-size:118px;letter-spacing:2px;color:#fff;'
            f'background:linear-gradient(90deg,{YEL} 0 22%,{LIME} 22%);border-radius:24px;padding:6px 34px 10px;'
            f'text-shadow:0 4px 10px rgba(0,0,0,.35);box-shadow:0 14px 34px rgba(0,0,0,.4);">COPPRA{CAPSULE}D</div>'
            f'<div class="ur pill" style="font-size:58px">کاپر کیپسول</div></div>', 13.7, 16.0, "pop")
add("imported", f'<div class="box" style="top:640px"><div class="ur tag" style="background:#fff">امپورٹڈ</div></div>',
    15.2, 16.0, "pop")
# 5. dose: not daily -> once in 6 months
add("notdaily", f'<div class="box" style="top:430px"><div class="row" style="background:rgba(22,14,12,.8);font-size:66px">'
                f'{X_SVG}<span>روز نہیں کھلانا</span></div></div>', 16.58, 17.44, "pop")
add("dose", f'<div class="box" style="top:400px"><div class="ur tag">صرف ایک بار</div>'
            f'<div style="background:#fff;border-radius:30px;padding:16px 56px 22px;box-shadow:0 16px 40px rgba(0,0,0,.4);'
            f'border-right:16px solid {YEL};display:flex;align-items:center;gap:34px;direction:rtl">'
            f'<span style="font-family:Lalezar;font-size:96px;color:#2E7D1E;line-height:1.3">ہر چھ مہینے میں</span>'
            f'<span style="font-family:MontBlack;font-size:120px;color:{LIME};line-height:1">1×</span></div></div>',
    17.44, 21.3, "pop")
# 6. benefits (stacked, each pops in when spoken)
ben = [("امیون سسٹم مضبوط", 21.9), ("دُم کے بال خورا پر کام", 24.3), ("اور کئی فائدے", 26.4)]
for i, (t, at) in enumerate(ben):
    add(f"ben{i + 1}", f'<div class="box" style="top:{400 + i * 150}px"><div class="row good">{V_SVG}<span>{t}</span></div></div>',
        at, 28.1, "pop")

# subtitles (Jameel Noori, cream, key words soft gold); y = centre at 0.70
subs = [
    ("آپ کے بکرے کا <b>رنگ پھیکا</b>", 0.00, 1.82), ("کیوں پڑ رہا ہے؟", 1.82, 3.44),
    ("بھائی آپ نے بھی", 3.44, 4.52), ("بکرے اور بچھڑے پالے ہوئے ہیں", 4.52, 6.20),
    ("خوراک بھی اچھی دے رہے ہیں", 6.20, 7.54), ("لیکن <b>رنگ پھیکا</b> رہتا ہے", 7.54, 8.86),
    ("<b>بال گرتے</b> ہیں", 8.86, 9.96), ("ہو سکتا ہے یہ <b>کاپر کی کمی</b> ہو", 9.96, 12.40),
    ("تو یہ ہیں <b>کاپر کیپسول</b>", 12.46, 14.82), ("وہ بھی <b>امپورٹڈ</b>", 14.82, 15.92),
    ("اور سنیں، روز نہیں کھلانا", 15.92, 17.44), ("صرف <b>چھ مہینے</b> میں ایک مرتبہ", 17.44, 20.36),
    ("بس!", 20.36, 21.30), ("امیون سسٹم <b>مضبوط</b> ہوگا", 21.38, 22.98),
    ("دُم کے پاس جو", 22.98, 23.94), ("<b>بال خورا</b> ہو رہا تھا", 23.94, 25.20), ("اُن پر بھی کام کرے گا", 25.20, 26.16),
    ("اور نجانے کیا کیا فائدے", 26.16, 27.95), ("<b>چھ مہینے</b> میں ایک بار بھائی", 28.16, 29.58),
    ("فرق خود دیکھیں", 29.58, 30.90), ("آرڈر کے لیے ابھی <b>میسج</b> کریں", 30.98, 32.46),
]
for i, (t, a, b) in enumerate(subs):
    add(f"sub{i + 1:02d}", f'<div class="box" style="top:1250px"><div class="cap">{t}</div></div>', a, b, "fade")

# 7. end card: full frame, green sunburst, jar, line + CTA
jar = (RAW / "jar-cutout.png").as_uri()
rays = ",".join(f"rgba(255,255,255,{'.10' if k % 2 else '0'}) {k * 10}deg {(k + 1) * 10}deg" for k in range(36))
end_html = (f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 46%,#9BD84E 0,#4E9A22 55%,#24560E 100%)"></div>'
            f'<div style="position:absolute;inset:-400px;background:conic-gradient(from 0deg at 50% 50%,{rays});'
            f'-webkit-mask:radial-gradient(circle,#000 30%,transparent 70%)"></div>'
            f'<div class="box" style="top:250px"><div class="ur pill" style="font-size:64px">چھ مہینے میں ایک بار،</div>'
            f'<div class="ur tag" style="font-size:104px">فرق خود دیکھیں!</div></div>'
            f'<div style="position:absolute;left:0;right:0;top:640px;display:flex;justify-content:center">'
            f'<img src="{jar}" style="height:640px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))"></div>')
add("end", end_html, 28.10, 32.46, "fade")
add("cta", f'<div class="box" style="top:1250px"><div class="ur" style="font-family:Lalezar;font-size:72px;color:#fff;background:{RED};'
           f'border-radius:999px;padding:4px 48px 10px;box-shadow:0 12px 30px rgba(0,0,0,.35)">آرڈر کے لیے ابھی میسج کریں</div></div>',
    30.98, 32.46, "pop")

job = {"width": 1080, "height": 1920, "scale": 2, "css": CSS, "fonts": fonts,
       "states": [{"file": str(WORK / f"{n}.png"), "html": h} for n, h, *_ in jobs]}
(WORK / "job.json").write_text(json.dumps(job), encoding="utf-8")
subprocess.run(["node", str(ROOT / "tools" / "htmlcaps" / "render.js"), str(WORK / "job.json")], check=True)

overlays = []
for n, h, a, b, anim in jobs:
    im = Image.open(WORK / f"{n}.png")
    bb = im.getbbox()
    if n == "end":
        bb = (0, 0, im.width, im.height)
    pad = 16 if n != "end" else 0
    bb = (max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad))
    out = RAW / f"g-{n}.png"
    im.crop(bb).save(out)
    overlays.append({"file": f"Video Edits/Raw/{P}/g-{n}.png", "start": a, "end": b,
                     "x": round((bb[0] + bb[2]) / 2 / im.width, 4), "y": round((bb[1] + bb[3]) / 2 / im.height, 4),
                     "width": round((bb[2] - bb[0]) / im.width, 4), "animation": anim, "_name": n})
(Path(__file__).resolve().parent / "work" / "graphics.json").write_text(json.dumps(overlays, ensure_ascii=False, indent=1))
print(len(overlays), "overlays")
