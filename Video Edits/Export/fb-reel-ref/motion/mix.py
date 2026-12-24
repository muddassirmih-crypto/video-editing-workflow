"""Voice + SFX for the Ecomectin reel -> out.wav (run from the repo root). SFX (sound, peak time, volume)."""
import sys,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,"tools"); import sfx
SR,D=48000,20.6
V="Video Edits/Raw/fb-reel-ref/voice.wav"
def load(p):
    r=subprocess.run(["ffmpeg","-v","error","-i",str(p),"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).copy()
CUES=[("impact/punch",.05,.45),("whoosh_fast/crisp",3.2,.35),("pro_pop/bloop",4.05,.4),("whoosh_fast/crisp",5.42,.4),("impact/punch",5.65,.4),
("pro_notify/ding_1822",6.75,.3),("pro_pop/bloop",7.55,.4),("whoosh_fast/crisp",9.2,.3),("pro_pop/bloop",9.35,.35),("pro_pop/bloop",10.35,.35),("pro_pop/bloop",11.68,.35),
("impact/punch",13.48,.6),("whoosh_fast/crisp",14.35,.25),("whoosh_fast/crisp",15.2,.35),("pro_pop/bloop",16.08,.35),("whoosh_fast/crisp",16.72,.4),("impact/punch",18.15,.5),("pro_notify/ding_1822",18.4,.3)]
bus=np.zeros(int(SR*D),np.float32)
for n,at,v in CUES:
    w=load(sfx.earshot_render(n)); w=w[:int(1.4*SR)]*np.minimum(1,np.linspace(6,0,min(len(w),int(1.4*SR)))); w=w/np.abs(w).max()*v*.6
    i=max(0,int(at*SR)-int(np.abs(w).argmax())); bus[i:i+len(w)]+=w[:len(bus)-i]
v=load(V); v=v/np.abs(v).max()*.85; bus[:len(v)]+=v
sf.write(sys.argv[1]+".raw.wav",bus,SR)
subprocess.run(["ffmpeg","-v","error","-y","-i",sys.argv[1]+".raw.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=9","-ar","48000","-ac","2",sys.argv[1]],check=True)
