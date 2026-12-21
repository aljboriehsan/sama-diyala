# Printed A4 flyer of Iraqi Airways fares (21 Dec 2026). Page 794×1123 CSS px = 210×297 mm.
# PNG 300 dpi: W=794 H=1123 SCALE=3.125 node ../../07-أدوات/export_png.js "نشرة A4.html"  → 2481×3509
# PDF: node pdf.js  (vector text, A4, backgrounds printed)
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import FONTS, wa, NUMBERS, LOGO_W, G, M, GOLD, DG, LG

DOM=[('أربيل','EBL'),('السليمانية','ISU'),('البصرة','BSR')]; DOM_RT='200,000'; DOM_OW='125,000'
GROUPS=[
 ('تركيا',[('إسطنبول','IST','589,000','570,000',''),('إسطنبول – مطار صبيحة','SAW','550,000','535,000',''),
           ('أنقرة','ESB','538,000','525,000',''),('أنطاليا','AYT','555,000','540,000',''),('سامسون','SZF','491,000','475,000','')]),
 ('الدول العربية',[('بيروت','BEY','419,000','410,000',''),('عمّان','AMM','596,000','580,000',''),
           ('القاهرة','CAI','603,000','585,000',''),('مسقط','MCT','618,000','600,000','')]),
 ('آسيا وروسيا',[('موسكو','VKO','943,000','915,000',''),('دلهي','DEL','1,358,000','1,300,000','مفتوحة العودة'),
           ('بكين','PEK','2,130,000','2,050,000','عبر البصرة · مفتوحة العودة'),('غوانزو','CAN','2,675,000','2,550,000','مفتوحة العودة')]),
]
BIRD_W='../../06-مصادر-الشعار/العراقية/طائر العراقية - أبيض.png'
PIN='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
PHONE='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'

def sv(o,n): return f"{int(o.replace(',',''))-int(n.replace(',','')):,}"

def rows():
    out=''
    for g,items in GROUPS:
        out+=f'<tr class="grp"><td colspan="5">{g}</td></tr>'
        for c,code,old,new,note in items:
            nt=f' <small>{note}</small>' if note else ''
            out+=f'<tr><td class="c"><b>{c}</b>{nt}</td><td class="k">{code}</td><td class="o"><s>{old}</s></td><td class="v"><span>وفّر<b>{sv(old,new)}</b></span></td><td class="n">{new}</td></tr>'
    return out

