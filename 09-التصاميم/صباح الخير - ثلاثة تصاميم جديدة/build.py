# Three new B2B "يمكنكم الإصدار الآن" posts (22 Dec 2026): 1 calculator, 2 route network, 3 seal.
# python3 build.py && node ../../07-أدوات/export_png.js *.html
import os, sys, math
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import G, M, GOLD, DG, LG, LOGO_W, LOGO_G, wa, page, brand

COMM='6.5%'
FARE=570000; ROUTE='بغداد ⇄ إسطنبول · ذهاب وإياب'
GAIN=f'{round(FARE*0.065):,}'
EM='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.3-8-5.3zM5.2 7 12 11.5 18.8 7H5.2z"/></svg>'

CSS=f'''
.greet{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1}}
.ttl{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.1}}
.sub{{position:absolute;left:0;right:0;text-align:center;font-weight:500;line-height:1.3}}
.ct{{position:absolute;left:40px;right:40px;bottom:66px;display:flex;align-items:center;justify-content:center;gap:34px;z-index:5}}
.ct .it{{display:flex;align-items:center;gap:14px}}
.ct .ic{{width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}}
.ct .ic svg{{width:31px;height:31px}}
.ct .k{{font-weight:500;font-size:19px;line-height:1.25}}
.ct .v{{font-weight:700;font-size:32px;line-height:1.2;direction:ltr;text-align:right;word-spacing:-4px;letter-spacing:.4px}}
.ct .v.em{{font-size:25px;font-weight:500;word-spacing:0;letter-spacing:0}}
.ct .sep{{width:2px;height:74px;opacity:.7}}
.st{{position:absolute;left:50%;bottom:30px;transform:translateX(-50%);display:flex;gap:7px;z-index:5}}
.st i{{display:block;width:44px;height:6px;transform:skewX(-35deg);border-radius:1px}}
'''
def contacts(dark):
    c='#fff' if dark else G; k='rgba(233,242,234,.78)' if dark else '#5f7d69'
    ib=GOLD if dark else M; ic=G if dark else '#fff'
    return f'''<div class="ct" style="color:{c}">
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{wa(ic)}</span><div><div class="k" style="color:{k}">للإصدار والاستفسار</div><div class="v">077 0006 9900</div><div class="v">077 0756 4440</div></div></div>
<span class="sep" style="background:{GOLD}"></span>
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{EM}</span><div><div class="k" style="color:{k}">البريد الإلكتروني</div><div class="v em">samaa_dyala1@yahoo.com</div></div></div></div>
<div class="st"><i style="background:{GOLD}"></i><i style="background:{M if not dark else '#fff'}"></i></div>'''

# ---------- 1: calculator ----------
c1=CSS+f'''
.s{{background:linear-gradient(180deg,#fff 0%,{LG} 100%)}}
.rc{{position:absolute;left:150px;right:150px;top:548px;background:#fff;border-radius:30px;box-shadow:0 22px 50px rgba(14,77,44,.16);overflow:hidden}}
.rc .hd{{padding:26px 40px 8px;text-align:center}}
.rc .hd b{{display:inline-block;background:{LG};color:{G};font-weight:700;font-size:22px;border-radius:99px;padding:7px 20px}}
.rc .row{{display:flex;justify-content:space-between;align-items:baseline;padding:16px 46px;color:{G}}}
.rc .row span{{font-weight:500;font-size:28px;color:#3c5a47}}
.rc .row b{{font-weight:800;font-size:44px;direction:ltr}}
.rc .row b small{{font-size:24px;font-weight:700;margin-left:6px}}
.rc .row+.row{{border-top:1.5px solid #E3ECE5}}
.cut{{position:relative;height:34px;margin-top:10px}}
.cut::before{{content:"";position:absolute;left:34px;right:34px;top:16px;border-top:3px dashed #C9D8CD}}
.cut i{{position:absolute;top:0;width:34px;height:34px;border-radius:50%;background:{LG}}}
.cut i:first-child{{left:-17px}} .cut i:last-child{{right:-17px}}
.gain{{background:{G};color:#fff;text-align:center;padding:24px 20px 30px}}
.gain span{{display:block;font-weight:700;font-size:28px;color:#CFE3D4}}
.gain b{{display:block;font-weight:800;font-size:96px;line-height:1.05;color:{GOLD};direction:ltr}}
.gain b small{{font-size:40px;margin-left:10px}}
.note{{position:absolute;left:0;right:0;top:1070px;text-align:center;font-weight:500;font-size:25px;color:#3c5a47}}
'''
b1=f'''<div class="s">{brand(False)}
<div class="greet" style="top:298px;font-size:44px;color:{DG}">صباح الخير</div>
<div class="ttl" style="top:358px;font-size:80px;color:{G}">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:462px;font-size:31px;color:{G}">احسب ربحك من كل تذكرة على الخطوط الجوية العراقية</div>
<div class="rc"><div class="hd"><b>مثال: {ROUTE}</b></div>
<div class="row"><span>سعر التذكرة</span><b>{FARE:,}<small>د.ع</small></b></div>
<div class="row"><span>عمولة الإصدار</span><b>{COMM}</b></div>
<div class="cut"><i></i><i></i></div>
<div class="gain"><span>ربحك من التذكرة</span><b>{GAIN}<small>د.ع</small></b></div></div>
<div class="note">عمولة <span style="unicode-bidi:isolate;direction:ltr;display:inline-block">{COMM}</span> على كل تذاكر الخطوط الجوية العراقية</div>
{contacts(False)}</div>'''

