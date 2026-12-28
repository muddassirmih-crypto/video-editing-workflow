import sys
from pathlib import Path
src=Path(__file__).with_name('gen.py').read_text().split("row=lambda")[0].split("A=base")[0]
exec(src)
for k,name,col in [('5a','Animal Vet Online','#1C2F4F'),('5b','Animal Feed Care','#1C2F4F'),('5c','Veterinary Care Online','#1C2F4F')]:
    H=(base+'''body{background:#fff;color:#1B2536;font-family:Pop}
.h{background:#1C2F4F;color:#fff;padding:32px 38px 30px}.h .r{align-items:center}h1{font:700 27px/1.2 IT;letter-spacing:-.2px}.tag{font-size:15px;color:#fffc;margin-top:3px}.inv{font:700 21px IT;letter-spacing:2.5px}.meta{font-size:15px;color:#566176;padding-bottom:16px;margin-bottom:18px;border-bottom:1px solid #DDE2EA}.meta b{color:#1B2536;font-weight:600}

.c{padding:26px 38px 30px}.to{margin-bottom:22px}.to b{font:700 21px IT}.to span{font-size:15.5px;color:#566176}
table{width:100%;border-collapse:collapse}td{padding:14px 0;border-top:1px solid #DDE2EA;font-size:15px;color:#566176}td b{display:block;font:700 19px IT;color:#1B2536;margin-bottom:2px}td:last-child{text-align:right;font:700 19px IT;color:#1B2536}
.s{border-top:2px solid #1C2F4F;padding-top:14px;font-size:16px;line-height:2;color:#566176}.s .t{color:#1B2536;font-weight:600}.s .z{border-top:1px solid #DDE2EA;margin-top:8px;padding-top:8px;color:#1C2F4F;font:700 22px/1.7 IT}
.w{margin-top:22px;font-size:14.5px;color:#566176}.w b{color:#1B2536;font-weight:600}</style>
<div class=h><div class=r><div><h1>'''+name+'''</h1><div class=tag>Online Store</div></div><div class=inv>INVOICE</div></div></div>
<div class=c><div class="r meta"><span>Invoice No. <b>0001</b></span><span>28 Dec 2026</span></div><div class="r to"><b>Ali bhai</b><span>Liaquatabad, Karachi</span></div><table>'''+''.join(f'<tr><td><b>{p[0]}</b>{p[1]}, {p[2]} x {n(p[3])}</td><td>{n(p[2]*p[3])}</td></tr>' for p in P)+'</table><div class=s>'+''.join(f'<div class="r {c}"><span>{l}</span><span>{v}</span></div>' for l,v,c in [('Subtotal',n(sub),''),('Delivery',n(dl),''),('Total Amount','Rs '+n(sub+dl),'z')])+'''</div><div class="r w"><span>Shukriya Ali bhai.</span><span>WhatsApp <b>03XX XXXXXXX</b></span></div></div>''').replace('#1C2F4F',col)
    (S/f'b{k}.html').write_text('<!DOCTYPE html>'+H)
