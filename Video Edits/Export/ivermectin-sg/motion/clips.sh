#!/bin/bash
# Rebuild clip frames (run from repo root). box-bottle.mov: only 0-3.0 s and 12.0-17.1 s (owner: never the unboxing).
E="Video Edits/Export/ivermectin-sg/motion"; R="Video Edits/Raw/ivermectin-sg"; G="eq=contrast=1.05:saturation=1.1:brightness=0.02"
rm -rf "$E/clips"; mkdir -p "$E"/clips/{a1,a2,a3,a5,a6}
U="fps=30,hqdn3d=1.5:1.5:3:3,scale=1620:2880:flags=lanczos,unsharp=7:7:0.8"
f(){ ffmpeg -v error -y -ss $2 -t $3 -i "$R/$1" -vf "$U,$5" -q:v 2 "$E/clips/$4/%04d.jpg"; }
P="eq=contrast=1.08:saturation=1.14:brightness=0.05:gamma=1.22"
# calf moved down 620 px so the face clears the heading; trees above are mirrored + blurred
D=620
ffmpeg -v error -y -ss 0 -t 3.4 -i "$R/brahman-calf.mov" -filter_complex "[0]$U,split=3[v][m][t];[m]crop=1620:36:0:0,scale=1620:$D,gblur=sigma=160:steps=3[m1];[v]crop=1620:2880-$D:0:0[v1];[m1][v1]vstack[s];[t]crop=1620:520:0:0,gblur=sigma=110:steps=3,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*(1-Y/520)'[f];[s][f]overlay=0:$D,$G" -q:v 2 "$E/clips/a1/%04d.jpg" &
f goat-kids.mov 0.5 3 a2 "$G" &
f box-bottle.mov 1.1 1.9 a3 "$P" &
wait
f brahman-calf.mov 6.2 3.8 a5 "$G" &
f box-bottle.mov 12.4 3.9 a6 "$P" & wait
