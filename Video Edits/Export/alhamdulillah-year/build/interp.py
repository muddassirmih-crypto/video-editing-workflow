import onnxruntime as ort,numpy as np,cv2,os,sys
from timeline import shot
os.makedirs("src",exist_ok=True);s=ort.InferenceSession("rife.onnx");n=[i.name for i in s.get_inputs()]
rd=lambda f:cv2.imread(f"base/{f:04d}.png")
L=lambda i:cv2.cvtColor(cv2.copyMakeBorder(i,0,0,0,8,cv2.BORDER_REPLICATE),cv2.COLOR_BGR2RGB).transpose(2,0,1)[None].astype(np.float32)/255
def make(k,j,t):
    p=f"src/{k}_{j:03d}.png"
    if os.path.exists(p):return
    f=t*30;f0=int(f);r=f-f0
    if r<.06 or r>.94:o=rd(f0+1+(r>.5))
    else:
        o=s.run(None,{n[0]:L(rd(f0+1)),n[1]:L(rd(f0+2)),n[2]:np.array([r],np.float32)})[0]
        o=cv2.cvtColor((o[0].transpose(1,2,0)[:,:1080].clip(0,1)*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR)
    cv2.imwrite(f"{p}.t.png",o,[cv2.IMWRITE_PNG_COMPRESSION,1]);os.rename(f"{p}.t.png",p)
if __name__=="__main__":
    for k in range(5):
        for j,t in enumerate(shot(k)):make(k,j,t)
    print("DONE")
