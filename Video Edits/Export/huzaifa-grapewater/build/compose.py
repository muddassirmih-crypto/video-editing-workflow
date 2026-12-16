#!/usr/bin/env python3
"""huzaifa-grapewater: composite plates + footage window + graphics frames + voice + SFX.
usage: python3 compose.py <scale 1|2> <workdir> <out.mp4> [crf]
"""
import subprocess, sys, os
S = int(sys.argv[1]); W = sys.argv[2]; OUT = sys.argv[3]; CRF = sys.argv[4] if len(sys.argv) > 4 else "20"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.normpath(os.path.join(HERE, "../../../Raw/huzaifa-grapewater"))
SFX = os.path.join(os.path.dirname(W.rstrip("/")), "sfx")
FPS, DUR = 30, 21.6
WX, WY, WW, WH = 90 * S, 600 * S, 900 * S, 1100 * S
CW, CH = 1080 * S, 1920 * S
GRADE = ("eq=contrast=1.08:saturation=1.12:gamma=0.98:brightness=0.005,"
         "curves=all='0/0 0.25/0.23 0.5/0.5 0.75/0.77 1/1',colorbalance=rm=0.02:bm=-0.01,unsharp=5:5:0.4")

def cover(z=1.0):
    return (f"scale={WW}*{z}:{WH}*{z}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={WW}:{WH},setsar=1,fps={FPS},format=yuv420p")

def plate_zoom(d, z0, z1):
    n = int(round(d * FPS))
    return (f"crop={WW}:{WH}:{WX}:{WY},scale={WW*2}:{WH*2}:flags=lanczos,"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={WW}x{WH}:fps={FPS},"
            f"trim=duration={d},setsar=1,format=yuv420p")

GOAT = f"{RAW}/goats-1.mov"
pp = f"{W}/goat_pp.mp4"
if not os.path.exists(pp):
    subprocess.run(["ffmpeg","-v","error","-y","-i",GOAT,"-filter_complex","[0:v]fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1:a=0[v]","-map","[v]","-an","-c:v","libx264","-crf","12","-preset","fast",pp],check=True)
def goat(out, w, h, sigma, bright):
    if os.path.exists(out): return
    subprocess.run(["ffmpeg","-v","error","-y","-stream_loop","3","-i",pp,"-vf",
        f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},gblur=sigma={sigma},eq=brightness={bright}:saturation=1.05,{GRADE},fps={FPS},format=yuv420p",
        "-t",str(DUR),"-an","-c:v","libx264","-crf","14","-preset","fast",out],check=True)
goat(f"{W}/goat_bg.mp4", CW, CH, 7*S, -0.06)
goat(f"{W}/goat_win.mp4", WW, WH, 4*S, -0.06)

inputs = [
    f"{RAW}/huzaifa-roof.mov",          # 0
    f"{RAW}/animal-drinking.mp4",       # 1
    f"{W}/sun.png", f"{W}/dark.png",   # 2,3
    f"{W}/bg.png", f"{W}/mask.png",    # 4,5
    f"{RAW}/voice.wav",                # 6
    f"{W}/goat_bg.mp4", f"{W}/goat_win.mp4",  # 8,9 (after ov=7)
]
args = ["ffmpeg", "-v", "error", "-y"]
for i, f in enumerate(inputs):
    if i in (2, 3, 4, 5):
        args += ["-loop", "1", "-t", str(DUR), "-i", f]
    else:
        args += ["-i", f]
args += ["-framerate", str(FPS), "-i", f"{W}/ov/f%04d.png"]  # 9

