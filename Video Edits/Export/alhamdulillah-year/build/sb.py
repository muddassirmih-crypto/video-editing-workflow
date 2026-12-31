from compose import *
c=[int(x[0]) for x in CUT]
N=[(45,"1  Ending This Year With Alhumdullilah"),(c[0]+4,"orange film burn"),(c[0]+45,"2  slow push-in"),(c[1],"teal + rose light"),
(c[1]+38,"3  hand on chin, slow-mo"),(c[2]-4,"orange film burn"),(c[2]+50,"4  close-up"),(388,"5  & Starting With Alhumdullilah + fade out")]
f=F("InterTight-700.ttf",26);ims=[]
for i,l in N:
    a=frame(i);
    if i in(45,388):cv2.imwrite(f"full{i}.png",cv2.cvtColor(a,cv2.COLOR_RGB2BGR))
    p=Image.new("RGB",(560,1040),"white");p.paste(Image.fromarray(a).resize((540,960),3),(10,10));ImageDraw.Draw(p).text((14,988),f"{l}",font=f,fill=(20,30,60));ims.append(np.array(p))
cv2.imwrite("overview.jpg",cv2.cvtColor(np.vstack([np.hstack(ims[a:a+4]) for a in(0,4)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,92])
