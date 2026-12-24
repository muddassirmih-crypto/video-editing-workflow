#!/bin/bash
# Rebuild the animal clip frames (run from the repo root). Sources: Pexels licence (free, no credit needed), videos 17140760, 15921892, 11095262.
E="Video Edits/Export/fb-reel-ref/motion"; R="Video Edits/Raw/fb-reel-ref"; G="eq=contrast=1.05:saturation=1.08,unsharp=5:5:0.7"
rm -rf "$E/clips"; mkdir -p "$E"/clips/{a1,a2,a4,a5,a6}
x(){ ffmpeg -v error -y -ss $2 -t $3 -i "$R/pexels-$1.mp4" -vf "$5,$G" -q:v 2 "$E/clips/$4/%04d.jpg"; }
# a1: the background holds a stranger's sign and PHONE NUMBER: blurred out, never show it
ffmpeg -v error -y -ss 0 -t 1.65 -i "$R/pexels-17140760.mp4" -filter_complex "[0]setpts=2*PTS,fps=30,crop=800:1422:0:40,format=yuv444p,split[a][b];[b]gblur=sigma=26,format=yuva444p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='255*clip((if(lt(X,372),525+14*T,470)-Y)/22,0,1)'[m];[a][m]overlay=format=yuv444,scale=1620:2880:flags=lanczos,$G" -q:v 2 "$E/clips/a1/%04d.jpg" &
x 15921892 1 2.4 a2 "fps=30,crop=530:942:720:138,scale=1620:2880:flags=lanczos" &
x 11095262 2.95 6.1 a4 "fps=30,crop=1460:1080:'460*(0.5-0.5*cos(PI*clip((t-1.7)/0.9,0,1)))':0,scale=2160:1598:flags=lanczos" &
x 15921892 9 1.7 a5 "fps=30,crop=1200:750:400:250,scale=1728:1080:flags=lanczos" &
x 11095262 0.2 1.7 a6 "fps=30,crop=1728:1080:96:0" & wait
