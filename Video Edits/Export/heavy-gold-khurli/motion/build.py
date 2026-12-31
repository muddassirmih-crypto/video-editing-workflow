"""Writes timing.js for index.html (run from the repo root).
No voice yet: word times are ESTIMATED. When voice.wav arrives, put its real word times in words.json
as [[start,end], ...] (one per word below, same order) and run again: every cut and graphic follows."""
import json
from pathlib import Path
H=Path(__file__).parent
LINES="""جانور کھرلی چاٹ کر
صاف کر دیتا ہے بھائی!|
ونڈا چھوڑتا ہی نہیں!|
یہ ہم *نہیں*،
*فارمر* خود آ کر بتاتے ہیں|
ونڈا *کھینچ* کے اٹھائے گا،
تو *طاقت* بھی آئے گی|
ڈی سی پی اِس میں
*جاپان* والا ڈالا ہوا ہے،
*ہڈیاں* مضبوط کرے گا|
بائی پاس فیٹ ہے، *ییسٹ* ہے،
لیول کا *منرل* مکسچر ہے بھائی!|
یہی وجہ ہے کہ
*چار* بیگ جا رہے ہیں
*ہیوی* *گولڈ* کے|
ہمارے بہت *پرانے* کسٹمر ہیں،
بڑے *نامی* *گرامی* فارمر ہیں|
*پرانا* کسٹمر واپس آئے
تو سمجھ جاؤ
چیز لیول کی ہے!|""".split("\n")
f=H/"words.json"; real=json.loads(f.read_text()) if f.exists() else None
t=.15; caps=[]; k=0
for L in LINES:
    c=[]
    for w in L.rstrip("|").split():
        d=.13+.052*len(w.strip("*،!"))
        if real: s,e=real[k]
        else: s,e=t,t+d
        k+=1; t=e; c.append([w.replace("*",""),round(s,2),int("*" in w)])
    caps.append(dict(w=c,end=round(t,2)))
    t+=.38 if L.endswith("|") else .06
dur=round(t+1.0,2)
(H/"timing.js").write_text(f"const L={json.dumps(caps,ensure_ascii=False)},DUR={dur},ESTIMATED={'false' if real else 'true'};\n")
print("words",k,"duration",dur); [print(i,c['w'][0][1],c['end'],' '.join(w[0] for w in c['w'])) for i,c in enumerate(caps)]
