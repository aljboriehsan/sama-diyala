# Internal tour-program price sheet from the supplier sheet (21 Dec 2026). A4 portrait, flows to pages.
# python3 build.py && node pdf.js
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import FONTS, LOGO_W, G, GOLD, DG, LG
_='—'
# program, airline, duration, sale, cost, shown, note
IQD=[
 ('مسقط بلا طيران',_,'4 أيام','300,000','270,000','300,000','إقامة فقط'),
 ('كيش (تبويب 1)','الإيرانية','5 أيام','435,000','425,000','450,000','8 أيام: 485,000'),
 ('كيش (تبويب 2)','الإيرانية','4 أيام (جمعة)','465,000','460,000','485,000','5 أيام 500,000 · 8 أيام 550,000'),
 ('بيروت','العراقية / أور وفلاي أربيل','4 أيام','530,000','510,000','535,000',''),
 ('إسطنبول','فلاي بغداد','4 أيام','550,000','540,000','565,000',''),
 ('شمال إيران','الإيرانية','8 أيام','575,000','550,000','575,000','جديد'),
 ('مسقط','العراقية / السلام العماني','5 أيام','640,000','610,000','640,000','4 أيام: 650,000'),
 ('بيروت رأس السنة','العراقية','4 أو 6 أيام','680,000','650,000','680,000',''),
 ('إسطنبول رأس السنة','فلاي بغداد','4 أيام','725,000','700,000','725,000','⚠ سطر 6 أيام (كنسينغتون): البيع أقل من التسديد'),
 ('مسقط رأس السنة',_,'6 أيام','760,000','730,000','760,000',''),
 ('إسطنبول كل يوم','العراقية','6 أيام','825,000','800,000','825,000','جديد'),
 ('دبي رأس السنة',_,'4 أيام','860,000','830,000','860,000',''),
 ('طرابزون فقط','العراقية','8 أيام','875,000','850,000','875,000','جديد'),
 ('دبي شهر 1',_,'8 أيام','930,000','900,000','930,000',''),
 ('طرابزون وإسطنبول','فلاي بغداد','8 أيام','1,100,000','1,075,000','1,100,000',''),
 ('كأس السوبر الإسباني','العراقية','8 أيام','1,100,000','1,075,000','1,100,000',''),
 ('دبي (مؤتمر AEEDC)','العراقية','5 أيام','1,180,000','1,150,000','1,180,000','جديد'),
 ('تونس','العراقية','8 أيام','1,200,000','1,180,000','1,205,000','جديد'),
 ('أنطاليا وإسطنبول','العراقية','8 أيام','1,250,000','1,225,000','1,250,000','جديد'),
 ('كأس الخليج 27 (جدة)',_,'10 أيام','1,550,000','1,525,000','1,550,000','جديد'),
 ('جورجيا رأس السنة','العراقية','8 أيام','1,680,000','1,650,000','1,680,000',''),
 ('الأردن رأس السنة','الملكية الأردنية','8 أيام','1,880,000','1,850,000','1,880,000','عاد إلى الجدول'),
 ('قبرص التركية','AJet','8 أيام','1,950,000','1,920,000','1,950,000','جديد'),
 ('الرحلة البحرية من القاهرة إلى إسطنبول','العراقية','8 أيام','2,250,000','2,200,000','2,250,000',''),
 ('المالديف','القطرية','5 أيام','3,025,000','2,975,000','3,025,000',''),
]
USD=[
 ('ماليزيا بلا طيران',_,'8 ليالٍ','500$','475$','إقامة فقط'),
 ('القاهرة فقط ورأس السنة','مصر للطيران','8 أيام','810$','785$',''),
 ('شرم الشيخ 26','العراقية','8 أيام','810$','800$','⚠ الفرق 10$: يُحسب بالتسديد + 25,000'),
 ('الغردقة (إقامة بلا طيران)',_,'8 أيام','825$','815$','⚠ الفرق 10$: يُحسب بالتسديد + 25,000'),
 ('شرم الشيخ رأس السنة','العراقية','8 أيام','950$','925$',''),
 ('تايلند (بانكوك فقط)',_,'10 أيام','1,100$','1,075$','بانكوك وبوكيت 1,275$'),
 ('ماليزيا','العراقية','10 أيام','1,300$','1,275$','تبويب ثانٍ بـ1,400$'),
 ('ماليزيا رأس السنة','العراقية','10 أيام','1,425$','1,400$','القطرية 1,500$'),
]
def tr(cells): return '<tr>'+''.join(cells)+'</tr>'
def nt(n):
    cls=' w' if n.startswith('⚠') else (' n' if n in ('جديد','عاد إلى الجدول') else '')
    return f'<td class="nt{cls}">{n}</td>'
