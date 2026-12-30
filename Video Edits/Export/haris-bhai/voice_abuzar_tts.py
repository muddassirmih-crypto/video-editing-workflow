import torch,soundfile as sf,time,sys
torch.set_num_threads(4)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
t=time.time(); m=M.from_pretrained(device="cpu"); print("load",time.time()-t,flush=True)
m.prepare_conditionals("ref.wav",exaggeration=.6)
T={"dil":"अबूज़र भाई का दिल देखो!","bade":"बड़े दिल से पालते हैं अबूज़र भाई।"}
for s in (1,2,3):
    for k,x in T.items():
        torch.manual_seed(s); w=m.generate(x,language_id="hi",exaggeration=.6,cfg_weight=.5,temperature=.7)
        sf.write(f"{k}{s}.wav",w.squeeze().numpy(),m.sr); print(k,s,w.shape[-1]/m.sr,time.time()-t,flush=True)
