# Motion graphics & video animation (owner, 2026-12-06)

The owner now wants videos with this kind of motion graphics / video animation. No shop or brand
details on screen (no "Khyber Traders", no KT footer, no shop name): the owner has no shop.

## Pipeline (every video)
1. Hear first: faster-whisper `small` int8, language `ur`, word timestamps, `initial_prompt` with names/products.
   Watch clips via frame sheets.
2. Voice: cut silences > 0.2 s (keep ~0.07 s), atempo 1.03–1.06, loudnorm -15 LUFS. Sync every graphic to the
   spoken word. A customer's own voice: keep it, afftdn noise reduction, loudnorm -14.
3. Footage at 4K (2160x3840), grade `eq=contrast=1.12:saturation=1.35:brightness=0.015:gamma=0.97` + unsharp.
   Skip shaky/blurred parts. Low-res clips go in a card on the grid, never full-bleed.
4. Motion graphics: HTML timeline (1080x1920, `window.setT(t)`), Playwright at device_scale_factor=2 → 4K frames,
   30 fps (launch chromium with `executable_path='/opt/pw-browsers/chromium'`). Light grey grid + vignette, blur-in
   words, back-ease pops, slide-in footage cards, white flash on cuts, pack cutouts with expanding rings, simple
   graphs / meters / counters, check badges. Max 2 text elements at once, no clutter, no cartoon icons.
5. Box/pill colours = the product's own pack colours. Use product mockups for packs; never rebuild a pack from frames.
6. SFX, no music: pop per text, whoosh on cuts, impact on key words, ding at the end; alimiter; no silent gaps.
7. Encode H.264 CRF 14 yuv420p faststart → iPhone copy (deliver) → WhatsApp copy (1080x1920). Check 8 frames.
8. Always deliver: WhatsApp file + iPhone file + 1080x1920 JPG thumbnail.

## On-screen text
- Urdu in Jameel Noori Nastaleeq, one key word in Aslam; English in brackets after hard words: جیر میلا (Placenta).
- No phone numbers / prices in normal videos. Claims only from the label, soft words ("مددگار"). No religious words in sales copy.
- Footage that isn't the featured person's animals: small line "Random photo for example".
- Never show a helper or bystander as if they were the customer being quoted.

## Voice scripts (Google AI Studio, voice Sadachbia)
One copy-paste block: a "Style:" line in English, then the Urdu script with FULL diacritics and English emotion
tags in [brackets]. Hard-hitting hook first (customer quote, "رُکو رُکو!", a number). "ہیٹ پر آتی ہے", not "گرمی". 15–25 s.

## Captions for posting
TikTok: hashtags only. Facebook: Urdu caption + hashtags in one block. Never the words medicine, disease, worm,
poison, liver, dose, capsule.

## Inspiration styles (use a touch of one or two in every video, vary them)
- **Solution Wagon:** grid background, mixed-weight kinetic words, one word in a black box, blur-in per word.
- **Red Bull motion graphic:** grey gradient, product with a colour ribbon, dashed-circle badges, footage-card payoff.
- **Phone carousel:** pastel set, tilted phone, products slide in, screen + headline change colour per product.
- **"Attention is expensive":** gauge needle, red viewfinder corners, countdown ring, teal hexagon icons with labels,
  red / outline stacking pills.
- **Flat-illustration explainer:** colour-band wipes, numbered dashed timeline, flipping calendar, check badges.
- **Naat captions:** deep maroon bg, huge muted-pink Roman word behind, white Nastaliq written in word by word,
  small signature; proper honorifics (ﷺ، رحمۃ اللہ علیہ). Only public-domain kalam (e.g. Ala Hazrat).
