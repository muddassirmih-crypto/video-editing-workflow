import cv2,numpy as np,glob,onnxruntime as ort,os
from PIL import Image,ImageDraw,ImageFont
FD="/home/user/video-editing-workflow/fonts/**/";fn=lambda n:sorted(glob.glob(FD+n,recursive=True))[0]
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
im=cv2.cvtColor(cv2.imread("/root/.claude/uploads/115b8ca5-1cdc-5c1d-a57a-3db64578e3aa/dfdf79ba-image.jpg"),cv2.COLOR_BGR2RGB)
print(im.shape);W,H=2160,3840
im=cv2.resize(im,(W,round(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_LANCZOS4)[:H].astype(np.float32)/255
if not os.path.exists("cm.png"):
    s=ort.InferenceSession("rvm.onnx");r=[np.zeros((1,1,1,1),np.float32)]*4;x=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_AREA).transpose(2,0,1)[None]
    for _ in range(8):o=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.4],np.float32)));r=o[2:]
    cv2.imwrite("cm.png",(o[1][0,0]*255).astype(np.uint8))
m=cv2.resize(cv2.imread("cm.png",0),(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)/255;m=m[...,None]
y,x=np.mgrid[0:H,0:W].astype(np.float32);y/=H;x/=W
L=(im@np.array([.2126,.7152,.0722],np.float32))[...,None]
bg=np.clip(L+(im-L)*1.12,0,1)**1.35*np.array([1.05,.93,.72],np.float32)          # golden-hour room
bg=bg*(1-.33*(1-sm(.10,.42,y)))[...,None]
glow=np.exp(-(((x-1.0)/.55)**2+((y-.12)/.28)**2))[...,None];bg=1-(1-np.clip(bg,0,1))*(1-glow*np.array([.34,.21,.06],np.float32))
b=cv2.GaussianBlur(np.clip(im-.0,0,1),(0,0),2.2);per=np.clip(im+(im-b)*.35,0,1)          # subject: only crisp + slight contrast
per=np.clip(per-.03*np.sin(per*2*np.pi),0,1)*np.array([1.015,1.,.985],np.float32)
out=np.clip(bg*(1-m)+per*m,0,1)
lay=Image.new("RGBA",(W,H),(0,0,0,0))
def word(t,font,cx,base,fill,track=0,grad=None,rot=0):
    w=sum(font.getlength(c) for c in t)+track*(len(t)-1) if track else font.getlength(t)
    mk=Image.new("L",(W,H),0);d=ImageDraw.Draw(mk)
    if track:
        px=cx-w/2
        for i,c in enumerate(t):d.text((px+(font.getlength(t[:i+1])-font.getlength(c))+track*i,base),c,font=font,fill=255,anchor="ls")
    else:d.text((cx-w/2,base),t,font=font,fill=255,anchor="ls")
    if rot:mk=mk.rotate(rot,Image.BICUBIC,center=(cx,base))
    a=np.array(mk).astype(np.float32)/255
    if grad:
        ys=np.where(a.max(1)>0)[0];g=np.clip((np.arange(H)-ys[0])/(ys[-1]-ys[0]),0,1)[:,None,None];col=np.array(grad[0])*(1-g)+np.array(grad[1])*g
    else:col=np.array(fill)[None,None]
    global out
    sh=cv2.resize(cv2.GaussianBlur(cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),7),(W,H))
    sh=np.roll(sh,8,0)[...,None];out=out*(1-.42*sh);out=out*(1-a[...,None])+col/255.*a[...,None]
SER=fn("DMSerifDisplay-400.ttf");import sys
SC=fn(sys.argv[1] if len(sys.argv)>1 else "MrDafoe-400.ttf")
f1=ImageFont.truetype(SER,346);IV=(250,245,234)
word("Muhammad",f1,1080,402,IV);word("Muddassir",f1,1080,686,IV)
word("Iqbal",ImageFont.truetype(SC,375),1668,925,None,grad=((247,222,150),(214,164,72)),rot=6)
r=(np.clip(out,0,1)*255+.5).astype(np.uint8);cv2.imwrite("cover.png",cv2.cvtColor(r,cv2.COLOR_RGB2BGR))
cv2.imwrite("cover_s.jpg",cv2.cvtColor(cv2.resize(r,(1080,1920),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2BGR))