iq=''.join(tr([f'<td class="c">{p}</td>',f'<td class="a">{a}</td>',f'<td class="du">{d}</td>',f'<td class="pr">{s}</td>',f'<td class="pr co">{c}</td>',f'<td class="sh">{x}</td>',nt(n)]) for p,a,d,s,c,x,n in IQD)
us=''.join(tr([f'<td class="c">{p}</td>',f'<td class="a">{a}</td>',f'<td class="du">{d}</td>',f'<td class="pr">{s}</td>',f'<td class="pr co">{c}</td>',nt(n)]) for p,a,d,s,c,n in USD)
html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{FONTS}
@page{{size:A4;margin:12mm 0 14mm}}
@page:first{{margin-top:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{width:794px;direction:rtl;font-family:T;color:{G}}}
.top{{position:relative;height:96px;background:{G};display:flex;align-items:center;justify-content:space-between;padding:0 34px;color:#fff;margin-bottom:22px}}
.top::after{{content:"";position:absolute;left:0;right:0;bottom:-7px;height:4px;background:{GOLD}}}
.lk{{display:flex;align-items:center;gap:10px}} .lk img{{height:42px}} .lk .nm{{font-weight:800;font-size:28px;padding-bottom:4px;white-space:nowrap}}
.tt{{text-align:center}} .tt h1{{font-weight:800;font-size:23px}} .tt p{{font-weight:500;font-size:12px;color:#CFE3D4;margin-top:3px}}
.in{{display:flex;flex-direction:column;align-items:flex-end;gap:4px}}
.in b{{background:#D7262E;color:#fff;font-weight:800;font-size:12.5px;border-radius:99px;padding:4px 12px;white-space:nowrap}}
.in span{{font-weight:500;font-size:11px;color:#CFE3D4}}
.w0{{padding:0 30px}}
h2{{font-weight:800;font-size:18px;margin:14px 0 8px;display:flex;align-items:center;gap:10px}}
h2 small{{font-weight:500;font-size:12px;color:#3c5a47}}
table{{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}}
thead{{display:table-header-group}} tr{{break-inside:avoid}}
th{{background:{G};color:#fff;font-weight:700;font-size:12.5px;padding:6px 6px;text-align:center;white-space:nowrap}}
th:first-child{{border-radius:0 9px 0 0;text-align:right;padding-right:10px}} th:last-child{{border-radius:9px 0 0 0}}
td{{height:30px;padding:3px 6px;border-bottom:1px solid #DCE8DF;font-size:13px;text-align:center;vertical-align:middle}}
tbody tr:nth-child(even) td{{background:#F6FAF7}}
td.c{{text-align:right;padding-right:10px;font-weight:800;font-size:13.5px}}
td.a{{font-weight:500;font-size:11.5px;color:#3c5a47}}
td.du{{font-weight:500;font-size:12px;white-space:nowrap}}
td.pr{{font-weight:700;direction:ltr;white-space:nowrap;color:#2b4a37}}
td.co{{color:#7d8a82}}
td.sh{{font-weight:800;font-size:14.5px;direction:ltr;white-space:nowrap;background:{LG}!important;color:{G}}}
td.nt{{text-align:right;font-weight:500;font-size:11px;color:#3c5a47;line-height:1.3;width:170px}}
td.nt.w{{color:#B3261E;font-weight:700}} td.nt.n{{color:{DG};font-weight:700}}
.notes{{margin:16px 0 0;border:1.5px solid {G};border-radius:12px;padding:12px 16px;font-size:12px;line-height:1.7;break-inside:avoid}}
.notes b{{font-weight:800}}
</style></head><body>
<div class="top"><div class="lk"><img src="{LOGO_W}" alt=""><div class="nm">سماء ديالى</div></div>
<div class="tt"><h1>أسعار البرامج السياحية</h1><p>أقل سعر لكل برنامج · للشخص الواحد</p></div>
<div class="in"><b>داخلي · لا يُنشر</b><span>محدّث 21 كانون الأول 2026</span></div></div>
<div class="w0">
<h2>البرامج بالدينار <small>المعروض = الأكبر بين البيع والتسديد + 25,000</small></h2>
<table><thead><tr><th>البرنامج</th><th>الطيران</th><th>أقل مدة</th><th>البيع</th><th>التسديد</th><th>المعروض</th><th>ملاحظة</th></tr></thead><tbody>{iq}</tbody></table>
<h2 style="break-before:page;margin-top:0">البرامج بالدولار <small>تُحوَّل بسعر الصرف المعتمد قبل النشر</small></h2>
<table><thead><tr><th>البرنامج</th><th>الطيران</th><th>أقل مدة</th><th>البيع</th><th>التسديد</th><th>ملاحظة</th></tr></thead><tbody>{us}</tbody></table>
<div class="notes"><b>ملاحظات:</b> "—" في خانة الطيران تعني أن الجدول لا يذكر الطيران أو أن البرنامج إقامة فقط. 
لم تدخل القائمة: تبويبات أسعار الفنادق بالليلة (إسطنبول وبيروت)، وتبويب تذاكر كأس السوبر (لا سعر فيه)، والعمرة. 
عمود التسديد داخلي ولا يظهر في أي منشور.</div>
</div>
<script>document.fonts.ready.then(()=>{{document.body.dataset.ready='1'}})</script></body></html>'''
open(os.path.join(D,'أسعار البرامج السياحية.html'),'w').write(html); print('ok')
