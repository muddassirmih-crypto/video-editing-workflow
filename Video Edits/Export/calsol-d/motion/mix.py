"""Voice + SFX -> wav (run from the repo root): mix.py out.wav. SFX = (sound, peak time, volume)."""
import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,"tools"); import sfx
SR,D=48000,25.4
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
I,W,P,N="impact/punch","whoosh_fast/crisp","pro_pop/bloop","pro_notify/ding_1822"
CUES=[(I,.05,.4),(P,2.45,.35),(W,3.6,.42),(I,4.0,.35),(P,5.5,.4),(P,6.06,.4),
(W,8.4,.38),(I,9.45,.42),(W,11.5,.34),(P,11.7,.3),(P,13.95,.38),(W,15.48,.38),(I,16.2,.4),(W,18.5,.3),(P,18.65,.3),(P,19.5,.38),
(W,21.1,.42),(I,21.5,.35),(P,22.9,.45),(I,23.92,.6),(N,24.6,.28)]
bus=np.zeros(int(SR*D),np.float32)
for n,at,v in CUES:
    w=load(sfx.earshot_render(n))[:int(1.4*SR)]; w=w*np.minimum(1,np.linspace(6,0,len(w))); w=w/np.abs(w).max()*v*.6
    i=max(0,int(at*SR)-int(np.abs(w).argmax())); bus[i:i+len(w)]+=w[:len(bus)-i]
v=load("Video Edits/Raw/calsol-d/voice.m4a"); v=v/np.abs(v).max()*.85; bus[:len(v)]+=v
t=sys.argv[1]+".raw.wav"; sf.write(t,bus,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-ac","2",sys.argv[1]],check=True)
