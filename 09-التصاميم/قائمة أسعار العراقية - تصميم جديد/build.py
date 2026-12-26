# Iraqi Airways price list, new design (26 Dec 2026): dark green, one boarding-pass card per region.
# Round trip from Baghdad after discount, old official price struck. Guangzhou 2,575,000 (Ihsan, 26 Dec 2026).
# Delhi is left out: Iraqi Airways flights to India are suspended from 23 Dec 2026.
# Export: node ../../07-أدوات/export_png.js "قائمة الأسعار - تصميم جديد.html"
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import *

# (region, [(city, code, old, new, note)]) — each region sorted from the lowest price
GROUPS=[
 ('تركيا',[('سامسون','SZF','491,000','475,000',''),('أنقرة','ESB','538,000','525,000',''),
           ('إسطنبول','SAW','550,000','535,000','مطار صبيحة'),('أنطاليا','AYT','555,000','540,000',''),
           ('إسطنبول','IST','589,000','570,000','')]),
 ('الدول<br>العربية',[('بيروت','BEY','419,000','410,000',''),('عمّان','AMM','596,000','580,000',''),
           ('القاهرة','CAI','603,000','585,000',''),('مسقط','MCT','618,000','600,000','')]),
 ('آسيا<br>وروسيا',[('موسكو','VKO','943,000','915,000',''),('بكين','PEK','2,130,000','2,050,000','عبر البصرة · مفتوحة العودة'),
           ('غوانزو','CAN','2,675,000','2,575,000','مباشرة · مفتوحة العودة')]),
]
DOM_CITIES='أربيل · السليمانية · البصرة'; DOM_RT='200,000'; DOM_OW='125,000'
BIRD_W='../../06-مصادر-الشعار/العراقية/طائر العراقية - أبيض.png'
PLANE='<svg viewBox="0 0 24 24"><path fill="#0E4D2C" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>'

def item(c,code,old,new,note):
    nt=f'<em>{note}</em>' if note else ''
    return f'''<div class="it"><div class="ct"><div class="cn">{c}<small>{code}</small></div>{nt}</div>
<div class="pr"><s>{old}<u></u></s><b>{new}<i>د.ع</i></b></div></div>'''

def card(name, items, one=False):
    lines=len(items) if one else (len(items)+1)//2
    return f'''<div class="card{' one' if one else ''}" style="--n:{lines}"><div class="stub"><i>{PLANE}</i><span>{name}</span></div>
<div class="body">{''.join(item(*x) for x in items)}</div></div>'''

