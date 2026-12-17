# Carousel "تأشيرتك من عندنا" — cover + 5 visa slides, 1080×1350 (export ×2 with 07-أدوات/export_png.js).
# Prices: approved 16–17 Dec 2026 (cost × 1,700 + 10,000, rounded up to 5,000). Supplier info never shown.
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import *

def money(n): return f'{n:,}'
V=[
 dict(key='مسقط', title='تأشيرة مسقط', img='صور الريل (أرسلها إحسان)/مسقط - المدينة والبحر.jpg', pos='50% 62%',
      opts=[('10 أيام','الإصدار خلال 1 إلى 3 أيام عمل',40000),('30 يوماً','الإصدار خلال 1 إلى 3 أيام عمل',110000)]),
 dict(key='الأردن', title='تأشيرة الأردن', img='الأردن - الخزنة في البتراء نهاراً (الأصل).jpg', pos='50% 40%',
      opts=[('إلكترونية','12 إلى 14 يوماً',45000),('عادية','8 إلى 10 أيام عمل',65000),('متعددة الدخول لسنة','20 إلى 25 يوم عمل',80000),
            ('سريعة','6 أيام عمل',95000),('عاجلة','5 أيام عمل',115000),('فورية','خلال 24 ساعة',215000)]),
 dict(key='تايلند', title='تأشيرة تايلند', img='بانكوك - معبد وات أرون (أرسلها إحسان).jpg', pos='50% 45%',
      opts=[('عادية','20 إلى 25 يوم عمل',90000),('سريعة','7 إلى 10 أيام',180000),('عاجلة','خلال 48 ساعة',265000)]),
 dict(key='مصر', title='تأشيرة مصر', img='مصر - الأهرامات والجمل بسماء زرقاء (أرسلها إحسان).png', pos='50% 58%',
      opts=[('الفيزا','خلال 24 ساعة',120000),('موافقة باركود','3 إلى 5 أيام عمل',195000)]),
 dict(key='دبي', title='تأشيرة دبي', img='دبي - برج خليفة عند الغروب (الأصل).jpg', pos='50% 70%',
      opts=[('شهر، دخول واحد','الإصدار خلال 1 إلى 3 أيام عمل',135000),('شهر، متعدد الدخول','الإصدار خلال 1 إلى 3 أيام عمل',215000),
            ('شهران، دخول واحد','الإصدار خلال 1 إلى 3 أيام عمل',215000),('شهران، متعدد الدخول','الإصدار خلال 1 إلى 3 أيام عمل',335000)]),
]
N=len(V)+1
pages=[]

# 1 — cover
rows=''.join(f'<div class="r"><span class="d">{v["key"]}</span><span class="p"><small>ابتداءً من</small>{money(v["opts"][0][2])} <em>د.ع</em></span></div>' for v in V)
pages.append(page(f'''<div class="s cov">{brand(True)}<div class="pg" style="color:{GOLD}">1/{N}</div>
<div class="k">فيزا سفرك</div>
<div class="t">تأشيرتك <span>من عندنا</span></div>
<div class="sub">نقدّم ونتابع لحد ما تطلع</div>
<div class="list">{rows}</div>
<div class="sw"><svg viewBox="0 0 48 24" fill="none" stroke="{GOLD}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M44 12H6M14 4l-8 8 8 8"/></svg>اسحب للتفاصيل</div>
{numbers(True, bg='rgba(0,0,0,.18)')}</div>''', f'''
.cov{{background:radial-gradient(90% 70% at 50% 35%,#17643c 0%,{G} 55%,#0a3c22 100%);color:#fff}}
.cov .k{{position:absolute;left:0;right:0;top:300px;text-align:center;font-weight:800;font-size:44px;color:{GOLD}}}
.cov .t{{position:absolute;left:0;right:0;top:360px;text-align:center;font-weight:800;font-size:108px;line-height:1.15}}
.cov .t span{{color:{GOLD}}}
.cov .sub{{position:absolute;left:0;right:0;top:502px;text-align:center;font-weight:500;font-size:38px;color:{LG}}}
.cov .list{{position:absolute;left:150px;right:150px;top:590px;display:flex;flex-direction:column;gap:16px}}
.cov .r{{display:flex;align-items:center;justify-content:space-between;background:rgba(255,255,255,.08);border:2px solid rgba(201,164,76,.5);border-radius:24px;padding:12px 34px}}
.cov .d{{font-weight:800;font-size:46px}}
.cov .p{{display:flex;align-items:baseline;gap:12px;font-weight:800;font-size:44px;color:{GOLD}}}
.cov .p small{{font-weight:500;font-size:24px;color:{LG}}}
.cov .p em{{font-style:normal;font-size:26px;font-weight:700}}
.cov .sw{{position:absolute;left:70px;bottom:168px;display:flex;align-items:center;gap:12px;font-weight:700;font-size:30px;color:{GOLD};direction:ltr}}
.cov .sw svg{{width:52px;height:26px}}
'''))

