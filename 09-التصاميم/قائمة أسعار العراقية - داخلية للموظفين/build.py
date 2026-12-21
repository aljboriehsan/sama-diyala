# Internal staff fare sheet, Iraqi Airways (21 Dec 2026). Landscape A4: 1123×794 CSS px.
# PNG 300 dpi: W=1123 H=794 SCALE=3.125 node ../../07-أدوات/export_png.js "قائمة داخلية.html"  → 3509×2481
# PDF: node pdf.js
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import FONTS, LOGO_W, G, GOLD, DG, LG

DOM=[('أربيل','EBL'),('السليمانية','ISU'),('البصرة','BSR')]; DOM_OW='125,000'; DOM_RT='200,000'
_='—'
# city, code, OW Y, OW B, OW official, OW after, RT Y, RT B, RT official, RT after, note
GROUPS=[
 ('تركيا',[
  ('إسطنبول','IST','437,000','349,000',_,_,'796,000','638,000','589,000','570,000','المطار الجديد'),
  ('إسطنبول صبيحة','SAW','423,000','328,000',_,_,'762,000','596,000','550,000','535,000',''),
  ('أنقرة','ESB','388,000','327,000',_,_,'706,000','595,000','538,000','525,000',''),
  ('أنطاليا','AYT','381,000','349,000',_,_,'689,000','629,000','555,000','540,000',''),
  ('سامسون','SZF','350,000','321,000',_,_,'625,000','575,000','491,000','475,000','')]),
 ('الدول العربية',[
  ('بيروت','BEY','297,000','252,000',_,_,'561,000','480,000','419,000','410,000',''),
  ('عمّان','AMM','413,000','320,000',_,_,'837,000','672,000','596,000','580,000',''),
  ('القاهرة','CAI','415,000','367,000',_,_,'768,000','678,000','603,000','585,000',''),
  ('مسقط','MCT','380,000','350,000',_,_,'709,000','656,000','618,000','600,000','')]),
 ('آسيا وروسيا',[
  ('موسكو','VKO','528,000',_,_,_,'943,000',_,'943,000','915,000','فنوكوفو'),
  ('دلهي','DEL','752,000','647,000',_,_,'1,358,000','1,168,000','1,358,000','1,300,000','مفتوحة العودة · محددة العودة 975,000'),
  ('بكين','PEK',_,_,'1,185,000','1,130,000',_,_,'2,130,000','2,050,000','عبر البصرة · مفتوحة العودة'),
  ('غوانزو','CAN',_,_,'1,490,000','1,420,000',_,_,'2,675,000','2,550,000','مباشرة · مفتوحة العودة')]),
]
def num(x): return int(x.replace(',',''))
def sv(o,n): return _ if _ in (o,n) else f'{num(o)-num(n):,}'
def cell(v,cls=''): return f'<td class="{cls}{" na" if v==_ else ""}">{v}</td>'
def disc(o,n):
    if n==_: return '<td class="d na">—</td>'
    return f'<td class="d"><s>{o}</s><b>{n}</b></td>'

def rows():
    out=''
    for g,items in GROUPS:
        out+=f'<tr class="grp"><td colspan="11">{g}</td></tr>'
        for c,k,oy,ob,oo,oa,ry,rb,ro,ra,note in items:
            out+=(f'<tr><td class="c"><b>{c}</b></td><td class="k">{k}</td>'
                  +cell(oy,'pr')+cell(ob,'pr')+disc(oo,oa)+
                  '<td class="gap"></td>'+cell(ry,'pr')+cell(rb,'pr')+disc(ro,ra)+
                  f'<td class="v">{sv(ro,ra)}</td><td class="nt">{note}</td></tr>')
    return out

