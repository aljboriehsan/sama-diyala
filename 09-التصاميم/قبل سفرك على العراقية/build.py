# Post "قبل ما تسافر على الخطوط الجوية العراقية" — 1080×1350 (export ×2 with 07-أدوات/export_png.js).
# Facts from Ihsan (17 Dec 2026): 20 kg baggage in economy; be at the airport 3 hours before departure.
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import *
BAG='<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><rect x="12" y="18" width="40" height="36" rx="6"/><path d="M24 18v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6"/><path d="M22 58v-4M42 58v-4"/><path d="M24 30v12M40 30v12"/></svg>'
CLOCK='<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="32" cy="34" r="22"/><path d="M32 21v13l9 6"/><path d="M26 6h12M32 6v6"/></svg>'
def card(icon, big, unit, label):
    return f'<div class="c"><div class="ic">{icon}</div><div class="tx"><div class="bg"><b>{big}</b><span>{unit}</span></div><div class="lb">{label}</div></div></div>'
html=page(f'''<div class="s tp">{brand(False)}
<div class="k">قبل ما تسافر</div>
<div class="t">على الخطوط الجوية العراقية</div>
<div class="cards">
{card(BAG,'20','كغم','الوزن المسموح للأمتعة<br>في الدرجة السياحية')}
{card(CLOCK,'3','ساعات','كن في المطار<br>قبل موعد الإقلاع')}
</div>
<div class="cta">احجز تذكرتك من الوكيل العام</div>
{numbers(True, bg=G)}</div>''', f'''
.tp{{background:linear-gradient(180deg,#FFFFFF 0%,{LG} 100%)}}
.tp .k{{position:absolute;left:0;right:0;top:296px;text-align:center;font-weight:800;font-size:50px;color:{DG}}}
.tp .t{{position:absolute;left:0;right:0;top:364px;text-align:center;font-weight:800;font-size:68px;color:{G}}}
.cards{{position:absolute;left:80px;right:80px;top:500px;display:flex;flex-direction:column;gap:34px}}
.c{{position:relative;height:262px;background:#fff;border-radius:36px;border:2px solid rgba(14,77,44,.08);box-shadow:0 18px 40px rgba(14,77,44,.12);display:flex;align-items:center;gap:44px;padding:0 56px;overflow:hidden}}
.c::before{{content:"";position:absolute;right:0;top:0;bottom:0;width:12px;background:{GOLD}}}
.c .ic{{width:176px;height:176px;border-radius:50%;background:{LG};color:{G};display:flex;align-items:center;justify-content:center;flex:none}}
.c .ic svg{{width:104px;height:104px}}
.c .bg{{display:flex;align-items:baseline;gap:14px;color:{G}}}
.c .bg b{{font-weight:800;font-size:132px;line-height:.95}}
.c .bg span{{font-weight:800;font-size:54px;color:{DG}}}
.c .lb{{margin-top:8px;font-weight:500;font-size:40px;line-height:1.35;color:#24382c}}
.cta{{position:absolute;left:0;right:0;top:1120px;text-align:center;font-weight:800;font-size:40px;color:{G}}}
''')
open(os.path.join(D,'بوست.html'),'w').write(html); print('ok')
