"""Voice + SFX -> out.wav (run from the repo root). SFX (sound, peak time, volume)."""
import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,"tools"); import sfx
SR,D=48000,22.9
V="Video Edits/Raw/ivermectin-sg/voice.wav"
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
CUES=[("impact/punch",.05,.45),("impact/punch",1.52,.3),("whoosh_fast/crisp",3.28,.35),("pro_pop/bloop",5.05,.4),("whoosh_fast/crisp",6.12,.35),
("whoosh_fast/crisp",7.98,.4),("impact/punch",8.2,.4),("pro_notify/ding_1822",9.72,.3),("whoosh_fast/crisp",10.78,.3),("pro_pop/bloop",13.32,.4),("whoosh_fast/crisp",14.4,.4),
("pro_pop/bloop",17.18,.35),("pro_pop/bloop",17.54,.3),("whoosh_fast/crisp",18.3,.4),("pro_pop/bloop",19.98,.4),("impact/punch",21.22,.55),("pro_notify/ding_1822",22.15,.3)]
bus=np.zeros(int(SR*D),np.float32)
for n,at,v in CUES:
    w=load(sfx.earshot_render(n)); w=w[:int(1.4*SR)]; w=w*np.minimum(1,np.linspace(6,0,len(w))); w=w/np.abs(w).max()*v*.6
    i=max(0,int(at*SR)-int(np.abs(w).argmax())); bus[i:i+len(w)]+=w[:len(bus)-i]
v=load(V); v=v/np.abs(v).max()*.85; bus[:len(v)]+=v
sf.write(sys.argv[1]+".raw.wav",bus,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",sys.argv[1]+".raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-ac","2",sys.argv[1]],check=True)
