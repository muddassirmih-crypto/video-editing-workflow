# Style: golden-grade (colour only)
From the owner's Power Vimix "kam bakre walon ke liye" reel (2026-12-25): "is tarah color grading kar dein".
Creamy whites, golden mids, deep blacks, violet print corrected to royal blue, dark shade at the bottom for text.
`make_lut.py` -> golden.cube, `make_mask.py` -> mask.png, then `filter.txt` as ffmpeg -filter_complex_script
(input 0 = iPhone HLG clip, input 1 = mask looped, cwd holds golden.cube). For SDR clips drop the zscale/tonemap part.

v2 (owner: first version was too bright / too strong): bag whites sit around luma 180, softer gold. Keep it this subtle.