# ---------- 2: route network ----------
CX,CY,RY=500,320,0.58
DEST=[('أربيل',350,150),('السليمانية',40,160),('البصرة',140,165),
      ('سامسون',330,300),('أنقرة',306,320),('إسطنبول',290,385),('أنطاليا',274,360),
      ('بيروت',257,250),('عمّان',236,230),('القاهرة',224,420),
      ('مسقط',128,330),('موسكو',352,440),('دلهي',96,340),('بكين',54,450),('غوانزو',78,405)]
def pt(a,r): return CX+r*math.sin(math.radians(a)), CY-r*math.cos(math.radians(a))*RY
arcs='';dots='';labs=''
for i,(n,a,r) in enumerate(DEST):
    x,y=pt(a,r); mx,my=(CX+x)/2,(CY+y)/2; dx,dy=x-CX,y-CY; L=math.hypot(dx,dy); k=0.16*L
    qx,qy=mx-dy/L*k, my+dx/L*k
    arcs+=f'<path d="M{CX},{CY} Q{qx:.1f},{qy:.1f} {x:.1f},{y:.1f}" />'
    dots+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8"/>'
    side='end' if x<CX-20 else ('start' if x>CX+20 else 'middle')
    lx=x+(-16 if side=='end' else 16 if side=='start' else 0); ly=y+(9 if side!='middle' else -20)
    labs+=f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="{side}">{n}</text>'
rings=''.join(f'<ellipse cx="{CX}" cy="{CY}" rx="{r}" ry="{r*RY:.0f}"/>' for r in (130,300,450))
svg=f'''<svg class="net" viewBox="0 0 1000 600"><g fill="none" stroke="rgba(255,255,255,.12)" stroke-width="1.5" stroke-dasharray="4 8">{rings}</g>
<g fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-dasharray="1 9" stroke-linecap="round" opacity=".95">{arcs}</g>
<g fill="{GOLD}" stroke="{G}" stroke-width="3">{dots}</g>
<g fill="#fff" font-family="T" font-weight="700" font-size="27" style="direction:ltr">{labs}</g>
<circle cx="{CX}" cy="{CY}" r="40" fill="none" stroke="{GOLD}" stroke-width="2" opacity=".45"/>
<circle cx="{CX}" cy="{CY}" r="26" fill="{GOLD}" opacity=".25"/>
<circle cx="{CX}" cy="{CY}" r="15" fill="{GOLD}" stroke="#fff" stroke-width="4"/>
<text x="{CX-52}" y="{CY+12}" text-anchor="end" style="direction:ltr" fill="{GOLD}" font-family="T" font-weight="800" font-size="34">بغداد</text></svg>'''
c2=CSS+f'''
.s{{background:radial-gradient(ellipse 90% 60% at 50% 62%,#17693E 0%,{G} 70%)}}
.net{{position:absolute;left:40px;top:500px;width:1000px;height:600px;overflow:visible}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);top:1070px;background:linear-gradient(180deg,#E3C474,{GOLD});color:{G};font-weight:800;font-size:44px;border-radius:99px;padding:12px 46px 14px;white-space:nowrap;box-shadow:0 10px 24px rgba(0,0,0,.25)}}
'''
b2=f'''<div class="s">{brand(True)}
<div class="greet" style="top:298px;font-size:44px;color:{GOLD}">صباح الخير</div>
<div class="ttl" style="top:358px;font-size:80px;color:#fff">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:462px;font-size:31px;color:#CFE3D4">على كل وجهات الخطوط الجوية العراقية</div>
{svg}
<div class="pill">بعمولة <span style="unicode-bidi:isolate;direction:ltr;display:inline-block">{COMM}</span></div>
{contacts(True)}</div>'''

