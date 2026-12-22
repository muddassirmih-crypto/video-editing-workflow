"""Tighten the owner's voice-over and build edit.json around it. Run from the repo root."""
import json, subprocess, sys, wave
import numpy as np
R='Video Edits/Raw/power-vimix-2/'; E='Video Edits/Export/power-vimix-2/'
w=wave.open(R+'voice.wav'); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)
TEMPO=1.07
# (pause start, pause end, pause to keep)
P=[(3.236,3.501,.14),(4.894,5.709,.30),(9.207,9.675,.20),(14.089,14.434,.18),(15.643,16.130,.20),(17.410,17.814,.18),(19.880,20.575,.26),(21.337,21.608,.18),(23.650,24.502,.30),(25.394,25.700,.18)]
cuts=[(s+k/2,e-k/2) for s,e,k in P]
def m(t): return (t-sum(min(max(t-c0,0),c1-c0) for c0,c1 in cuts))/TEMPO
out=None; pos=0; f=int(.012*sr); ramp=np.linspace(0,1,f)
for c0,c1 in cuts+[(len(a)/sr,)*2]:
    seg=a[int(pos*sr):int(c0*sr)].copy(); pos=c1
    if out is None: out=seg
    else:
        out[-f:]*=ramp[::-1]; seg[:f]*=ramp; out=np.concatenate([out,seg])
with wave.open(E+'work/tight.wav','wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(sr);o.writeframes(out.clip(-32768,32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',E+'work/tight.wav','-af',f'atempo={TEMPO}','-ar','48000',R+'voice-tight.wav'],check=True)
fr=lambda t: round(t*30)/30
B=fr(m(5.70)-.06); C=fr(m(9.67)-.08); D=fr(m(16.13)-.06); D2=fr(m(17.81)-.06); F=fr(m(20.57)-.08); F2=fr(m(22.80)); G=fr(m(24.50)-.10); END=fr(m(26.95)+.9)
shots=[]
def shot(src,start,dur,desc,speed=1.0,motion='zoom_in',amt=.05,**k):
    shots.append(dict(src=src,**{'in':round(start,3),'out':round(start+dur*speed,3)},speed=speed,volume=.22,description=desc,motion=dict(type=motion,amount=amt),**k))
shot('clip2.mov',9.2,2.3,'Hook: the whole herd on the feed')
shot('clip3.mov',17.3,B-2.3,'Hook: white goat head-down in the trough',.9)
bs=1.3
shot('clip1.mov',.35,bs,'The real Power Vimix bag, feed being mixed')
shot('clip1.mov',4.9,C-B-bs,'Bag close, goat already eating')
cs=fr(m(13.02))-C
shot('clip1.mov',1.45,cs,'Mixing the powder in by hand (ingredients tick in)',min(1,3.1/cs))
shot('clip2.mov',3.75,D-C-cs,'Goats crowd in while it is mixed',min(1,2.0/(D-C-cs)))
shot('clip3.mov',8.3,D2-D,'Goats at the trough (vanilla)')
shot('clip2.mov',6.9,F-D2,'They pounce on the feed')
shot('clip3.mov',11.95,F2-F,'Salman Goat Farm board',min(1,1.0/(F2-F)))
shot('clip3.mov',15.3,G-F2,'The herd from the other side',motion='zoom_out')
shot('clip2.mov',11.2,END-G,'(end card covers this)',min(1,1.4/(END-G)))
ov=[]
def o(f,s,e,x,y,wd,an='pop'): ov.append(dict(file=f,start=round(s,3),end=round(e,3),x=x,y=y,width=wd,animation=an))
o('urdu-h3a.png',0,B,.5,.143,.58,'none'); o('urdu-h3b.png',0,B,.5,.232,.80,'none')
o('g-name.png',m(6.46),C,.5,.17,.66); o('power-vimix-bag-cutout.png',m(6.9),C,.72,.41,.34,'rise'); o('g-kg.png',m(8.05),C,.20,.33,.22)
for n,t,x,y,wd in (('vit',9.75,.665,.50,.40),('min',10.70,.275,.50,.40),('yeast',11.40,.665,.565,.40),('bio',12.12,.275,.565,.40),('tox',12.97,.47,.63,.79)): o(f'g-{n}.png',m(t),D,x,y,wd)
o('g-all.png',m(14.43),D,.5,.17,.72)
o('g-van.png',m(16.34),D2,.5,.17,.68)
o('g-feed1.png',m(17.81),F,.5,.155,.50); o('g-feed2.png',m(19.0),F,.5,.235,.82)
o('g-farm.png',m(21.6),G,.47,.66,.72)
o('g-endbg.png',G,END,.5,.5,1.0,'none'); o('g-name.png',G,END,.5,.15,.70); o('power-vimix-bag-cutout.png',G+.1,END,.5,.445,.46,'rise'); o('g-kg.png',G+.5,END,.19,.30,.22); o('g-cta.png',m(25.7),END,.5,.71,.74)
sx=[dict(file='voice-tight.wav',at=0,volume=1.0)]
def s(n,t,v): sx.append(dict(sound=n,at=round(max(t,0),3),volume=v))
s('impact',0,.38); s('whoosh_fast',2.2,.22); s('whoosh',B-.1,.32); s('swoosh_up',m(6.9),.26); s('ding',m(8.05),.24)
for t in (9.75,10.70,11.40,12.12,12.97): s('pop',m(t),.26)
s('impact',m(14.43),.26); s('whoosh_fast',D-.08,.24); s('pop',m(16.34),.24); s('whoosh_fast',D2-.08,.22); s('swoosh_up',m(19.0),.24); s('whoosh',F-.1,.28); s('riser',G-.9,.14); s('boom',G,.36); s('ching',m(25.7),.26)
json.dump(dict(project='power-vimix-2',style='bold-clean',title='Power V-Mix x Salman Goat Farm',
 summary='Goats leave their feed? Mix this in. Customer footage from Salman Goat Farm, owner voice-over, Noori Nastaleeq text, clean 5 kg bag.',
 reference_notes='From the inspiration: yellow+red hook, product + 5 kilo badge, ingredient chips on the word, farm name, blue sunburst end card.',
 shots=shots,output=dict(width=720,height=1280,fps=30,fit='crop') if 'draft' in sys.argv else dict(width=2160,height=3840,fps=30,fit='crop'),captions=False,overlays=ov,sfx=sx,sfx_bank='pro',loudness=-14,
 look=dict(cinematic=.5,contrast=1.05,saturation=1.18,brightness=.03,warmth=.03,denoise=.8,sharpen=.7,vignette=.35,grain=1)),open(E+'edit.json','w'),ensure_ascii=False,indent=1)
print('B C D D2 F F2 G END',B,C,D,D2,F,F2,G,END); print(*[(x['src'],x['in'],x['out'],round(x['speed'],2)) for x in shots],sep='\n')
