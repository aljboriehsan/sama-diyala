# Iraqi Airways price list (20 Dec 2026) — post 1080×1350 and story 1080×1920, round trip from Baghdad.
# Prices: approved after-discount table (15-الأسعار/تذاكر العراقية.md) + Cairo/Muscat updates (19 Dec)
# + Beijing/Guangzhou (20 Dec, open return). Export: node ../../07-أدوات/export_png.js (story with H=1920).
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import *

# (city, code, old, new, note) — sorted from the lowest price
ROWS=[
 ('بيروت','BEY','419,000','410,000',''),
 ('سامسون','SZF','491,000','475,000',''),
 ('أنقرة','ESB','538,000','525,000',''),
 ('إسطنبول','SAW','550,000','535,000','مطار صبيحة'),
 ('أنطاليا','AYT','555,000','540,000',''),
 ('إسطنبول','IST','589,000','570,000',''),
 ('عمّان','AMM','596,000','580,000',''),
 ('القاهرة','CAI','603,000','585,000',''),
 ('مسقط','MCT','618,000','600,000',''),
 ('موسكو','VKO','943,000','915,000',''),
 ('دلهي','DEL','1,358,000','1,300,000','مفتوحة العودة'),
 ('بكين','PEK','2,130,000','2,050,000','عبر البصرة · مفتوحة العودة'),
 ('غوانزو','CAN','2,675,000','2,550,000','مفتوحة العودة'),
]
BIRD='../../06-مصادر-الشعار/العراقية/طائر العراقية - أخضر.png'

def row(c,code,old,new,note):
    nt=f'<em>{note}</em>' if note else ''
    return f'''<div class="r"><div class="ct"><div class="cn">{c}<small>{code}</small></div>{nt}</div>
<div class="pr"><s>{old}<u></u></s><b>{new}<i>د.ع</i></b></div></div>'''

CSS=f'''
.pl{{background:linear-gradient(180deg,#FFFFFF 0%,{LG} 100%)}}
.hd{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center}}
.hd .t{{display:flex;align-items:center;gap:18px;font-weight:800;color:{G};white-space:nowrap}}
.hd .t img{{display:block}}
.hd .st{{margin-top:12px;display:flex;align-items:center;gap:14px;font-weight:700;color:#fff;background:{G};border-radius:99px}}
.hd .st b{{color:{GOLD};font-weight:800}}
.tbl{{position:absolute;display:grid}}
.r{{position:relative;background:#fff;border-radius:22px;border:2px solid rgba(14,77,44,.07);box-shadow:0 10px 26px rgba(14,77,44,.10);display:flex;align-items:center;justify-content:space-between;overflow:hidden}}
.r::before{{content:"";position:absolute;right:0;top:0;bottom:0;width:8px;background:{GOLD}}}
.cn{{font-weight:800;color:{G};white-space:nowrap;line-height:1.05}}
.cn small{{font-weight:700;color:#6E8F78;letter-spacing:2px;direction:ltr;display:inline-block}}
.ct em{{display:block;font-style:normal;font-weight:700;color:{DG};white-space:nowrap}}
.pr{{display:flex;flex-direction:column;align-items:flex-start;direction:rtl}}
.pr s{{position:relative;text-decoration:none;font-weight:700;color:#7d8a82;direction:ltr;line-height:1}}
.pr s u{{position:absolute;left:-4px;right:-4px;top:50%;height:3px;background:#D7262E;transform:rotate(-8deg);border-radius:2px}}
.pr b{{font-weight:800;color:{G};direction:ltr;white-space:nowrap;line-height:1.05;display:flex;align-items:baseline;gap:6px;flex-direction:row-reverse}}
.pr b i{{font-style:normal;font-weight:700;color:{DG}}}
.foot{{position:absolute;left:0;right:0;text-align:center;font-weight:700;color:{G}}}
'''
POST='''
.hd{top:268px}.hd .t{font-size:48px}.hd .t img{height:44px}
.hd .st{font-size:28px;padding:8px 28px}
.tbl{left:48px;right:48px;top:418px;grid-template-rows:repeat(7,88px);grid-auto-flow:column;grid-template-columns:1fr 1fr;gap:10px 18px}
.r{padding:0 26px 0 22px}
.cn{font-size:36px}.cn small{font-size:19px;margin-right:10px}
.ct em{font-size:18px;margin-top:4px}
.pr s{font-size:21px}.pr b{font-size:38px}.pr b i{font-size:20px}
.foot{top:1100px;font-size:24px}
'''
STORY='''
html,body,.s{height:1920px}
.brand{top:196px}
.hd{top:392px}.hd .t{font-size:52px}.hd .t img{height:48px}
.hd .st{font-size:31px;padding:9px 32px}
.tbl{left:70px;right:70px;top:540px;grid-template-rows:repeat(13,62px);gap:7px}
.r{padding:0 34px 0 30px}
.cn{font-size:35px}.cn small{font-size:19px;margin-right:12px}
.ct em{font-size:19px;margin-right:16px;display:inline}
.ct{display:flex;align-items:baseline}
.pr{flex-direction:row;align-items:baseline;gap:18px}
.pr s{font-size:22px}.pr b{font-size:38px}.pr b i{font-size:21px}
.foot{top:1448px;font-size:25px}
'''
def build(story):
    body=f'''<div class="s pl">{brand(False)}
<div class="hd"><div class="t"><img src="{BIRD}" alt="">أسعار تذاكر الخطوط الجوية العراقية</div>
<div class="st">ذهاب وإياب من بغداد · <b>بعد الخصم</b></div></div>
<div class="tbl">{''.join(row(*r) for r in ROWS)}</div>
<div class="foot">الأسعار للشخص الواحد، والسعر المشطوب هو السعر الرسمي قبل الخصم</div>
{numbers(True, bg=G) if not story else ''}</div>'''
    if story:
        body=body.replace('</div>\n','</div>\n',1)
        body=body[:-6]+'<div class="sn">'+numbers(True,bg=G)+'</div></div>'
    return page(body, CSS+(STORY if story else POST)+('.sn .nums{bottom:262px;border-radius:0}.sn .stripes{bottom:366px!important}' if story else ''))
open(os.path.join(D,'قائمة الأسعار.html'),'w').write(build(False))
open(os.path.join(D,'قائمة الأسعار - ستوري.html'),'w').write(build(True))
print('ok')
