import json,glob,os
E="Video Edits/Export/haris-bhai/"
D=1.76
old=[f for f in glob.glob(E+"work/transcripts/voice-tight*.json")][0]
w=[x for s in json.load(open(old))["segments"] for x in s["words"]]
w=[(x["start"],x["end"]) for x in w]
w=w[:9]+[(a-D,b-D) for a,b in w[17:]]     # words 9-16 = the removed line
# ('hote hain na': recogniser merged them) spread over its time
lines="""janwar par itna *kharcha?
Abuzar bhai ka *dil dekho!
teen *cheezein
teeno *top level ki
pehli *Buttery Milk
*wazan barhane ke liye
doosri *Heavy Gold
haddiyan *mazboot
janwar *jaandar
teesri *Mega-+Tox Plus
chaare mein jo *zehreele asraat
hote hain un ko *kam karta hai
ab teeno mil~ke *chalen+gi na bhai
to janwar tezi se *parwan charhe+ga
*wazan bhi
*golai bhi
aur *chamak alag
bade dil se paalte *Abuzar bhai
aap ki *kya raaye hai?
comment mein *batao""".split("\n")
out=[];i=0
for l in lines:
    ws=[]
    for t in l.split():
        big=t.startswith("*"); a,b=w[i][0],w[i+t.count('+')][1]; i+=1+t.count('+')
        d={"start":round(a,3),"end":round(max(b,a+.08),3),"text":t.strip("*").replace("~"," ").replace("+","")}
        if big:d["big"]=True
        ws.append(d)
    out.append(ws)
assert i==len(w),(i,len(w))
for ws in out:   # put back words the recogniser merged
    if ws[0]["text"]=="hote":
        ws[0].update(start=15.96,end=16.2,text="hote"); ws[1].update(start=16.2,end=16.44,text="hain na")
    if ws[0]["text"]=="bade": ws[3]["text"]="paalte hain"
L=[]
for n,ws in enumerate(out):
    end=out[n+1][0]["start"] if n+1<len(out) else 28.6
    L.append({"start":ws[0]["start"],"end":round(end,3),"text":" ".join(x["text"] for x in ws),"words":ws})
json.dump({"note":"Edit freely; seconds on the final video.","lines":L},open(E+"captions.json","w"),ensure_ascii=False,indent=1)
for l in L: print(l["start"],l["end"],l["text"])
# --- Abuzar lines have a slightly different length: move every time after them ---
W=json.load(open(E+"work/warp.json"))
def T(t):
    d=0
    for a,e,n in W:
        if t<=a: break
        if t<e: return round(a+d+(t-a)*n/(e-a),3)
        d+=n-(e-a)
    return round(t+d,3)
for l in L:
    for x in [l]+l["words"]: x["start"],x["end"]=T(x["start"]),T(x["end"])
def put(first,t0,times):   # exact word times inside the generated lines
    l=next(l for l in L if l["words"][0]["text"]==first); ws=l["words"]; assert len(ws)==len(times),(len(ws),len(times))
    for i,x in enumerate(ws):
        x["start"]=round(t0+times[i][0],3); x["end"]=round(t0+times[i][1],3)
    l["start"]=ws[0]["start"]
put("Abuzar",T(2.08),[(0,.6),(.6,.92),(.92,1.0),(1.0,1.22),(1.22,1.72)])
put("bade",T(24.735),[(0,.4),(.4,.5),(.5,.66),(.66,1.25),(1.32,1.76),(1.76,2.08)])
for a,b in zip(L,L[1:]): a["end"]=min(a["end"],b["start"]) if a["end"]>b["start"] else a["end"]
# Urdu captions (owner: captions in Urdu, Noori font). Same word count per line; "_" joins one spoken unit.
UR="""جانور پر اتنا خرچہ؟|ابوذر بھائی کا دل دیکھو!|تین چیزیں|تینوں ٹاپ لیول کی|پہلی بٹری مِلک|وزن بڑھانے کے لیے|دوسری ہیوی گولڈ
ہڈیاں مضبوط|جانور جاندار|تیسری میگا_ٹاکس پلس|چارے میں جو زہریلے اثرات|ہوتے ہیں_نا اُن کو کم کرتا ہے|اب تینوں مل_کے چلیں_گی نا بھائی
تو جانور تیزی سے پروان چڑھے_گا|وزن بھی|گولائی بھی|اور چمک الگ|بڑے دل سے پالتے_ہیں ابوذر بھائی|آپ کی کیا رائے ہے؟|کمنٹ میں بتاؤ""".replace("\n","|").split("|")
assert len(UR)==len(L),(len(UR),len(L))
for l,u in zip(L,UR):
    u=u.split(); assert len(u)==len(l["words"]),(l["text"],u)
    for x,t in zip(l["words"],u): x["text"]=t.replace("_"," ")
    l["text"]=" ".join(x["text"] for x in l["words"])
