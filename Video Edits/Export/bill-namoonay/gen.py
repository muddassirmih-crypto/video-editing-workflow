import base64,io,sys
from pathlib import Path
from PIL import Image
R=Path('/home/user/video-editing-workflow');S=Path(sys.argv[1])
def img(p):
    i=Image.open(R/'Video Edits/Raw'/p).convert('RGBA');i=i.crop(i.getchannel('A').point(lambda a:255*(a>20)).getbbox());i.thumbnail((700,900))
    b=io.BytesIO();i.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
P=[('Heavy Gold','20 kg bag',2,5000,img('heavy-gold/heavy-gold-bag-cutout.png'),'ہیوی گولڈ','20 کلو'),
('Buttery Milk','20 kg bag',1,10000,img('butter-milk/butter-milk-bag-cutout.png'),'بٹری ملک','20 کلو'),
('Hepta Sef','5 litre can',1,2000,img('three-products/hepta-sef-cutout.png'),'ہیپٹا سیف','5 لیٹر')]
sub=sum(p[2]*p[3] for p in P);dl=500;ds=1000;tot=sub+dl-ds;adv=5000;due=tot-adv
n=lambda x:f'{x:,}'
def face(f,fam,w=400):
    p=next((R/'fonts').rglob(f));return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url('{p.as_uri()}')}}"
