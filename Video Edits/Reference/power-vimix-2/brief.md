# Brief / ہدایات

> یہ فائل بھریں اور Claude سے کہیں: "یہ پروجیکٹ شروع کرو"۔
> جو بات معلوم نہ ہو، خالی چھوڑ دیں۔ Claude پوچھ لے گا۔

## 1. ویڈیو کس لیے ہے؟
- پلیٹ فارم (Instagram Reel / YouTube Short / TikTok / YouTube / Facebook):
- سائز (9:16 عمودی / 16:9 افقی / 1:1 مربع):
- کل لمبائی (مثلاً 30 سیکنڈ):

## 2. انسپریشن (Reference)
- `Reference/power-vimix-2/` میں رکھی ویڈیوز کے نام:
- ان میں کیا پسند ہے؟ (کٹنگ کی رفتار، کیپشن کا انداز، ٹرانزیشن، رنگ، میوزک، ہُک...)
- کیا **نہیں** چاہیے؟

## 3. اصل فوٹیج (Raw)
- `Raw/power-vimix-2/` میں رکھی فائلیں اور ہر ایک میں کیا ہے:
- کوئی خاص حصہ ضرور رکھنا ہے؟ (فائل کا نام + وقت، مثلاً `clip2.mp4 0:45–0:52`)
- کوئی حصہ بالکل نہیں رکھنا؟

## 4. کہانی / ترتیب
- شروع (پہلے 2–3 سیکنڈ کا ہُک):
- درمیان:
- آخر (کال ٹو ایکشن، لوگو، "Follow کریں" وغیرہ):

## 5. ٹیکسٹ اور کیپشن
- آواز سے خودکار کیپشن چاہییں؟ (ہاں / نہیں) — زبان (اردو / انگریزی / رومن اردو):
- کیپشن کا انداز (ایک وقت میں کتنے لفظ، رنگ، بولا جانے والا لفظ نمایاں ہو؟):
- اسکرین پر کوئی ٹائٹل یا ٹیکسٹ:
- فونٹ (`fonts/` میں موجود فونٹ کا نام):

## 6. آڈیو
- بیک گراؤنڈ میوزک فائل (`Raw/power-vimix-2/` میں رکھیں):
- میوزک کتنا اونچا ہو؟ بولنے پر دھیما ہو جائے؟
- اصل آواز رکھنی ہے یا خاموش کرنی ہے؟

## 7. اور کچھ
- رنگ / لُک (گرم، ٹھنڈا، زیادہ رنگین، سیاہ و سفید...):
- لوگو یا واٹر مارک:
- آخری تاریخ:

## Owner 2026-12-22
- Raw clip1-3 (.mov, 474x850): sent by the customer, Salman Goat Farm; to be edited. City not stated: do not write one.
- power-vimix-bag.jpg: bag image to put on the video (clean cutout exists: Raw/power-vimix/power-vimix-mockup-cutout.png if still present).
- inspiration.mp4: owner's earlier Claude-edited TikTok (Addi's Goats), for style only. Structure: 0-1.9 s hook (yellow + red
  plate) > product + bag + "5 kilo" badge > ingredient chips ticking in > feeding caption (white/yellow Lalezar) >
  farm name + compliment > blue sunburst end card (bag, chips, yellow CTA).
- 3 headings sent (heading-options.jpg); waiting for the owner's pick. Hook frame: clip2 at 9.3 s.
- Owner: use Noori Nastaleeq for the Urdu text of this video (presets noori-white on red, noori-ink on yellow).
- Customer clips have no usable speech; the inspiration has a voice-over. Asked: owner's voice note or AI voice.
- Owner picked heading 3 (بکرے دانہ چھوڑ دیتے ہیں؟ / یہ ملا کر دیکھیں!). Voice-over still open.
- Owner: do NOT use the Khyber Traders logo bag; use only the bag they sent (Raw/power-vimix-2/power-vimix-bag.jpg).
- Owner takes the voice-over script (copy-paste, strong emotional male delivery) and opens with: what is in the goats' feed that they pounce on it? Details from the inspiration. Wait for their voice file, then time the edit to it.

Voice script v1:
رکو بھائی! بکروں کے دانے میں ایسا کیا ملا دیا، کہ بکرے دانے پر ٹوٹ پڑے؟
یہ ہے پاور وی مکس! پانچ کلو کا پیک۔
وٹامنز، منرلز، ییسٹ، بایوٹن اور ٹاکسن بائنڈر، سب ایک ہی پاؤڈر میں!
اور اوپر سے ونیلا فلیور! دانہ ڈالتے ہی بکرے لپک کے کھاتے ہیں۔
یقین نہیں آتا؟ سلمان گوٹ فارم کے بکرے خود دیکھ لو!
پاور وی مکس۔ اپنے بکروں کو بھی دو، بھائی!
- Owner sent the voice-over (Raw voice.wav, AI voice of script v1); tightened to 22.6 s. Storyboard sent, waiting for OK.
  `build_edit.py draft` = small fast storyboard; without `draft` = 4K edit.json for the final.
- Owner OK'd the storyboard; original clip sound must be OFF (noise). Final = voice-over + SFX only.