json.dump({"note":"Edit freely; seconds on the final video.","lines":L},open(E+"captions.json","w"),ensure_ascii=False,indent=1)
P1="Pinterest-1143562530425205307.mp4";P2="Pinterest-1143562530425205269.mp4";HG="IMG_0492.mp4";BM="IMG_0495.mov"
S=[(0,2.08,P1,.1,"Hook: tagre safed bail saamne + laal Urdu heading",.08,1),
(2.08,3.96,P1,11.6,"Chitkabra bail, 'dil dekho'",.06,1),
(3.96,6.28,HG,3.2,"Teeno products ek ek kar ke (blur background)",.04,1),
(6.28,7.78,BM,11.2,"Buttery Milk ka bag",.07,1),
(7.78,8.80,P2,.3,"Bachra doodh peeta hua + Buttery Milk",.06,1),
(8.80,10.42,HG,.2,"Heavy Gold ka bag",.07,1),
(10.42,12.78,P1,19.3,"Mazboot taangon wala bail + Heavy Gold",.06,1),
(12.78,14.66,HG,6.4,"Mega-Tox Plus ka bag",.07,1),
(14.66,17.50,P1,2.4,"Khurli par chara khaate janwar + Mega-Tox",.05,1),
(17.50,19.46,HG,11.5,"Mega-Tox se Heavy Gold tak pan, teeno saath",.04,1),
(19.46,21.46,P2,4.5,"Gaye aur bachra, 'parwan charhega'",.08,1),
(21.46,23.28,P1,14.9,"Golai: kaala bail",.06,1),
(23.28,24.68,P1,17.0,"Chamak: kaali chamakdar khaal",.1,.65),
(24.68,26.48,P1,5.3,"Khurli par maal, 'bade dil se paalte hain'",.05,1),
(26.48,28.9,P2,8.5,"End card: teeno products + aap ki kya raaye hai?",.04,1)]
S=[(T(a),T(b),*r) for a,b,*r in S]
for c in [x[0] for x in S[1:]]:   # caption changes exactly on the picture cut when they are close
    for a,b in zip(L,L[1:]):
        if abs(b["start"]-c)<.2:
            a["end"]=c; b["start"]=c; b["words"][0]["start"]=c
            for x in a["words"]: x["end"]=min(x["end"],c)
json.dump({"note":"Edit freely; seconds on the final video.","lines":L},open(E+"captions.json","w"),ensure_ascii=False,indent=1)
shots=[{"src":s,"in":i0,"out":round(i0+(b-a)*sp,3),"speed":sp,"mute":True,"description":d,
        "motion":{"type":"zoom_in","amount":z}} for a,b,s,i0,d,z,sp in S]
bag={"b":"Video Edits/Raw/butter-milk/butter-milk-bag-cutout.png","h":"Video Edits/Raw/heavy-gold/heavy-gold-bag-cutout.png","t":"Video Edits/Raw/mega-tox/mega-tox-bag-cutout.png"}
def o(f,a,b,x,y,wd,an="rise"): return {"file":f,"start":a,"end":b,"x":x,"y":y,"width":wd,"animation":an}
U="Video Edits/Raw/haris-bhai/urdu-"
ov=[o(U+"hook.png",0,3.96,.47,.245,.8,"none"),
 o(bag["b"],4.1,6.28,.2,.42,.26),o(bag["h"],4.55,6.28,.465,.42,.26),o(bag["t"],5.0,6.28,.725,.42,.225),
 o(bag["b"],7.8,8.8,.22,.25,.27,"pop"),
 o(bag["h"],10.46,12.78,.22,.25,.27,"pop"),
 o(bag["t"],14.7,17.5,.2,.25,.24,"pop"),
 o(U+"raye.png",26.5,28.9,.465,.2,.66,"pop"),
 o(bag["b"],26.55,28.9,.2,.42,.26),o(bag["h"],26.65,28.9,.465,.42,.26),o(bag["t"],26.75,28.9,.725,.42,.225)]
def f(s,a,v): return {"sound":s,"at":a,"volume":v}
edit={"project":"haris-bhai","style":"glow-stack","title":"Abuzar bhai ka dil dekho",
"summary":"Abuzar bhai bade dil se janwar paalte hain: Buttery Milk (wazan), Heavy Gold (haddiyan), Mega-Tox Plus (chaare ke zehreele asraat).",
"reference_notes":"urdu-hook heading (white on red) + glow-stack-urdu captions (Noori) + animals in frame. Rebuild captions/edit with build.py.",
"shots":shots,"captions":{"style":{"template":"glow-stack-urdu","y":.69}},"overlays":ov,
"backdrop":[{"start":3.96,"end":6.28,"blur":20,"dim":.35},{"start":26.48,"end":28.9,"blur":18,"dim":.3}],
"effects":[{"type":"light_leak","at":0,"dur":.7,"color":"#FFC93C"},{"type":"blur_whip","at":3.9,"dur":.12},{"type":"blur_whip","at":17.44,"dur":.12},{"type":"blur_whip","at":26.42,"dur":.12}],
"look":{"cinematic":.6,"contrast":1.05,"saturation":1.15,"warmth":.02,"sharpen":.7,"vignette":.4,"grain":2},
"sfx":[{"file":"voice-abuzar.wav","at":0,"volume":1.0},f("impact/punch",0,.28),f("whoosh_fast/crisp",2.02,.16),
 f("pro_whoosh_big/swell",3.8,.2),f("pro_pop/bloop",4.12,.2),f("pro_pop/bloop",4.57,.2),f("pro_pop/bloop",5.02,.2),
 f("whoosh_fast/crisp",6.22,.18),f("pro_pop/bloop",7.82,.16),f("whoosh_fast/crisp",8.74,.18),f("impact/punch",10.98,.16),
 f("whoosh_fast/crisp",12.72,.18),f("pro_pop/bloop",14.72,.16),f("whoosh_fast/crisp",17.42,.16),f("swoosh_up",20.3,.14),
 f("pro_notify/ding_2045",23.6,.14),f("pro_whoosh_big/swell",26.3,.2),f("pro_pop/bloop",26.6,.18)],
"fade":{"out":.25}}
for k in("overlays","backdrop"):
    for x in edit[k]: x["start"],x["end"]=T(x["start"]),T(x["end"])
for k in("effects","sfx"):
    for x in edit[k]: x["at"]=T(x["at"])
json.dump(edit,open(E+"edit.json","w"),ensure_ascii=False,indent=1)