base='<meta charset=utf-8><style>'+''.join([face('InterTight-700.ttf','IT',700),face('InterTight-800.ttf','IT',800),face('InterTight-900.ttf','IT',900),face('Poppins-400.ttf','Pop',400),face('Poppins-600.ttf','Pop',600),face('Poppins-800.ttf','Pop',800),face('Anton-400.ttf','Anton'),face('BarlowCondensed-600i.ttf','BC',600),face('JameelNooriNastaleeq-400.ttf','JN'),face('NotoNaskhArabic-700.ttf','NN',700)])+'*{box-sizing:border-box;margin:0}body{width:540px;font-variant-numeric:tabular-nums}.r{display:flex;justify-content:space-between;align-items:baseline}'
A=base+'''body{background:#F6F4EC;color:#16261B;font-family:Pop;padding:36px 34px 30px}
h1{font:900 45px/.95 IT;letter-spacing:-1.4px;color:#17572F}.m{font-size:14.5px;line-height:1.5;color:#4C5B50}.m b{font-weight:600;color:#16261B;font-size:17px}
.top{align-items:flex-end;margin-bottom:26px}.top .m{text-align:right}.to{padding-bottom:18px;border-bottom:3px solid #17572F}
.i{display:grid;grid-template-columns:74px 1fr auto;gap:18px;align-items:center;padding:14px 0;border-bottom:1px solid #D5D5C6}.i img{height:88px;width:74px;object-fit:contain}
.i h2{font:800 23px IT}.i p{font-size:15px;color:#4C5B50}.i .a{font:800 22px IT}.s{padding:16px 0 18px}.s .r{font-size:16.5px;line-height:1.8}
.g{background:#17572F;color:#F6F4EC;border-radius:14px;padding:18px 22px;align-items:center}.g span{font-size:17px;font-weight:600;line-height:1.3}.g b{font:900 45px IT;letter-spacing:-1px}.f{margin-top:20px;font-size:15px;color:#4C5B50}</style>
<div class="r top"><h1>Animal<br>Feed Care</h1><div class=m><b>Bill 0001</b><br>28 Dec 2026</div></div>
<div class="r to"><div class=m><b>Ali bhai</b><br>Liaquatabad, Karachi</div><div class=m>03XX XXXXXXX</div></div>'''+''.join(f'<div class=i><img src="{p[4]}"><div><h2>{p[0]}</h2><p>{p[1]}<br>{p[2]} x Rs {n(p[3])}</p></div><div class=a>{n(p[2]*p[3])}</div></div>' for p in P)+f'''<div class=s><div class=r><span>Maal ki raqam</span><span>{n(sub)}</span></div><div class=r><span>Delivery</span><span>{n(dl)}</span></div><div class=r><span>Discount</span><span>- {n(ds)}</span></div><div class=r><b>Total</b><b>{n(tot)}</b></div><div class=r><span>Advance mil gaya</span><span>- {n(adv)}</span></div></div>
<div class="r g"><span>Delivery par<br>dena hai</span><b>Rs {n(due)}</b></div><p class=f>Shukriya Ali bhai. Order ke liye WhatsApp: 03XX XXXXXXX</p>'''
row=lambda l,v,c='':f'<tr class="{c}"><td colspan=3>{l}</td><td class=n>{v}</td></tr>'
B=base+'''body{background:#FBF3DC;color:#7A1420;font-family:JN;padding:22px;direction:rtl;word-spacing:5px}.b{border:2.5px solid #7A1420;padding:20px 20px 16px}
.h{text-align:center;border-bottom:2.5px solid #7A1420;padding-bottom:16px;margin-bottom:8px}h1{font:400 50px/1.55 JN}.en{font:600 21px BC;direction:ltr;letter-spacing:1px}
.q{font-size:23px;line-height:2;gap:10px}.q div{display:flex;gap:8px}.v{color:#1B2A5C}.l{font:700 18px IT;direction:ltr;unicode-bidi:isolate}
table{width:100%;border-collapse:collapse;margin-top:10px}th{font:400 22px/1.8 JN;background:#7A1420;color:#FBF3DC;padding:7px 10px 1px}td{border:1.5px solid #7A1420;padding:9px 12px 1px;font-size:25px;line-height:1.75;color:#1B2A5C}td small{font-size:18px;color:#7A1420;margin-right:8px}.n{padding:4px 10px;word-spacing:0;font:700 21px IT;direction:ltr;text-align:center;white-space:nowrap}
tr.t td{color:#7A1420;font-size:21px;line-height:1.6}tr.t td.n{padding:4px 10px;color:#1B2A5C;font-size:20px}tr.z td{background:#7A1420;color:#FBF3DC;font-size:29px}tr.z td.n{padding:4px 10px;color:#FBF3DC;font:900 29px IT}.f{text-align:center;font-size:22px;line-height:1.9;padding-top:12px}</style>
<div class=b><div class=h><h1>ویٹرنری کیئر آن لائن</h1><div class=en>VETERINARY CARE ONLINE</div></div>
<div class="r q"><div>بل نمبر <span class="v l">0001</span></div><div>تاریخ <span class="v l">28-12-2026</span></div></div>
<div class="r q"><div>نام <span class=v>علی بھائی</span></div><div>پتہ <span class=v>لیاقت آباد، کراچی</span></div></div>
<table><tr><th>تفصیل<th>تعداد<th>ریٹ<th>رقم</tr>'''+''.join(f'<tr><td>{p[5]}<small>{p[6]}</small></td><td class=n>{p[2]}</td><td class=n>{n(p[3])}</td><td class=n>{n(p[2]*p[3])}</td></tr>' for p in P)+row('ڈیلیوری',n(dl),'t')+row('رعایت','- '+n(ds),'t')+row('کل رقم',n(tot),'t')+row('ایڈوانس وصول','- '+n(adv),'t')+row('بقایا رقم','Rs '+n(due),'z')+'''</table><div class=f>آپ کا شکریہ۔ آرڈر کے لیے واٹس ایپ &nbsp;<span class=l>03XX XXXXXXX</span></div></div>'''
C=base+'''body{background:#fff;color:#0E1D3A;font-family:Pop}.h{background:#12306B;color:#fff;padding:32px 34px 0;height:392px;position:relative;overflow:hidden}
h1{font:400 33px Anton;letter-spacing:.4px;text-transform:uppercase}.h .m{font-size:15px;color:#C9D6F2;text-align:right;line-height:1.45}.k{font-size:17px;margin-top:22px;color:#FFD21F;font-weight:600}.big{font:400 82px/1.12 Anton;color:#FFD21F}
.pr{position:absolute;left:34px;right:34px;bottom:-26px;display:flex;justify-content:center;align-items:flex-end;gap:26px}.pr img{height:158px}
.c{padding:22px 34px 28px}.to{font-size:16px;padding-bottom:14px}.to b{font:800 22px IT}table{width:100%;border-collapse:collapse}td{padding:11px 0;border-top:1.5px solid #D6DDEA;font-size:15.5px;color:#4A5876}td b{display:block;font:800 21px IT;color:#0E1D3A}td:last-child{text-align:right;font:800 21px IT;color:#0E1D3A}
.s{border-top:3px solid #12306B;padding-top:12px;display:grid;grid-template-columns:1fr 1fr;column-gap:34px;font-size:16px;line-height:1.9}.w{margin-top:18px;border-top:1.5px solid #D6DDEA;padding-top:14px;font-size:15px;color:#4A5876}.w b{color:#0E1D3A;font-weight:600}</style>
<div class=h><div class=r style="align-items:flex-start"><h1>Animal Vet Online</h1><div class=m>Bill 0001<br>28 Dec 2026</div></div><div class=k>Delivery par dena hai</div><div class=big>Rs '''+n(due)+'</div><div class=pr>'+''.join(f'<img src="{P[i][4]}">' for i in (1,0,2))+'''</div></div>
<div class=c><div class="r to"><b>Ali bhai</b><span>Liaquatabad, Karachi</span></div><table>'''+''.join(f'<tr><td><b>{p[0]}</b>{p[1]}, {p[2]} x {n(p[3])}</td><td>{n(p[2]*p[3])}</td></tr>' for p in P)+f'''</table><div class=s><div class=r><span>Maal</span><span>{n(sub)}</span></div><div class=r><b>Total</b><b>{n(tot)}</b></div><div class=r><span>Delivery</span><span>{n(dl)}</span></div><div class=r><span>Advance</span><span>- {n(adv)}</span></div><div class=r><span>Discount</span><span>- {n(ds)}</span></div><div class=r><b>Baqi</b><b>{n(due)}</b></div></div><div class="r w"><span>Shukriya Ali bhai.</span><span>WhatsApp <b>03XX XXXXXXX</b></span></div></div>'''
for k,h in zip('123',(A,B,C)):(S/f'b{k}.html').write_text('<!DOCTYPE html>'+h)
