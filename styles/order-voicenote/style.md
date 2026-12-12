# Style: order-voicenote ("نیا آرڈر آیا!" customer-order reel)

Owner sent it 2026-12-12 as inspiration for the NEXT video ("isse seekho, inspiration lo").
Reference: TikTok @ktvet1, 25 s, 720x1280, Urdu script throughout. Sheet: `sheet.jpg`.

## Why it works
Social proof as a story: a real customer (named farm + named person + area) sends a WhatsApp voice
note ordering products → we show the order being dispatched → thank them by name. No selling lines:
the customer's own voice sells. Every new order = a new video (repeatable series).

## Story beats (25 s)
| t | beat | picture | text |
|---|------|---------|------|
| 0–2.3 | HOOK | cute animals (goat kids in straw) | small white pill "گڈاپ، دعا گرین سٹی سے" above big WHITE on RED plate "نیا آرڈر آیا!" (urdu-hook formula) |
| 2.3–6 | WHO | full-frame dark-green brand card: customer farm logo (gold ring), gold Urdu farm name (bold), subtitle "گوٹ اینڈ کیٹل فارم", yellow location pill with 📍, white name pill "حماد عباسی صاحب" (elements pop in one by one) | owner VO: "...سنیں خود کیا کہہ رہے ہیں" |
| 6–16 | VOICE NOTE | customer's farm footage (goats, hens), then close-ups of the ordered bags | WhatsApp-style voice-note bubble at top (light-green, play/pause, live waveform filling as it plays, timer 0:01→0:09, farm logo as avatar, green mic dot) with a tiny label above "حماد عباسی صاحب · وائس نوٹ"; white-box Urdu captions low-middle, product names in RED inside the caption |
| 16–22 | DISPATCH | green sunburst background, bag cutouts pop in one by one (first named, then second) | cream pill "حمودی الغفوریہ فارم کا آرڈر", big white/cream bold "آرڈر روانہ!", white pill "بٹر ملک + ہیوی گولڈ", then RED pill "حماد صاحب، شکریہ!" |
| 22–25 | END | TikTok outro (auto, not ours) | – |

## Look
- Palette: deep bottle green (#0F3B26 → #1E5A3A radial), gold (#D4AF37) for brand name/logo, cream pill
  (#F3E3B0), white pills with soft shadow, red (#D92B2B) for hook plate, product words and thank-you.
- Fonts: bold Urdu (Lalezar) for headlines/brand names, Nastaliq (Gulzar / Noto Nastaliq) for pills and
  captions. All text Urdu script (`tools/urdu_text.py`).
- Footage gets a slight dark/cinematic grade so the white boxes pop; slow push-in on each shot.
- Cards are clean, centred, lots of empty space; elements stack vertically: pill → headline → visual → pill.

## Sound
Owner's VO (intro + outro) and the customer's real voice note in the middle (ducked music under it).
Pop on each pill/cutout, whoosh into the brand card and into the dispatch card, ding/ching on "روانہ".

## To make our version (what to ask the owner for)
1. The customer's WhatsApp voice note (forward the audio / screen-record it).
2. Customer's name, farm name, area (+ farm logo if they have one; otherwise we make a simple gold monogram).
3. Video of the customer's animals or farm (or our own animal clips) + clips of the bags being packed/loaded.
4. Which products were ordered (cutouts exist for Heavy Gold, Buttery Milk etc.).
5. Owner's short VO: "X سے نیا آرڈر آیا… سنیں خود کیا کہہ رہے ہیں" / "… روانہ کر دیا، اعتماد کا شکریہ".

## Build notes
- Voice-note bubble: not a built-in widget yet. Make it as an HTML overlay rendered per frame
  (waveform bars from the real audio's RMS envelope, played part green, rest grey, timer counting) and lay it
  over the footage with `overlays`. Keep it inside the safe zone (top 12%).
- Brand + dispatch cards: `cards` / full-frame image built with urdu_text + cutouts on the sunburst.
- Vary from the reference: our accent colours from the products, different sunburst/hook layout each time,
  and 4K output as per house rules.
