import sys
from pathlib import Path
src=Path(__file__).with_name('gen.py').read_text().split("row=lambda")[0].split("A=base")[0]
exec(src)
H=base+'''body{background:#fff;color:#1B2536;font-family:Pop}
.h{background:#1C2F4F;color:#fff;padding:30px 38px 28px}.h .r{align-items:center}h1{font:700 25px IT;letter-spacing:-.2px}.h .m{font-size:14.5px;color:#C3CDDD;text-align:right;line-height:1.5}
.d{display:flex;justify-content:space-between;align-items:flex-end;margin-top:26px;padding-top:22px;border-top:1px solid #465875}.d span{font-size:16px;color:#C3CDDD;padding-bottom:5px}.d b{font:700 44px/1 IT;letter-spacing:-.8px}
.c{padding:26px 38px 30px}.to{margin-bottom:22px}.to b{font:700 21px IT}.to span{font-size:15.5px;color:#566176}
table{width:100%;border-collapse:collapse}td{padding:14px 0;border-top:1px solid #DDE2EA;font-size:15px;color:#566176}td b{display:block;font:700 19px IT;color:#1B2536;margin-bottom:2px}td:last-child{text-align:right;font:700 19px IT;color:#1B2536}
.s{border-top:2px solid #1C2F4F;padding-top:14px;font-size:16px;line-height:2;color:#566176}.s .t{color:#1B2536;font-weight:600}.s .z{border-top:1px solid #DDE2EA;margin-top:8px;padding-top:8px;color:#1C2F4F;font:700 22px/1.7 IT}
.w{margin-top:22px;font-size:14.5px;color:#566176}.w b{color:#1B2536;font-weight:600}</style>
<div class=h><div class=r><h1>Animal Vet Online</h1><div class=m>Bill 0001<br>28 Dec 2026</div></div><div class=d><span>Delivery par dena hai</span><b>Rs '''+n(due)+'''</b></div></div>
<div class=c><div class="r to"><b>Ali bhai</b><span>Liaquatabad, Karachi</span></div><table>'''+''.join(f'<tr><td><b>{p[0]}</b>{p[1]}, {p[2]} x {n(p[3])}</td><td>{n(p[2]*p[3])}</td></tr>' for p in P)+'</table><div class=s>'+''.join(f'<div class="r {c}"><span>{l}</span><span>{v}</span></div>' for l,v,c in [('Maal',n(sub),''),('Delivery',n(dl),''),('Discount','- '+n(ds),''),('Total',n(tot),'t'),('Advance','- '+n(adv),''),('Baqi','Rs '+n(due),'z')])+'''</div><div class="r w"><span>Shukriya Ali bhai.</span><span>WhatsApp <b>03XX XXXXXXX</b></span></div></div>'''
(S/'b4.html').write_text('<!DOCTYPE html>'+H)
