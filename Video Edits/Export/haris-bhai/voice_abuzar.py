"""Swap the two 'Haris bhai' lines in voice-tight.wav for generated 'Abuzar bhai' lines
(voice_abuzar_tts.py, same voice as the owner's AI voice-over). Writes voice-abuzar.wav + work/warp.json."""
import json, subprocess, wave
import numpy as np
P="Video Edits/Raw/haris-bhai/"; SR=24000
def rd(f):
    b=subprocess.run(["ffmpeg","-v","error","-i",P+f,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).copy()
v=rd("voice-tight.wav")
def lvl(x):
    n=len(x)//240; r=(x[:n*240].reshape(n,240)**2).mean(1); return np.sqrt(r[r>r.max()*.01].mean())
def fade(x):
    n=int(.008*SR); r=np.linspace(0,1,n); x=x.copy(); x[:n]*=r; x[-n:]*=r[::-1]; return x
def part(x,a,b): return fade(x[int(a*SR):int(b*SR)])
d=rd("abuzar-dil.wav"); d=part(d,.10,1.86)
b=rd("abuzar-bade.wav"); b=np.concatenate([part(b,.06,1.31),part(b,1.49,2.32)])
segs=[(2.08,3.83,d),(24.735,26.31,b)]
out=[];t=0;info=[]
for a,e,x in segs:
    old=v[int(a*SR):int(e*SR)]; x=x*lvl(old)/lvl(x); x=np.clip(x,-.95,.95)
    out+= [fade(v[int(t*SR):int(a*SR)]) if t else v[:int(a*SR)], x]; info.append([a,e,len(x)/SR]); t=e
out.append(fade(v[int(t*SR):])); o=np.concatenate(out)
w=wave.open(P+"voice-abuzar.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
json.dump(info,open("Video Edits/Export/haris-bhai/work/warp.json","w")); print(len(v)/SR,"->",len(o)/SR,info)
