import numpy as np
FPS=30; XF=9   # frames of overlap on a "haze" dissolve
SHOTS=[dict(a=10.87,b=12.45,d=3.2,z=1.12,tr="burn"),
       dict(a=0.95,b=3.15,d=2.7,z=1.0,tr="haze"),
       dict(a=7.80,b=8.85,d=2.4,z=1.0,tr="burn"),
       dict(a=14.95,b=17.45,d=2.9,z=1.0,tr="haze"),
       dict(a=3.30,b=4.52,d=3.5,z=1.12,tr=None)]
def shot(k):
    s=SHOTS[k];n=round(s['d']*FPS);u=(np.arange(n)+.5)/n;e=.25
    v=1+1.3*np.clip(1-u/e,0,1)**2*(k>0)+1.3*np.clip(1-(1-u)/e,0,1)**2*(k<4)
    c=np.concatenate([[0],np.cumsum(v)]);p=(c[:-1]+c[1:])/2/c[-1]
    return s['a']+(s['b']-s['a'])*p
def build():
    """list of output frames: [(shot, j, n, src_time), optional second layer + mix]"""
    out=[];start={}
    for k in range(len(SHOTS)):
        t=shot(k);n=len(t);ov=XF if k and SHOTS[k-1]['tr']=="haze" else 0;start[k]=len(out)-ov
        for j in range(n):
            e=(k,j,n,float(t[j]))
            if j<ov:out[len(out)-ov+j].append((e,(j+1)/(ov+1)))
            else:out.append([(e,1.)])
    return out,start
if __name__=="__main__":
    o,s=build();print(len(o)/30,s);[print(k,round(np.diff(shot(k)).min()*30,2)) for k in range(5)]
