#!/bin/bash
# Rebuild the animal clip frames (run from the repo root).
# owner-opening.mov = the owner's own clip (scenes 1-2). Others: Pexels licence (free), videos 15921892, 11095262.
E="Video Edits/Export/fb-reel-ref/motion"; R="Video Edits/Raw/fb-reel-ref"; G="eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.7"
rm -rf "$E/clips"; mkdir -p "$E"/clips/{a1,a2,a4,a5,a6}
x(){ ffmpeg -v error -y -ss $2 -t $3 -i "$R/pexels-$1.mp4" -vf "$5,$G" -q:v 2 "$E/clips/$4/%04d.jpg"; }
# owner's clip moved DOWN by $4 px (of 2880) so the face clears the heading; the trees above are mirrored + blurred
o(){ ffmpeg -v error -y -ss $1 -t $2 -i "$R/owner-opening.mov" -filter_complex "[0]fps=30,hqdn3d=1.5:1.5:3:3,scale=1620:2880:flags=lanczos,unsharp=7:7:0.9,split=3[v][m][t];[m]crop=1620:36:0:0,scale=1620:$4,gblur=sigma=45[m1];[v]crop=1620:2880-$4:0:0[v1];[m1][v1]vstack[s];[t]crop=1620:120:0:0,gblur=sigma=30,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*(1-Y/120)'[f];[s][f]overlay=0:$4,eq=contrast=1.04:saturation=1.1:brightness=0.02" -q:v 2 "$E/clips/$3/%04d.jpg"; }
o 5.2 3.3 a1 500 &
o 1.6 2.4 a2 540 & wait
x 11095262 2.95 6.1 a4 "fps=30,crop=1460:1080:'460*(0.5-0.5*cos(PI*clip((t-1.7)/0.9,0,1)))':0,scale=2160:1598:flags=lanczos" &
x 15921892 9 1.7 a5 "fps=30,crop=1200:750:400:250,scale=1728:1080:flags=lanczos" &
x 11095262 0.2 1.7 a6 "fps=30,crop=1728:1080:96:0" & wait
