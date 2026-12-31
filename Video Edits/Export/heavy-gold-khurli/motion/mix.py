"""Voice + SFX -> out.wav (run from the repo root). SFX (sound, peak time, volume)."""
import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,"tools"); import sfx
SR,D=48000,31.2
V="Video Edits/Raw/heavy-gold-khurli/voice.m4a"
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
I,W,P,N="impact/punch","whoosh_fast/crisp","pro_pop/bloop","pro_notify/ding_1822"
CUES=[(I,.05,.4),(I,3.6,.3),(W,4.95,.35),(P,5.5,.4),(W,8.08,.35),(W,8.75,.3),(N,10.6,.25),(W,11.15,.4),(I,11.4,.4),(W,12.2,.35),(P,13.6,.4),
(P,15.18,.4),(P,16.47,.4),(P,17.95,.4),(W,19.24,.4),(P,20.02,.35),(P,20.19,.35),(P,20.36,.35),(P,20.53,.35),(N,20.7,.28),
(W,22.47,.4),(P,23.2,.35),(P,24.62,.4),(N,25.0,.22),(W,25.85,.4),(I,28.72,.7),(N,29.5,.3)]
bus=np.zeros(int(SR*D),np.float32)
for n,at,v in CUES:
    w=load(sfx.earshot_render(n)); w=w[:int(1.4*SR)]; w=w*np.minimum(1,np.linspace(6,0,len(w))); w=w/np.abs(w).max()*v*.6
    i=max(0,int(at*SR)-int(np.abs(w).argmax())); bus[i:i+len(w)]+=w[:len(bus)-i]
v=load(V)[:int(28.12*SR)]; v[-1920:]*=np.linspace(1,0,1920); v=v/np.abs(v).max()*.85; bus[:len(v)]+=v
sf.write(sys.argv[1]+".raw.wav",bus,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",sys.argv[1]+".raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-ac","2",sys.argv[1]],check=True)