html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{FONTS}
@page{{size:A4 landscape;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1123px;height:794px;overflow:hidden;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{position:relative;width:1123px;height:794px;overflow:hidden;direction:rtl;font-family:T;color:{G}}}
.top{{position:absolute;left:0;right:0;top:0;height:84px;background:{G};display:flex;align-items:center;justify-content:space-between;padding:0 36px;color:#fff}}
.top::after{{content:"";position:absolute;left:0;right:0;bottom:-7px;height:4px;background:{GOLD}}}
.lockup{{display:flex;align-items:center;gap:10px}}
.lockup img{{height:44px;display:block}}
.lockup .nm{{font-weight:800;font-size:31px;line-height:1;white-space:nowrap;padding-bottom:4px}}
.ttl{{text-align:center}}
.ttl h1{{font-weight:800;font-size:25px;line-height:1.2;white-space:nowrap}}
.ttl p{{font-weight:500;font-size:13px;color:#CFE3D4;margin-top:2px}}
.int{{display:flex;flex-direction:column;align-items:flex-end;gap:4px}}
.int b{{background:#D7262E;color:#fff;font-weight:800;font-size:14px;border-radius:99px;padding:4px 14px;white-space:nowrap}}
.int span{{font-weight:500;font-size:12px;color:#CFE3D4}}
.dom{{position:absolute;left:36px;right:36px;top:104px;height:46px;border:1.5px solid {G};border-radius:12px;display:flex;align-items:stretch;overflow:hidden}}
.dom .h{{background:{G};color:#fff;padding:0 16px;display:flex;align-items:center;font-weight:800;font-size:17px;white-space:nowrap}}
.dom .cs{{flex:1;display:flex;align-items:center;gap:26px;padding:0 20px;font-weight:800;font-size:17px}}
.dom .cs small{{font-weight:700;font-size:11px;letter-spacing:1.5px;color:#6E8F78;margin-right:6px;direction:ltr;display:inline-block}}
.dom .pp{{display:flex;align-items:stretch;background:{LG}}}
.dom .pp div{{padding:0 18px;display:flex;align-items:center;gap:8px;white-space:nowrap}}
.dom .pp div+div{{border-right:1.5px solid rgba(14,77,44,.25)}}
.dom .pp span{{font-weight:500;font-size:13px;color:#3c5a47}}
.dom .pp b{{font-weight:800;font-size:19px;direction:ltr}}
.dom .tag{{display:flex;align-items:center;padding:0 14px;font-weight:700;font-size:12px;color:{DG};white-space:nowrap}}
table{{position:absolute;left:36px;right:36px;top:164px;width:1051px;border-collapse:collapse;font-variant-numeric:tabular-nums}}
th{{background:{G};color:#fff;font-weight:700;font-size:13px;padding:5px 6px;text-align:center;white-space:nowrap}}
thead tr:first-child th{{font-size:14px;font-weight:800}}
thead tr:first-child th.ow,thead tr:first-child th.rt{{background:{DG};color:#fff}}
thead tr:first-child th:first-child{{border-radius:0 10px 0 0}} thead tr:first-child th:last-child{{border-radius:10px 0 0 0}}
th.gap,td.gap{{background:transparent!important;width:8px;padding:0;border:none}}
td{{height:34px;padding:0 6px;border-bottom:1px solid #DCE8DF;font-size:15px;vertical-align:middle;text-align:center;white-space:nowrap}}
tr.grp td{{height:25px;background:{LG};font-weight:800;font-size:13px;color:{DG};text-align:right;padding-right:10px;border-bottom:none}}
td.c{{text-align:right;padding-right:10px}} td.c b{{font-weight:800;font-size:16px}}
td.k{{font-weight:700;font-size:12px;letter-spacing:1.5px;color:#6E8F78;direction:ltr}}
td.pr{{font-weight:700;direction:ltr;color:#2b4a37}}
td.na{{color:#b6c4ba;font-weight:500}}
td.d{{direction:ltr}}
td.d s{{font-weight:700;font-size:12px;color:#7d8a82;text-decoration-color:#D7262E;text-decoration-thickness:1.5px;margin-right:6px}}
td.d b{{font-weight:800;font-size:16.5px;color:{G}}}
td.v{{font-weight:700;font-size:13px;color:{DG};direction:ltr}}
td.nt{{text-align:right;font-weight:500;font-size:12px;color:#3c5a47;white-space:normal;line-height:1.25;width:150px}}
.foot{{position:absolute;left:36px;right:36px;bottom:14px;display:flex;justify-content:space-between;gap:16px;font-weight:500;font-size:11.5px;color:#3c5a47;line-height:1.4}}
.foot b{{font-weight:800;color:{G}}}
</style></head><body><div class="p">
<div class="top">
  <div class="lockup"><img src="{LOGO_W}" alt=""><div class="nm">سماء ديالى</div></div>
  <div class="ttl"><h1>أسعار تذاكر الخطوط الجوية العراقية</h1><p>الانطلاق من بغداد · الأسعار بالدينار العراقي للشخص الواحد</p></div>
  <div class="int"><b>داخلي لموظفي الحجز · لا يُنشر</b><span>محدّث 21 كانون الأول 2026</span></div>
</div>
<div class="dom"><div class="h">داخل العراق</div>
  <div class="cs">{''.join(f'<span>{c}<small>{k}</small></span>' for c,k in DOM)}</div>
  <div class="tag">سعر ثابت بلا خصم</div>
  <div class="pp"><div><span>ذهاب</span><b>{DOM_OW}</b></div><div><span>ذهاب وإياب</span><b>{DOM_RT}</b></div></div></div>
<table><thead>
<tr><th rowspan="2">الوجهة</th><th rowspan="2">المطار</th><th class="ow" colspan="3">ذهاب</th><th class="gap" rowspan="2"></th><th class="rt" colspan="4">ذهاب وإياب</th><th rowspan="2">ملاحظة</th></tr>
<tr><th>Y</th><th>B</th><th>بعد الخصم</th><th>Y</th><th>B</th><th>بعد الخصم</th><th>التوفير</th></tr>
</thead><tbody>{rows()}</tbody></table>
<div class="foot"><div><b>بعد الخصم:</b> السعر المشطوب هو السعر الرسمي قبل الخصم، والكبير سعر البيع الحالي. <b>—</b> غير متوفر أو لا خصم عليه.</div>
<div>أسعار Y وB من جدول العراقية (27 تشرين الثاني 2026) · الخصومات حتى 20 كانون الأول 2026</div></div>
</div>
<script>document.fonts.ready.then(()=>{{document.body.dataset.ready='1'}})</script></body></html>'''
open(os.path.join(D,'قائمة داخلية.html'),'w').write(html); print('ok')
