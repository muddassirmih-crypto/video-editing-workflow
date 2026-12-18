import json
from pathlib import Path
H = Path(__file__).resolve().parent
ov = json.loads((H / "work/graphics.json").read_text())
for o in ov: o.pop("_name", None)
G = "Video Edits/Export/copper-capsule/work/clip1-graded.mp4"
def s(src, a, b, d, **k): return {"src": src, "in": a, "out": b, "mute": True, "description": d, **k}
shots = [
  s("clip4.mov", 0.0, 3.44, "Hook: goat kids on straw, heading 'اچھی خوراک، پھر بھی / رنگ پھیکا؟'", motion={"type": "zoom_in", "amount": 0.08}),
  s("clip2.mov", 3.0, 5.76, "Calf running in the field (bakre aur bachhre)", motion={"type": "zoom_in", "amount": 0.05}),
  s("clip3.mov", 1.0, 4.76, "Pinkish calf, dull coat: problem card (رنگ پھیکا / بال گرنا)", motion={"type": "zoom_in", "amount": 0.07}),
  s("clip2.mov", 6.4, 8.9, "Calf close-up: cause 'کاپر کی کمی'", motion={"type": "zoom_in", "amount": 0.05}),
  s(G, 0.5, 4.04, "COPPRAID jar in hand (graded: more colour + contrast, same brightness), name + 'امپورٹڈ'", zoom=1.12, focus_y=0.62, motion={"type": "zoom_in", "amount": 0.04}),
  s("clip5.mov", 0.0, 5.3, "Brahman bull: 'روز نہیں' then 'ہر چھ مہینے میں 1×' card", motion={"type": "zoom_in", "amount": 0.06}),
  s("clip6.mov", 0.0, 3.9, "Bull walking towards camera: benefit 1 'امیون سسٹم مضبوط'", motion={"type": "zoom_in", "amount": 0.05}),
  s("clip2.mov", 9.1, 12.0, "Calves: benefits 2-3", motion={"type": "zoom_in", "amount": 0.05}),
  s("clip5.mov", 6.0, 10.36, "Under the green end card: jar, 'چھ مہینے میں ایک بار، فرق خود دیکھیں!' + CTA"),
]
edit = {
  "project": "copper-capsule", "style": "bold-clean", "title": "COPPRAID copper capsule",
  "summary": "Pain-first TikTok: dull coat + hair loss in goats/calves -> maybe copper deficiency -> imported COPPRAID copper capsule, only once in 6 months -> benefits -> green end card with the jar + order CTA.",
  "reference_notes": "Hepta Sef reference: full-frame animals, white label pill + white-on-red plate hook, dark problem card with red X rows, green-check benefit rows, yellow tag + white dose card, green sunburst product ending. Owner: Jameel Noori captions in a soft colour (warm cream, soft-gold key words); product clip: more colour/contrast, NOT brighter.",
  "output": {"width": 2160, "height": 3840, "fps": 30, "fit": "crop"},
  "shots": shots, "captions": False,
  "music": {"file": "voiceover.wav", "volume": 1.0, "duck": False, "fade_in": 0, "fade_out": 0.3},
  "overlays": ov,
  "look": {"contrast": 1.1, "saturation": 1.18, "cinematic": 0.5, "denoise": 0.5, "sharpen": 0.6, "vignette": 0.35, "grain": 2},
  "effects": [{"type": "light_leak", "at": 0.0, "dur": 0.8, "color": "#FFC93C"}, {"type": "blur_whip", "at": 12.4, "dur": 0.15}, {"type": "blur_whip", "at": 28.05, "dur": 0.15}],
  "sfx_bank": "pro",
  "sfx": [{"sound": "impact", "at": 0.0, "volume": 0.3}, {"sound": "whoosh_fast", "at": 0.05, "volume": 0.2},
          {"sound": "pop", "at": 8.0, "volume": 0.2}, {"sound": "glitch", "at": 10.9, "volume": 0.14},
          {"sound": "whoosh", "at": 12.38, "volume": 0.22}, {"sound": "ching", "at": 13.7, "volume": 0.2},
          {"sound": "pop", "at": 15.2, "volume": 0.2}, {"sound": "pop", "at": 16.58, "volume": 0.18},
          {"sound": "ding", "at": 17.44, "volume": 0.22}, {"sound": "pop", "at": 21.9, "volume": 0.18},
          {"sound": "pop", "at": 24.3, "volume": 0.18}, {"sound": "pop", "at": 26.4, "volume": 0.18},
          {"sound": "whoosh", "at": 28.0, "volume": 0.22}, {"sound": "swoosh_up", "at": 30.95, "volume": 0.16}],
  "fade": {"out": 0.3}, "loudness": -14,
}
(H / "edit.json").write_text(json.dumps(edit, ensure_ascii=False, indent=1))