CSS=f'''
.s{{background:radial-gradient(120% 70% at 50% 0%,#17663C 0%,{G} 55%,#0A3A21 100%)}}
.s::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(-58deg,rgba(201,164,76,.05) 0 2px,transparent 2px 46px)}}
.brand{{top:56px}}
.hd{{position:absolute;left:0;right:0;top:252px;display:flex;flex-direction:column;align-items:center;z-index:5}}
.hd .t{{display:flex;align-items:center;gap:16px;font-weight:800;font-size:46px;color:#fff;white-space:nowrap}}
.hd .t img{{height:42px;display:block}}
.hd .st{{margin-top:12px;font-weight:800;font-size:26px;color:{G};background:linear-gradient(180deg,#E3C67A,{GOLD});border-radius:99px;padding:7px 28px}}
.dom{{position:absolute;left:48px;right:48px;top:398px;height:86px;border-radius:20px;border:2px solid rgba(201,164,76,.75);background:rgba(255,255,255,.07);display:flex;align-items:center;justify-content:space-between;padding:0 30px;color:#fff;z-index:5}}
.dom em{{display:block;font-style:normal;font-weight:700;font-size:21px;color:{GOLD}}}
.dom .dc{{font-weight:800;font-size:33px;white-space:nowrap;line-height:1.1}}
.dom .dp{{display:flex;align-items:center;gap:24px}}
.dom .dp small{{display:block;font-weight:500;font-size:19px;color:#CFE3D4;line-height:1.1}}
.dom .dp b{{font-weight:800;font-size:36px;direction:ltr;white-space:nowrap;display:flex;align-items:baseline;gap:6px;flex-direction:row-reverse;line-height:1.05}}
.dom .dp b i{{font-style:normal;font-weight:700;font-size:19px;color:{GOLD}}}
.dom .dp span{{width:2px;height:48px;background:{GOLD};opacity:.7}}
.cards{{position:absolute;left:48px;right:48px;top:500px;display:flex;flex-direction:column;gap:12px;z-index:5}}
.card{{display:flex;height:calc(var(--n) * 70px + 20px);filter:drop-shadow(0 10px 18px rgba(0,0,0,.22))}}
.stub{{width:150px;flex:none;background:linear-gradient(160deg,#E6CB82,{GOLD} 60%,#B8933E);border-radius:0 20px 20px 0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;color:{G};text-align:center;
  -webkit-mask:radial-gradient(circle at 0 0,transparent 13px,#000 13.5px) top/100% 51% no-repeat,radial-gradient(circle at 0 100%,transparent 13px,#000 13.5px) bottom/100% 51% no-repeat}}
.stub i{{width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,.55);display:flex;align-items:center;justify-content:center}}
.stub i svg{{width:24px;height:24px;transform:rotate(-90deg)}}
.stub span{{font-weight:800;font-size:28px;line-height:1.15}}
.body{{flex:1;background:#fff;border-radius:20px 0 0 20px;border-right:2.5px dashed #C9D8CD;padding:10px 26px;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:70px;column-gap:34px;
  -webkit-mask:radial-gradient(circle at 100% 0,transparent 13px,#000 13.5px) top/100% 51% no-repeat,radial-gradient(circle at 100% 100%,transparent 13px,#000 13.5px) bottom/100% 51% no-repeat}}
.card.one .body{{grid-template-columns:1fr}}
.card.one .ct{{display:flex;align-items:baseline;gap:16px}}
.card.one .ct em{{font-size:19px}}
.it{{display:flex;align-items:center;justify-content:space-between;border-bottom:1.5px dashed #DCE7DF}}
.body .it:nth-last-child(1),.card:not(.one) .body .it:nth-last-child(2):nth-child(odd),.card:not(.one) .body .it:nth-child(4):nth-last-child(2){{border-bottom:0}}
.cn{{font-weight:800;font-size:33px;color:{G};white-space:nowrap;line-height:1.05}}
.cn small{{font-weight:700;font-size:17px;color:#6E8F78;letter-spacing:2px;direction:ltr;display:inline-block;margin-right:8px}}
.ct em{{display:block;font-style:normal;font-weight:700;font-size:16px;color:{DG};white-space:nowrap;margin-top:3px}}
.pr{{display:flex;flex-direction:column;align-items:flex-start}}
.pr s{{position:relative;text-decoration:none;font-weight:700;font-size:19px;color:#83918A;direction:ltr;line-height:1}}
.pr s u{{position:absolute;left:-4px;right:-4px;top:50%;height:3px;background:#D7262E;transform:rotate(-8deg);border-radius:2px}}
.pr b{{font-weight:800;font-size:35px;color:{G};direction:ltr;white-space:nowrap;line-height:1.05;display:flex;align-items:baseline;gap:6px;flex-direction:row-reverse}}
.pr b i{{font-style:normal;font-weight:700;font-size:18px;color:{DG}}}
.foot{{position:absolute;left:0;right:0;top:1166px;text-align:center;font-weight:500;font-size:20px;color:#CFE3D4;z-index:5}}
'''
body=f'''<div class="s">{brand(True)}
<div class="hd"><div class="t"><img src="{BIRD_W}" alt="">أسعار تذاكر الخطوط الجوية العراقية</div>
<div class="st">ذهاب وإياب من بغداد · بعد الخصم</div></div>
<div class="dom"><div><em>داخل العراق</em><div class="dc">{DOM_CITIES}</div></div>
<div class="dp"><div><small>ذهاب وإياب</small><b>{DOM_RT}<i>د.ع</i></b></div><span></span><div><small>ذهاب</small><b>{DOM_OW}<i>د.ع</i></b></div></div></div>
<div class="cards">{''.join(card(n,i,k==2) for k,(n,i) in enumerate(GROUPS))}</div>
<div class="foot">الأسعار للشخص الواحد، والسعر المشطوب هو السعر الرسمي قبل الخصم</div>
{numbers(True, bg='#0A3A21')}</div>'''
open(os.path.join(D,'قائمة الأسعار - تصميم جديد.html'),'w').write(page(body, CSS))
print('ok')