html=f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{FONTS}
@page{{size:A4;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:794px;height:1123px;overflow:hidden;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{position:relative;width:794px;height:1123px;overflow:hidden;direction:rtl;font-family:T;color:{G}}}
.top{{position:absolute;left:0;right:0;top:0;height:168px;background:{G};display:flex;align-items:center;justify-content:space-between;padding:0 48px}}
.top::after{{content:"";position:absolute;left:0;right:0;bottom:-10px;height:6px;background:{GOLD}}}
.brand{{display:flex;flex-direction:column;align-items:center;color:#fff}}
.lockup{{display:flex;align-items:center;gap:12px}}
.lockup img{{height:62px;display:block}}
.lockup .nm{{font-weight:800;font-size:46px;line-height:1;white-space:nowrap;padding-bottom:6px}}
.tg{{margin-top:8px;font-weight:700;line-height:1.25;text-align:center;white-space:nowrap}}
.tg span{{display:block}}
.ia{{display:flex;align-items:center;gap:14px;color:#fff}}
.ia img{{height:40px;display:block}}
.ia div{{font-weight:800;font-size:20px;line-height:1.25}}
.ia i{{width:2px;height:64px;background:{GOLD};display:block}}
.ttl{{position:absolute;left:48px;right:48px;top:192px;display:flex;align-items:center;justify-content:space-between}}
.ttl h1{{font-weight:800;font-size:33px;line-height:1.15;white-space:nowrap}}
.ttl p{{margin-top:6px;font-weight:500;font-size:16px;color:#3c5a47}}
.ttl .badge{{font-weight:800;font-size:17px;color:{G};background:{GOLD};border-radius:99px;padding:7px 18px;white-space:nowrap}}
.dom{{position:absolute;left:48px;right:48px;top:286px;border:2px solid {G};border-radius:16px;display:flex;align-items:stretch;overflow:hidden}}
.dom .h{{background:{G};color:#fff;width:148px;white-space:nowrap;display:flex;flex-direction:column;justify-content:center;padding:0 18px}}
.dom .h b{{font-weight:800;font-size:22px}}
.dom .h span{{font-weight:500;font-size:13px;color:#CFE3D4;margin-top:2px}}
.dom .cs{{flex:1;display:flex;align-items:center;justify-content:space-evenly;gap:14px;padding:12px 8px}}
.dom .cs div{{text-align:center}}
.dom .cs b{{display:block;font-weight:800;font-size:20px;white-space:nowrap}}
.dom .cs small{{font-weight:700;font-size:12px;letter-spacing:1.5px;color:#6E8F78}}
.dom .pp{{display:flex;align-items:stretch;background:{LG}}}
.dom .pp div{{padding:10px 16px;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.dom .pp div+div{{border-right:1.5px solid rgba(14,77,44,.25)}}
.dom .pp span{{font-weight:500;font-size:13px;color:#3c5a47}}
.dom .pp b{{font-weight:800;font-size:23px;direction:ltr;white-space:nowrap}}
.dom .pp b i{{font-style:normal;font-weight:700;font-size:13px;color:{DG};margin-left:4px}}
table{{position:absolute;left:48px;right:48px;top:384px;width:698px;border-collapse:collapse}}
th{{background:{G};color:#fff;font-weight:700;font-size:14px;padding:9px 10px;text-align:right;white-space:nowrap}}
th:first-child{{border-radius:0 12px 0 0}} th:last-child{{border-radius:12px 0 0 0}}
th.o,th.n,th.k,th.v{{text-align:center}}
td.v{{text-align:center;padding:0 6px}}
td.v span{{display:inline-block;background:{LG};border:1px solid rgba(14,77,44,.18);color:{G};font-weight:700;font-size:13px;border-radius:99px;padding:3px 10px;white-space:nowrap;display:inline-flex;align-items:center;gap:6px}}
td.v span b{{direction:ltr;font-weight:800}}
td{{padding:0 14px;height:35px;border-bottom:1px solid #DCE8DF;font-size:17px;vertical-align:middle}}
tr.grp td{{height:28px;background:{LG};font-weight:800;font-size:15px;color:{DG};border-bottom:none;letter-spacing:.2px}}
td.c{{white-space:nowrap}}
td.c b{{font-weight:800;font-size:18px}}
td.c small{{display:inline-block;font-weight:700;font-size:12px;color:{DG};margin-right:10px}}
td.k{{text-align:center;font-weight:700;font-size:13px;letter-spacing:2px;color:#6E8F78;direction:ltr}}
td.o{{text-align:center;direction:ltr}}
td.o s{{font-weight:700;font-size:15px;color:#7d8a82;text-decoration:line-through;text-decoration-color:#D7262E;text-decoration-thickness:2px}}
td.n{{text-align:center;direction:ltr;font-weight:800;font-size:20px;white-space:nowrap}}
td.n::after{{content:" د.ع";font-weight:700;font-size:12px;color:{DG}}}
.note{{position:absolute;left:48px;right:48px;top:1000px;font-weight:500;font-size:13px;color:#3c5a47;text-align:center}}
.bot{{position:absolute;left:0;right:0;bottom:0;height:98px;background:{G};color:#fff;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:9px}}
.bot::before{{content:"";position:absolute;left:0;right:0;top:-10px;height:6px;background:{GOLD}}}
.nums{{display:flex;align-items:center;gap:22px}}
.nums .n{{direction:ltr;display:flex;align-items:center;gap:7px;font-weight:700;font-size:21px;word-spacing:-2px;white-space:nowrap}}
.nums .n i{{width:25px;height:25px;border-radius:50%;background:{GOLD};display:flex;align-items:center;justify-content:center}}
.nums .n i svg{{width:15px;height:15px}}
.nums .sp{{width:1.5px;height:22px;background:{GOLD};opacity:.6}}
.ad{{display:flex;align-items:center;gap:20px;font-weight:500;font-size:14px;color:#DCEBE0}}
.ad span{{display:flex;align-items:center;gap:6px}}
.ad svg{{width:15px;height:15px;color:{GOLD}}}
.ad b{{direction:ltr;font-weight:700;color:#fff}}
</style></head><body><div class="p">
<div class="top">
  <div class="brand"><div class="lockup" id="lockup"><img src="{LOGO_W}" alt=""><div class="nm">سماء ديالى</div></div>
  <div class="tg" id="tg"><span>الوكيل العام للخطوط الجوية العراقية</span><span>في محافظة ديالى</span></div></div>
  <div class="ia"><i></i><img src="{BIRD_W}" alt=""><div>الخطوط الجوية<br>العراقية</div></div>
</div>
<div class="ttl"><div><h1>أسعار تذاكر الخطوط الجوية العراقية</h1><p>الانطلاق من بغداد · الأسعار للشخص الواحد</p></div><div class="badge">خصومات جديدة</div></div>
<div class="dom"><div class="h"><b>داخل العراق</b><span>من بغداد</span></div>
  <div class="cs">{''.join(f'<div><b>{c}</b><small>{k}</small></div>' for c,k in DOM)}</div>
  <div class="pp"><div><span>ذهاب</span><b>{DOM_OW}<i>د.ع</i></b></div><div><span>ذهاب وإياب</span><b>{DOM_RT}<i>د.ع</i></b></div></div></div>
<table><thead><tr><th>الوجهة</th><th class="k">المطار</th><th class="o">السعر الرسمي</th><th class="v">التوفير</th><th class="n">ذهاب وإياب بعد الخصم</th></tr></thead>
<tbody>{rows()}</tbody></table>
<div class="note">السعر المشطوب هو السعر الرسمي قبل الخصم</div>
<div class="bot">
  <div class="nums">{'<span class="sp"></span>'.join(f'<span class="n"><i>{wa(G)}</i>{n}</span>' for n in NUMBERS)}</div>
  <div class="ad"><span>{PIN}بعقوبة – قرب كراج البحيرة</span><span><b>@SamaaDiyala</b></span></div>
</div>
</div>
<script>document.fonts.ready.then(()=>{{
const l=document.getElementById('lockup'),t=document.getElementById('tg'),a=t.children[0],W=l.getBoundingClientRect().width;
let f=30;t.style.fontSize=f+'px';while(a.getBoundingClientRect().width>W&&f>8){{f-=.25;t.style.fontSize=f+'px';}}
let ws=0;for(let i=0;i<60;i++){{const d=W-a.getBoundingClientRect().width;if(Math.abs(d)<.3)break;ws+=d/4*.9;a.style.wordSpacing=ws+'px';}}
// place the note just under the table
const tb=document.querySelector('table').getBoundingClientRect();document.querySelector('.note').style.top=(tb.bottom+12)+'px';
document.body.dataset.ready='1'}})</script></body></html>'''
open(os.path.join(D,'نشرة A4.html'),'w').write(html); print('ok')
