#!/bin/bash
# Rebuild clip frames (run from the repo root). Bag footage is only 464 px wide: shown in a card, never full screen.
E="Video Edits/Export/heavy-gold-khurli/motion"; R="Video Edits/Raw/heavy-gold-khurli"
H="$R/Pinterest-1143562530425301438.mp4"; W="$R/Pinterest-1143562530414533179.mp4"; B="$R/bags.mov"
rm -rf "$E/clips"; mkdir -p "$E"/clips/{a1,a2,a3,a6,a7}
f(){ ffmpeg -v error -y -ss $2 -t $3 -i "$1" -vf "$5" -q:v 2 "$E/clips/$4/%04d.jpg"; }
U="fps=30,hqdn3d=1.2:1.2:3:3,scale=1620:2880:force_original_aspect_ratio=increase:flags=lanczos,crop=1620:2880,unsharp=7:7:0.8"
G="eq=contrast=1.06:saturation=1.16:brightness=0.02:gamma=1.08"
# the grazing cow is only there 12.0-14.9 s: slowed to 60 % so it lasts the whole hook
f "$H" 12.0 2.95 a1 "minterpolate=fps=50:mi_mode=mci:mc_mode=aobmc:vsbmc=1,setpts=PTS/0.6,$U,$G" &
f "$H" 15.7 3.6 a2 "$U,$G" &
f "$H" 18.6 3.9 a3 "$U,eq=contrast=1.06:saturation=1.16:brightness=0.05:gamma=1.45" &
f "$W" 11.1 3.95 a7 "crop=702:1248:9:0,$U,eq=contrast=0.97:saturation=1.2:brightness=-0.03" &
f "$B" 2.6 4.6 a6 "fps=30,hqdn3d=2:2:4:4,scale=928:1664:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.08:saturation=1.2:brightness=0.04:gamma=1.2" &
wait
for d in "$E"/clips/*; do echo "$d $(ls "$d" | wc -l)"; done
