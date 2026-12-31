#!/bin/bash
# Full 4K render (repo root): render.sh <scratch dir>
set -e; S="$1"; P="Video Edits/Export/heavy-gold-khurli"; O="$P/heavy-gold-khurli"
python3 "$P/motion/build.py"; python3 "$P/motion/mix.py" "$S/out.wav"; rm -rf "$S/fr"
node "$P/motion/shoot.js" video "$S/fr" 31.2 4 2
V="format=yuv420p"
ffmpeg -v error -y -framerate 30 -i "$S/fr/%05d.jpg" -i "$S/out.wav" -vf "scale=out_color_matrix=bt709:out_range=tv,$V" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -crf 17 -preset medium -c:a aac -b:a 256k -movflags +faststart -shortest "$O.mp4"
ffmpeg -v error -y -i "$O.mp4" -vf scale=1080:-2:flags=lanczos -c:v libx264 -crf 17 -preset slow -c:a copy -movflags +faststart "$O-1080p.mp4"
ls -la "$P"/*.mp4; echo DONE
