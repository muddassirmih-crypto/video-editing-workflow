import cv2,numpy as np,sys,os
from PIL import Image,ImageDraw,ImageFont
from timeline import build,SHOTS,XF
from interp import make
from grade import grade,smooth
FD=os.environ.get("FONTS","/home/user/video-editing-workflow/fonts")+"/"
import glob
F=lambda n,s:ImageFont.truetype(glob.glob(FD+"**/"+n,recursive=True)[0],int(s))
INK=(22,36,68)
T,START=build();CUT=[(START[k+1]+(XF/2 if s['tr']=='haze' else 0),s['tr']) for k,s in enumerate(SHOTS) if s['tr']]
eo=lambda x:1-(1-np.clip(x,0,1))**4
def over(img,lay,occl=None,mul=1.):
    a=lay[...,3:].astype(np.float32)/255*mul
    if occl is not None:a=a*(1-occl[...,None])
    return img*(1-a)+lay[...,:3].astype(np.float32)/255*a
def letters(d_img,text,font,cx,base,t,color,S,stag=.028,dur=.5,rise=26,out=0.):
    """letters rise + un-blur one after another (kerned by prefix length)"""
    W=font.getlength(text);x0=cx-W/2
    for i,ch in enumerate(text):
        if ch==" ":continue
        p=eo((t-i*stag)/dur)*(1-out)
        if p<=0.01:continue
        x=x0+font.getlength(text[:i+1])-font.getlength(ch)
        l=Image.new("RGBA",(int(font.size*1.6),int(font.size*1.7)),color+(0,))
        ImageDraw.Draw(l).text((font.size*.3,font.size*1.2),ch,font=font,fill=color+(int(255*p),),anchor="ls")
        if p<.97:
            r=(1-p)*7*S;l=Image.fromarray(cv2.GaussianBlur(np.array(l),(0,0),max(r,.3)))
        d_img.alpha_composite(l,(int(x-font.size*.3),int(base-font.size*1.2+(1-p)*rise*S)))

def field(W,H,t,seed):
    """slow, soft, moving light: low-res blobs blurred up"""
    w,h=54,96;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);xx/=w;yy/=h;f=np.zeros((h,w),np.float32);rg=np.random.default_rng(seed)
    for _ in range(7):
        x,y,r=rg.uniform(-.2,1.2),rg.uniform(-.1,1.1),rg.uniform(.18,.5);vx,vy=rg.uniform(-1.6,1.6),rg.uniform(-1.2,1.2)
        f+=np.exp(-(((xx-x-vx*t)/r)**2+((yy-y-vy*t)/(r*1.1))**2))*rg.uniform(.5,1)
    return cv2.resize(cv2.GaussianBlur(f/1.6,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC)
screen=lambda a,b:1-(1-a)*(1-np.clip(b,0,1))
def lights(img,i):
    H,W=img.shape[:2]
    for q,(c,kind) in enumerate(CUT):
        d=i+.5-c
        if kind=="burn" and -11<d<13:                     # red > orange > yellow > white, cut hidden in the white
            e=np.exp(-(d/(4.2 if d<0 else 4.9))**2)*(1+.10*np.sin(i*2.7))
            I=e*(.95+.75*field(W,H,d/30,11+q));I=I+1.2*np.exp(-(d/1.5)**2)
            img=screen(img,np.dstack([I*1.15,I*1.05-.36,I*1.0-.88]))
        if kind=="haze" and -12<d<12:                     # teal above, rose below
            e=np.cos(np.clip(d/12,-1,1)*np.pi/2)**2;f=field(W,H,d/40,31+q)
            y=np.linspace(0,1,H,dtype=np.float32)[:,None]+(f-.5)*.35;m=smooth(.3,.75,y)[...,None]
            col=np.array([.30,.72,.70],np.float32)*(1-m)+np.array([.86,.42,.60],np.float32)*m
            img=screen(img,col*(e*(.50+.35*np.clip(f,0,1)))[...,None])
    if i<9:                                               # opening flash of film light
        I=(1-i/9)**1.6*(.55+.8*field(W,H,i/30,5));img=screen(img,np.dstack([I*1.2,I-.18,I*.9-.42]))
    return img
def layer(e,S):
    k,j,n,t=e;make(k,j,t);W,H=1080*S,1920*S;z=SHOTS[k]['z']
    img=grade(cv2.cvtColor(cv2.imread(f"src/{k}_{j:03d}.png"),cv2.COLOR_BGR2RGB)).astype(np.float32)
    if S*z!=1:
        img=np.clip(cv2.warpAffine(img,np.float32([[z*S,0,(540-540*z)*S],[0,z*S,0]]),(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE),0,1)
    return img
def title(img,i,S):
    H,W=img.shape[:2]
    for k,txt in((0,"Ending This Year With"),(4,"& Starting With")):
        s0=START[k];sec=(i-s0)/30;n=round(SHOTS[k]['d']*30)
        if not 0<=i-s0<n:continue
        y=np.arange(H,dtype=np.float32)[:,None]/S;x=np.arange(W,dtype=np.float32)[None,:]/S   # ceiling-white haze so the ink reads
        g=(1-smooth(345,455,y))*smooth(120,240,y)*(1-smooth(300,470,np.abs(x-CX)))*np.clip(sec/.5+(k==0),0,1)
        img=img*(1-.62*g[...,None])+np.array([.99,.97,.95],np.float32)*.62*g[...,None]
        lay=Image.new("RGBA",(W,H),(0,0,0,0));tt=sec+(.45 if k==0 else -.25)
        letters(lay,txt,F("InterTight-700.ttf",40*S),CX*S,250*S,tt,INK,S,.012,.45,16)
        letters(lay,"Alhumdullilah",F("InstrumentSerif-400i.ttf",128*S),CX*S,362*S,tt-.2,INK,S,.045,.65,30)
        img=over(img,np.array(lay))
    return img
CX=470
def frame(i,S=1):
    img=layer(T[i][0][0],S)
    for e,a in T[i][1:]:img=img*(1-a)+layer(e,S)*a
    img=lights(title(img,i,S),i)
    r=len(T)-1-i
    if r<16:img=img*(r/16)**1.2
    return (np.clip(img,0,1)*255+.5).astype(np.uint8)
def save(i,p,S=1):cv2.imwrite(p,cv2.cvtColor(frame(i,S),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,93])