sfx = [  # (file, at, vol)
    ("impact_punch", 0.0, 0.45), ("whoosh_fast_crisp", 2.05, 0.35), ("pop_2", 3.22, 0.45),
    ("swish_soft", 4.2, 0.35), ("ui_pop_soft", 5.8, 0.45), ("whoosh_fast_tight", 6.9, 0.4),
    ("pop_0", 9.44, 0.3), ("pop_1", 9.62, 0.3), ("pop_3", 9.80, 0.3), ("pop_4", 9.98, 0.3),
    ("whoosh_fast_whip", 10.33, 0.4), ("swish_bright", 11.78, 0.35), ("notify_mid_wood", 12.94, 0.45),
    ("notify_mid_wood", 15.36, 0.45), ("ui_pop_boop", 16.46, 0.4), ("ui_pop_boop", 17.02, 0.4),
    ("ui_pop_boop", 17.78, 0.4), ("notify_m2", 18.2, 0.4), ("whoosh_big_thump_airy", 18.88, 0.45),
    ("impact_swell", 20.06, 0.35),
]
for f, _, _ in sfx:
    args += ["-i", f"{SFX}/{f}.wav"]  # 10+

h = DUR
fc = []
fc.append(f"[0:v]setpts=PTS*{6.96/5.165:.5f},{GRADE},{cover()},trim=duration=6.96,setpts=PTS-STARTPTS[s1]")
fc.append(f"[2:v]format=rgba,{plate_zoom(3.42, 1.0, 1.08).replace('format=yuv420p','format=rgba')}[c2]")
fc.append(f"[8:v]trim=6.96:10.38,setpts=PTS-STARTPTS[g2];[g2][c2]overlay=0:0,format=yuv420p[s2]")
fc.append(f"[0:v]trim=1.2:4.0,setpts=PTS-STARTPTS,reverse,setpts=PTS*{1.44/2.8:.5f},{GRADE},{cover(1.25)},trim=duration=1.44,setpts=PTS-STARTPTS[s3]")
fc.append(f"[1:v]trim=0.3:5.0,setpts=PTS-STARTPTS,{GRADE},{cover(1.04)},trim=duration=4.64,setpts=PTS-STARTPTS[s4]")
fc.append(f"[3:v]crop={WW}:{WH}:{WX}:{WY},trim=duration=2.48,fps={FPS},setsar=1,format=yuv420p[s5]")
fc.append(f"[2:v]format=rgba,{plate_zoom(DUR-18.94, 1.08, 1.0).replace('format=yuv420p','format=rgba')}[c6]")
fc.append(f"[8:v]trim=18.94:{DUR},setpts=PTS-STARTPTS[g6];[g6][c6]overlay=0:0,format=yuv420p[s6]")
fc.append("[s1][s2][s3][s4][s5][s6]concat=n=6:v=1:a=0,format=yuv420p[win]")
fc.append(f"color=black:s={CW}x{CH}:r={FPS}:d={DUR}[blk];[blk][win]overlay={WX}:{WY}:shortest=1,format=rgba[wf]")
fc.append(f"[5:v]format=gray,fps={FPS}[m];[wf][m]alphamerge[wa]")
fc.append(f"[4:v]fps={FPS},format=rgba[sh];[7:v]format=rgba[gb];[gb][sh]overlay=0:0[bgv];[bgv][wa]overlay=0:0[base]")
fc.append(f"[9:v]format=rgba[ov];[base][ov]overlay=0:0:eof_action=pass,trim=duration={DUR},format=yuv420p[v]")
amix = ["[6:a]aresample=48000,apad,atrim=0:%s[va]" % DUR]
labels = ["[va]"]
for k, (f, at, vol) in enumerate(sfx):
    ms = int(at * 1000)
    amix.append(f"[{10+k}:a]aresample=48000,volume={vol},adelay={ms}|{ms}[x{k}]")
    labels.append(f"[x{k}]")
amix.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=first,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
args += ["-filter_complex", ";".join(fc + amix), "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-preset", "slow" if S > 1 else "medium", "-crf", CRF, "-pix_fmt", "yuv420p",
         "-r", str(FPS), "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", "-t", str(DUR), OUT]
subprocess.run(args, check=True)
print("wrote", OUT)
