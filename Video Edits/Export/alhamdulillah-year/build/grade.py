import cv2,numpy as np
W3=np.array([.2126,.7152,.0722],np.float32)
def smooth(a,b,x):
    t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def grade(rgb):
    """LIGHT grade: vest colour untouched, slightly cleaner whites, a touch of contrast and clarity."""
    x=rgb.astype(np.float32)/255
    hs=cv2.cvtColor(x,cv2.COLOR_RGB2HSV);h,sa,v=cv2.split(hs)
    blue=cv2.GaussianBlur(smooth(165,190,h)*(1-smooth(250,275,h))*smooth(.08,.25,sa)*smooth(.05,.2,v),(0,0),3)
    k=(1-blue)[...,None]
    y=x*(1+k*np.array([-.042,.002,.055],np.float32))         # less yellow cast, not on the vest
    L=y@W3
    s=cv2.resize(L,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    big=cv2.resize(cv2.GaussianBlur(s,(0,0),14),(L.shape[1],L.shape[0]))
    mid=cv2.GaussianBlur(L,(0,0),1.8)
    skin=cv2.GaussianBlur(smooth(8,14,h)*(1-smooth(32,40,h))*smooth(.18,.3,sa)*(1-smooth(.62,.75,sa))*smooth(.2,.35,v),(0,0),4)
    L2=L+(L-big)*(.10-.05*skin)+(L-mid)*(.35-.22*skin)
    L2=L2-(.045*(1-.6*skin)*(1-.5*blue))*np.sin(np.clip(L2,0,1)*2*np.pi)   # gentle S-curve, same brightness
    L2=np.where(L2>.86,.86+.13*np.tanh((L2-.86)/.13),L2);L2=np.clip(L2,0,1)
    out=np.clip(y*(L2/np.maximum(L,1e-4))[...,None],0,1)
    l=(out@W3)[...,None]
    return np.clip(l+(out-l)*(1+.05*k),0,1)
if __name__=="__main__":
    row=[];R=lambda a:cv2.resize(a[:1400],None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA)
    for f in (345,170,255,500):
        a=cv2.cvtColor(cv2.imread(f"base/{f:04d}.png"),cv2.COLOR_BGR2RGB)
        g=(grade(a)*255).astype(np.uint8);row.append(np.vstack([R(a),R(g)]))
        p=lambda z:z[800:860,440:500].reshape(-1,3).mean(0).round()
        print(f,"vest before/after",p(a),p(g),"mean",a.mean().round(1),g.mean().round(1))
    cv2.imwrite("gr.jpg",cv2.cvtColor(np.hstack(row),cv2.COLOR_RGB2BGR))
