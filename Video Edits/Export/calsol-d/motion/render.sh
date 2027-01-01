#!/bin/bash
# Full 4K render (repo root): render.sh <scratch dir>. H.264 under 55 MB so it plays and saves on iPhone.
set -e; S="$1"; P="Video Edits/Export/calsol-d"; O="$P/calsol-d"
python3 "$P/motion/mix.py" "$S/out.wav"; rm -rf "$S/fr"; node "$P/motion/shoot.js" video "$S/fr" 25.4 4 2
IN=(-framerate 30 -i "$S/fr/%05d.jpg"); V=(-vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset slow -b:v 15500k -maxrate 30000k -bufsize 40000k -passlogfile "$S/pass")
ffmpeg -v error -y "${IN[@]}" "${V[@]}" -pass 1 -an -f null -
ffmpeg -v error -y "${IN[@]}" -i "$S/out.wav" "${V[@]}" -pass 2 -c:a aac -b:a 192k -movflags +faststart -shortest "$O.mp4"
ffmpeg -v error -y -i "$O.mp4" -vf scale=1080:-2:flags=lanczos -c:v libx264 -crf 18 -preset slow -c:a copy -movflags +faststart "$O-1080p.mp4"
ls -la "$P"/*.mp4; echo DONE
