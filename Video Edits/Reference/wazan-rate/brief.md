# wazan-rate (Heavy Gold, qurbani animals)
- Voice: owner's AI Studio audio (script copied from his first Heavy Gold AI video). The file stops at 25.26 s in the middle of
  "doodh bhi"; "gosht bhi" is not spoken. Owner asked to re-send the last line.
- Hook (owner): small yellow strip "قربانی والے جانوروں کا" above the red plate "وزن ہے تو ریٹ ہے!".
- Footage: Heavy Gold bag (IMG_0087) + 2 Pinterest clips (pin.it/13kZd6nt6, pin.it/3Ahtr9N9C). ANIMALS ONLY, no people.
- Motion graphics must differ from the first video (no blue background, bar charts, emoji rows).
- Grade: bag clip richer but NOT brighter.

## Grading (work/graded, made with ffmpeg, x264 crf 12, BT.709 tags)
- bag (HLG source): setparams=color_trc=bt709:color_primaries=bt2020:colorspace=bt2020nc:range=tv,format=yuv420p10le,colorspace=all=bt709:format=yuv420p,
  eq=contrast=1.09:saturation=1.10:gamma=0.90,curves=master='0/0 0.25/0.215 0.5/0.49 0.8/0.80 1/0.985',colorbalance=bs=0.03:rh=0.006
- herd (13kZd6nt6): hqdn3d=1:1:2:2,eq=contrast=1.06:saturation=1.1:gamma=0.97,colorbalance=rm=0.03:bm=-0.03:rh=0.02:bh=-0.02
- cow (3Ahtr9N9C): hqdn3d=1:1:2:2,eq=contrast=1.14:saturation=1.08:gamma=0.90,colorbalance=rm=0.05:gm=-0.02:bm=-0.04:rh=0.03:bh=-0.03
- voice.wav: voice.m4a with afade=t=out:st=25.2:d=0.05,apad=whole_dur=30
