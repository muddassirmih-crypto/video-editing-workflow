"""Tighten the generated voice-over: remove breaths/dead air, keep short natural pauses.
gaps = (quiet start, quiet end, pause to keep) in the original recording."""
import json, glob, wave
import numpy as np
P = "Video Edits/Raw/haris-bhai/"
gaps = [(0,.15,.03),(2.02,2.38,.20),(4.10,7.00,.24)  # Gulshan-e-Maymar line removed (owner: wrong destination)
 ,(9.09,9.67,.22),(10.0,10.35,.14),(11.15,11.50,.16),
 (12.35,12.88,.22),(13.54,13.68,.11),(14.37,14.70,.14),(16.86,17.47,.24),(19.16,19.56,.17),(22.17,22.96,.22),
 (23.09,23.35,.10),(24.90,25.17,.15),(26.98,27.36,.20),(29.93,30.25,.14),(30.62,31.50,.24),(32.98,33.47,.22),
 (34.34,34.81,.20)]
w = wave.open(P+"voice.wav"); sr = w.getframerate()
a = np.frombuffer(w.readframes(-1), np.int16).astype(float)
cuts = []
for s, e, k in gaps:
    # keep 60% of the pause after the word (natural decay), 40% before the next one
    cuts.append((0, e-k) if s == 0 else (s+k*.6, e-k*.4))
cuts = [c for c in cuts if c[1]-c[0] > .01]
keep, t = [], 0.0
for s, e in cuts:
    if s > t: keep.append((t, s))
    t = e
keep.append((t, len(a)/sr))
f = int(.008*sr); out = np.zeros(0)
for s, e in keep:
    x = a[int(s*sr):int(e*sr)].copy(); r = np.linspace(0, 1, f)
    x[:f] *= r; x[-f:] *= r[::-1]
    out = np.concatenate([out, x])
o = wave.open(P+"voice-tight.wav", "wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
o.writeframes(out.astype(np.int16).tobytes()); o.close()
def m(t):
    n = 0
    for s, e in keep:
        if t < s: return n
        if t <= e: return n+t-s
        n += e-s
    return n
print("length", len(a)/sr, "->", len(out)/sr)
json.dump(keep, open("Video Edits/Export/haris-bhai/work/keep.json","w"))
