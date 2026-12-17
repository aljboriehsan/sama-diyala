# Post "رأس السنة 2027 — العد التنازلي" — 1080×1350 (export ×2 with 07-أدوات/export_png.js).
# Prices: lowest New Year rows in the supplier sheet (17 Dec 2026) after the profit rule. DAYS = days left to 1 Jan 2027 on the posting day.
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import *
DAYS=int(os.environ.get('DAYS','15'))
A='../../16-الموقع/assets/'
DEST=[('إسطنبول','istanbul.jpg','من 4 أيام · على طيران فلاي بغداد',725000),
      ('بيروت','beirut.jpg','من 4 أيام · على طيران أور',700000),
      ('دبي','dubai.jpg','من 4 أيام · على طيران فلاي بغداد',860000)]
rows=''.join(f'''<div class="r"><div class="im" style="background-image:url('{A}{img}')"></div><div class="tx"><b>{n}</b><small>{sub}</small>
<div class="p"><span>ابتداءً من</span>{p:,} <em>د.ع</em></div></div></div>''' for n,img,sub,p in DEST)
dots=''.join(f'<i style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></i>' for x,y,s,o in
  [(90,300,8,.7),(980,330,10,.6),(150,470,6,.5),(930,520,7,.6),(60,640,5,.4),(1010,700,6,.5),(210,250,5,.5),(860,260,6,.5)])
html=page(f'''<div class="s ny"><div class="dots">{dots}</div>{brand(True)}
<div class="k">رأس السنة 2027</div>
<div class="cd"><span>بقي</span><b>{DAYS}</b><span>يوماً</span></div>
<div class="list">{rows}</div>
<div class="cta">احجز مقعدك الآن</div>
{numbers(True, bg='rgba(0,0,0,.2)')}</div>''', f'''
.ny{{background:radial-gradient(90% 60% at 50% 30%,#17643c 0%,{G} 55%,#0a3c22 100%);color:#fff}}
.dots i{{position:absolute;border-radius:50%;background:{GOLD}}}
.ny .k{{position:absolute;left:0;right:0;top:292px;text-align:center;font-weight:800;font-size:52px;color:{GOLD}}}
.ny .cd{{position:absolute;left:0;right:0;top:350px;display:flex;justify-content:center;align-items:center;gap:26px}}
.ny .cd b{{font-weight:800;font-size:150px;line-height:1;color:{GOLD};padding:6px 34px 0;border:4px solid {GOLD};border-radius:30px;background:rgba(201,164,76,.12)}}
.ny .cd span{{font-weight:800;font-size:58px}}
.ny .list{{position:absolute;left:64px;right:64px;top:545px;display:flex;flex-direction:column;gap:22px}}
.ny .r{{height:174px;display:flex;align-items:center;gap:30px;background:#fff;border-radius:28px;padding:14px;box-shadow:0 14px 30px rgba(0,0,0,.25)}}
.ny .im{{width:250px;height:146px;border-radius:18px;background-size:cover;background-position:center;flex:none;order:2;margin-right:auto}}
.ny .tx{{display:flex;flex-direction:column;padding-right:18px}}
.ny .tx b{{font-weight:800;font-size:54px;line-height:1.1;color:{G}}}
.ny .tx small{{font-weight:500;font-size:26px;color:#5d6f63;margin-top:2px}}
.ny .p{{margin-top:6px;display:flex;align-items:baseline;gap:10px;font-weight:800;font-size:44px;color:{DG}}}
.ny .p span{{font-weight:500;font-size:24px;color:#5d6f63}}
.ny .p em{{font-style:normal;font-size:24px;font-weight:700}}
.ny .cta{{position:absolute;left:0;right:0;top:1128px;text-align:center;font-weight:800;font-size:42px;color:{GOLD}}}
''')
open(os.path.join(D,'بوست.html'),'w').write(html); print('ok')
