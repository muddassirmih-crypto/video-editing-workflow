"""Blank the side panel of the box photo: its small print (28/7 days) differs from the real box (21 days)."""
import numpy as np
from PIL import Image
R="Video Edits/Raw/ivermectin-sg/"
im=np.array(Image.open(R+"box-photo-cutout.png").convert("RGBA")); H,W=im.shape[:2]
ys,xs=np.where(im[...,3]>200); print("bbox",xs.min(),xs.max(),ys.min(),ys.max())
x0=739-244+ (xs.min()-1); oy=ys.min()-253          # photo -> cutout offset
X,Y=np.meshgrid(np.arange(W),np.arange(H)); u=(X-x0)/107.
top=(357+13*u)+oy
side=(X>x0+4)&(im[...,3]>0)
body=side&(Y>top+5); band=side&(Y<top-3)
out=im.copy()
for m,base in((body,(230,232,236)),(band,None)):
    if base is None:
        px=im[m][:,:3]; c=np.median(px[px[:,0]>px[:,1]*2.0],0)
    else: c=np.array(base,float)
    k=(1-.16*np.clip(u,0,1))[m][:,None]
    out[m,:3]=np.clip(c*k,0,255)
im=Image.fromarray(out); im.resize((W*2,H*2),Image.LANCZOS).save(R+"box-front-cutout.png")
