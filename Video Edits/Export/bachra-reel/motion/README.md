Side bag + white caption plates (copied from the Ivermectin SG reel). Rebuild, from the repo root:
1. `tools/render.py edit.json` gives the base (no captions).  2. `node motion/layer.js <dir> 33`
3. `ffmpeg -i base.mp4 -f concat -safe 0 -i <dir>/list.txt -filter_complex "[1:v]fps=30,format=rgba[l];[0:v][l]overlay=0:0:eof_action=repeat,format=yuv420p" -map 0:a -c:a copy -crf 17 out.mp4`