# 2..6 — one slide per visa
for i,v in enumerate(V, start=2):
    many=len(v['opts'])>1
    lo=v['opts'][0][2]
    opts=''.join(f'<div class="o"><div class="on"><b>{n}</b><small>{d}</small></div><div class="op">{money(p)} <em>د.ع</em></div></div>' for n,d,p in v['opts'])
    k=len(v['opts'])
    rh=86 if k>4 else 100
    top=1182-(60+k*rh+36); ph=top+110
    pages.append(page(f'''<div class="s vs"><div class="ph" style="height:{ph}px;background-image:url('{PHOTOS}{v["img"]}');background-position:{v["pos"]}"></div>
<div class="shade" style="height:{ph}px"></div>{brand(True)}<div class="pg" style="color:#fff">{i}/{N}</div>
<div class="ti" style="top:{top-262}px">{v["title"]}</div>
<div class="pr" style="top:{top-128}px">{'<small>ابتداءً من</small>' if many else ''}<b>{money(lo)}</b><em>د.ع</em></div>
<div class="card" style="top:{top}px"><div class="ch"><span>نوع التأشيرة</span><span>السعر للشخص</span></div>{opts}</div>
{numbers(True, bg=G)}</div>''', f'''
.vs{{background:{G}}}
.vs .ph{{position:absolute;left:0;right:0;top:0;height:860px;background-size:cover}}
.vs .shade{{position:absolute;left:0;right:0;top:0;height:860px;background:linear-gradient(180deg,rgba(6,30,18,.72) 0%,rgba(6,30,18,.15) 26%,rgba(6,30,18,0) 40%,rgba(6,30,18,.35) 58%,rgba(8,40,24,.92) 82%,{G} 100%)}}
.vs .ti{{position:absolute;left:0;right:0;top:500px;text-align:center;font-weight:800;font-size:104px;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.35)}}
.vs .pr{{position:absolute;left:0;right:0;top:630px;display:flex;justify-content:center;align-items:baseline;gap:14px;color:{GOLD};text-shadow:0 3px 14px rgba(0,0,0,.35)}}
.vs .pr small{{font-weight:500;font-size:32px;color:#fff}}
.vs .pr b{{font-weight:800;font-size:84px;line-height:1}}
.vs .pr em{{font-style:normal;font-weight:700;font-size:38px}}
.vs .card{{position:absolute;left:64px;right:64px;top:770px;bottom:168px;background:#fff;border-radius:30px;padding:14px 44px 18px;display:flex;flex-direction:column;box-shadow:0 18px 40px rgba(0,0,0,.25)}}
.vs .card::before{{content:"";position:absolute;left:44px;right:44px;top:0;height:6px;border-radius:0 0 6px 6px;background:{GOLD}}}
.vs .ch{{display:flex;justify-content:space-between;padding:12px 0 10px;font-weight:700;font-size:24px;color:{DG};border-bottom:2px solid {LG}}}
.vs .o{{height:{rh}px;display:flex;align-items:center;justify-content:space-between;border-bottom:2px dashed rgba(14,77,44,.18)}}
.vs .o:last-child{{border-bottom:0}}
.vs .on{{display:flex;flex-direction:column;gap:2px}}
.vs .on b{{font-weight:800;font-size:{38 if k>4 else 44}px;color:{G};line-height:1.2}}
.vs .on small{{font-weight:500;font-size:{25 if k>4 else 28}px;color:#5d6f63}}
.vs .op{{font-weight:800;font-size:{40 if k>4 else 48}px;color:{G};direction:rtl;white-space:nowrap}}
.vs .op em{{font-style:normal;font-weight:700;font-size:.6em;color:{DG}}}
'''))

for n,html in enumerate(pages, start=1):
    open(os.path.join(D,f'شريحة {n}.html'),'w').write(html)
print('ok',len(pages))