# ---------- 3: seal ----------
SR=250
seal=f'''<svg class="seal" viewBox="-300 -300 600 600">
<defs><path id="top" d="M-{SR-34},0 A{SR-34},{SR-34} 0 0 1 {SR-34},0"/><path id="bot" d="M-{SR-62},0 A{SR-62},{SR-62} 0 0 0 {SR-62},0"/>
<radialGradient id="gd" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#F0D791"/><stop offset=".55" stop-color="{GOLD}"/><stop offset="1" stop-color="#9C7A2B"/></radialGradient>
<radialGradient id="gr" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#1A6B40"/><stop offset="1" stop-color="{G}"/></radialGradient></defs>
<circle r="{SR+18}" fill="none" stroke="url(#gd)" stroke-width="5" stroke-dasharray="3 7"/>
<circle r="{SR}" fill="url(#gd)"/>
<circle r="{SR-10}" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2"/>
<circle r="{SR-80}" fill="url(#gr)" stroke="#fff" stroke-opacity=".7" stroke-width="3"/>
<text font-family="T" font-weight="800" font-size="33" fill="{G}" direction="rtl"><textPath href="#top" startOffset="50%" text-anchor="middle">الوكيل العام للخطوط الجوية العراقية</textPath></text>
<text font-family="T" font-weight="800" font-size="33" fill="{G}" direction="rtl" dominant-baseline="hanging"><textPath href="#bot" startOffset="50%" text-anchor="middle">في محافظة ديالى</textPath></text>
<g fill="{G}"><circle cx="-{SR-46}" cy="16" r="6"/><circle cx="{SR-46}" cy="16" r="6"/></g>
<image href="{LOGO_W}" x="-34" y="-134" width="68" height="68"/>
<text y="-38" text-anchor="middle" font-family="T" font-weight="700" font-size="27" fill="#CFE3D4" direction="rtl">عمولة الإصدار</text>
<text y="60" text-anchor="middle" font-family="T" font-weight="800" font-size="108" fill="{GOLD}" direction="ltr">{COMM}</text>
<text y="112" text-anchor="middle" font-family="T" font-weight="700" font-size="23" fill="#fff" direction="rtl">سماء ديالى</text>
</svg>'''
c3=CSS+f'''
.s{{background:radial-gradient(ellipse 80% 55% at 50% 52%,#FFFFFF 0%,#F6F1E4 100%)}}
.seal{{position:absolute;left:50%;top:388px;width:600px;height:600px;transform:translateX(-50%) rotate(-7deg);filter:drop-shadow(0 18px 30px rgba(120,90,20,.25))}}
'''
b3=f'''<div class="s">{brand(False)}
<div class="greet" style="top:306px;font-size:46px;color:{DG}">صباح الخير</div>
{seal}
<div class="ttl" style="top:990px;font-size:80px;color:{G}">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:1092px;font-size:31px;color:#3c5a47">تذاكر الخطوط الجوية العراقية، من الوكيل العام مباشرة</div>
{contacts(False)}</div>'''

for name,css,body in (('1 - الحاسبة',c1,b1),('2 - شبكة الوجهات',c2,b2),('3 - الختم',c3,b3)):
    open(os.path.join(D,name+'.html'),'w').write(page(body,css))
print('ok', GAIN)
