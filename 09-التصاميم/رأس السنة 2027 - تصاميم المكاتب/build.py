# Three New Year 2027 B2B posts (22 Dec 2026): 1 golden 2027, 2 boarding pass 2026 -> 2027, 3 fireworks night with plane.
# python3 build.py && node ../../07-أدوات/export_png.js *.html
import os, sys, math, random
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import G, M, GOLD, DG, LG, LOGO_W, LOGO_G, wa, page, brand

COMM='6.5%'; PC=f'<span class="pc">{COMM}</span>'; GREET='كل عام وأنتم بخير'
PLANE='../عمولة الإصدار - النافذة/عناصر/الطائرة.png'
EM='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.3-8-5.3zM5.2 7 12 11.5 18.8 7H5.2z"/></svg>'
GT='background:linear-gradient(180deg,#FBEDC0 0%,#E6C772 38%,#C9A44C 62%,#9C7A2B 100%);-webkit-background-clip:text;background-clip:text;color:transparent'
GTD='background:linear-gradient(180deg,#D7B562 0%,#B8933A 52%,#8C6C22 100%);-webkit-background-clip:text;background-clip:text;color:transparent'
GLOSS='linear-gradient(180deg,rgba(255,255,255,{a}) 0%,rgba(255,255,255,{b}) 48%,rgba(255,255,255,0) 52%)'
SHEEN='linear-gradient(105deg,transparent 52%,rgba(255,255,255,.55) 58%,transparent 64%)'
GOLDBG='linear-gradient(180deg,#F3DC98 0%,#D9B866 45%,#C9A44C 60%,#B08A35 100%)'
GREENBG='linear-gradient(180deg,#1E7A49 0%,#14603A 50%,#0E4D2C 100%)'

CSS=f'''
.pc{{unicode-bidi:isolate;direction:ltr;display:inline-block}}
.greet{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.1}}
.ttl{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.1}}
.sub{{position:absolute;left:0;right:0;text-align:center;font-weight:500;line-height:1.3}}
.ct{{position:absolute;left:40px;right:40px;bottom:66px;display:flex;align-items:center;justify-content:center;gap:34px;z-index:5}}
.ct .it{{display:flex;align-items:center;gap:14px}}
.ct .ic{{width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none;box-shadow:inset 0 1px 0 rgba(255,255,255,.45),0 6px 14px rgba(0,0,0,.18)}}
.ct .ic svg{{width:31px;height:31px}}
.ct .k{{font-weight:500;font-size:19px;line-height:1.25}}
.ct .v{{font-weight:700;font-size:32px;line-height:1.2;direction:ltr;text-align:right;word-spacing:-4px;letter-spacing:.4px}}
.ct .v.em{{font-size:25px;font-weight:500;word-spacing:0;letter-spacing:0}}
.ct .sep{{width:2px;height:74px;opacity:.7}}
.st{{position:absolute;left:50%;bottom:30px;transform:translateX(-50%);display:flex;gap:7px;z-index:5}}
.st i{{display:block;width:44px;height:6px;transform:skewX(-35deg);border-radius:1px}}
.gpill{{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;border-radius:99px;color:{G};font-weight:800;
  background:{SHEEN},{GLOSS.format(a=.55,b=.18)},{GOLDBG};border:1.5px solid rgba(255,244,210,.9);box-shadow:0 12px 26px rgba(0,0,0,.25)}}
.gpill b{{font-weight:800}}
'''
def contacts(dark):
    c='#fff' if dark else G; k='rgba(233,242,234,.78)' if dark else '#5f7d69'
    ib=(f'{GLOSS.format(a=.55,b=.18)},{GOLDBG}' if dark else f'{GLOSS.format(a=.4,b=.1)},linear-gradient(180deg,#3E8F55,{M})'); ic=G if dark else '#fff'
    return f'''<div class="ct" style="color:{c}">
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{wa(ic)}</span><div><div class="k" style="color:{k}">للإصدار والاستفسار</div><div class="v">077 0006 9900</div><div class="v">077 0756 4440</div></div></div>
<span class="sep" style="background:{GOLD}"></span>
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{EM}</span><div><div class="k" style="color:{k}">البريد الإلكتروني</div><div class="v em">samaa_dyala1@yahoo.com</div></div></div></div>
<div class="st"><i style="background:{GOLD}"></i><i style="background:{'#fff' if dark else M}"></i></div>'''

def burst(cx,cy,r,n,col,w,seed,op=1):
    rnd=random.Random(seed); out=''
    for i in range(n):
        a=2*math.pi*i/n+rnd.uniform(-.08,.08); rr=r*rnd.uniform(.72,1.0); r0=rr*rnd.uniform(.28,.42)
        x0,y0=cx+r0*math.cos(a),cy+r0*math.sin(a); x1,y1=cx+rr*math.cos(a),cy+rr*math.sin(a)
        out+=f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="url(#fw{seed})" stroke-width="{w}" stroke-linecap="round"/>'
        out+=f'<circle cx="{cx+(rr+w*2.2)*math.cos(a):.1f}" cy="{cy+(rr+w*2.2)*math.sin(a):.1f}" r="{w*.75:.1f}" fill="{col}"/>'
    g=f'<radialGradient id="fw{seed}" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset=".25" stop-color="{col}" stop-opacity="0"/><stop offset="1" stop-color="{col}"/></radialGradient>'
    return f'<defs>{g}</defs><g opacity="{op}">{out}</g>'

out={}
# ---------- 1: golden 2027 ----------
fw1=burst(180,330,140,22,'#E6C772',3.2,1,.75)+burst(890,300,120,20,'#F3DC98',2.6,2,.6)+burst(930,430,80,16,'#FFFFFF',2,3,.35)+burst(130,520,70,14,'#FFFFFF',1.8,4,.3)
out['1 - 2027 الذهبي']=(CSS+f'''
.s{{background:radial-gradient(ellipse 80% 55% at 50% 42%,#1C7446 0%,{G} 55%,#093A20 100%)}}
.fw{{position:absolute;left:0;top:240px;width:1080px;height:640px}}
.yr{{position:absolute;left:0;right:0;top:350px;text-align:center;font-weight:800;font-size:300px;line-height:1;direction:ltr;letter-spacing:4px;{GT};filter:drop-shadow(0 10px 24px rgba(0,0,0,.35))}}
.yr2{{position:absolute;left:0;right:0;top:350px;text-align:center;font-weight:800;font-size:300px;line-height:1;direction:ltr;letter-spacing:4px;color:transparent;
  background:linear-gradient(105deg,transparent 46%,rgba(255,255,255,.75) 52%,transparent 58%);-webkit-background-clip:text;background-clip:text}}
.gpill{{top:912px;font-size:46px;padding:12px 46px 15px}}
.gpill b{{font-size:58px}}
''',f'''<div class="s">{brand(True)}
<svg class="fw" viewBox="0 240 1080 640">{fw1}</svg>
<div class="yr">2027</div><div class="yr2">2027</div>
<div class="ttl" style="top:700px;font-size:78px;color:#fff;filter:drop-shadow(0 4px 12px rgba(0,0,0,.3))">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:800px;font-size:33px;color:#CFE3D4">تذاكر الخطوط الجوية العراقية</div>
<div class="gpill">بعمولة <b>{PC}</b></div>
{contacts(True)}</div>''')

# ---------- 2: boarding pass 2026 -> 2027 ----------
PL=f'<svg viewBox="0 0 24 24" fill="{GOLD}"><path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z" transform="rotate(-90 12 12)"/></svg>'
fw2=burst(150,560,110,20,'#D9B866',2.6,5,.55)+burst(950,560,90,18,'#D9B866',2.4,6,.45)
out['2 - تذكرة 2027']=(CSS+f'''
.s{{background:radial-gradient(ellipse 85% 60% at 50% 55%,#fff 0%,{LG} 100%)}}
.fw{{position:absolute;left:0;top:0;width:1080px;height:1350px}}
.bp{{position:absolute;left:62px;right:62px;top:520px;height:432px;display:flex;filter:drop-shadow(0 22px 34px rgba(14,77,44,.2))}}
.bp .main{{flex:1;position:relative;background:{GLOSS.format(a=.0,b=.0)},linear-gradient(180deg,#fff,#F6FAF6);color:{G};padding:30px 44px 0 36px;border-radius:0 30px 30px 0;
  -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top left/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom left/100% 51% no-repeat}}
.bp .stub{{width:270px;position:relative;background:{GLOSS.format(a=.28,b=.07)},{GREENBG};border-radius:30px 0 0 30px;color:#fff;
  -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top right/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom right/100% 51% no-repeat;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}}
.bp .cut{{position:absolute;right:0;top:30px;bottom:30px;border-right:4px dashed rgba(201,164,76,.85)}}
.top{{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:23px}}
.top em{{font-style:normal;direction:ltr;letter-spacing:3px;font-size:18px;color:{DG}}}
.rt{{display:flex;align-items:center;justify-content:center;gap:26px;margin:36px 0 34px}}
.rt .c{{text-align:center}}
.rt .c small{{display:block;font-weight:700;font-size:22px;color:#6E8B77}}
.rt .c b{{display:block;font-weight:800;font-size:96px;line-height:1;direction:ltr}}
.rt .c.to b{{{GTD}}}
.rt .ln{{width:170px;border-top:4px dotted rgba(201,164,76,.9);position:relative}}
.rt .ln svg{{position:absolute;left:50%;top:-25px;width:46px;height:46px;transform:translateX(-50%)}}
.fl{{display:flex;gap:14px}}
.fl div+div{{flex:2.4}}
.fl div{{flex:1;white-space:nowrap;background:{LG};border-radius:16px;padding:12px 16px}}
.fl span{{display:block;font-weight:500;font-size:19px;color:#5f7d69}}
.fl b{{display:block;font-weight:800;font-size:27px;line-height:1.3}}
.stub img{{width:70px;margin-bottom:12px}}
.stub span{{font-weight:700;font-size:25px;color:#CFE3D4}}
.stub b{{font-weight:800;font-size:82px;line-height:1;direction:ltr;{GT}}}
''',f'''<div class="s"><svg class="fw" viewBox="0 0 1080 1350">{fw2}</svg>{brand(False)}
<div class="ttl" style="top:322px;font-size:80px;color:{G}">يمكنكم الإصدار الآن</div>
<div class="bp"><div class="main">
<div class="top"><span>إلى عام جديد</span><em>BOARDING PASS</em></div>
<div class="rt"><div class="c"><small>من</small><b>2026</b></div><div class="ln">{PL}</div><div class="c to"><small>إلى</small><b>2027</b></div></div>
<div class="fl"><div><span>الإقلاع</span><b style="direction:ltr;text-align:right">00:00</b></div><div><span>التذاكر</span><b>الخطوط الجوية العراقية</b></div></div>
</div><div class="stub"><div class="cut"></div><img src="{LOGO_W}" alt=""><span>عمولة الإصدار</span><b>{COMM}</b></div></div>
{contacts(False)}</div>''')

# ---------- 3: fireworks night with the plane ----------
fw3=burst(220,560,170,26,'#E6C772',3.4,7,.9)+burst(860,500,140,24,'#F3DC98',3,8,.8)+burst(560,430,95,20,'#FFFFFF',2.2,9,.55)+burst(120,820,80,16,'#E6C772',2,10,.45)+burst(960,800,70,14,'#FFFFFF',1.8,11,.4)
out['3 - ألعاب نارية والطائرة']=(CSS+f'''
.s{{background:radial-gradient(ellipse 90% 70% at 50% 45%,#145A35 0%,#0B3D23 55%,#05251A 100%)}}
.fw{{position:absolute;left:0;top:0;width:1080px;height:1350px}}
.ghost{{position:absolute;left:0;right:0;top:520px;text-align:center;font-weight:800;font-size:330px;line-height:1;direction:ltr;letter-spacing:6px;color:transparent;
  -webkit-text-stroke:2.5px rgba(230,199,114,.45)}}
.pl{{position:absolute;left:190px;top:600px;width:700px;transform:rotate(-8deg);filter:drop-shadow(0 22px 26px rgba(0,0,0,.45))}}
.glass{{position:absolute;left:50%;transform:translateX(-50%);top:1010px;color:#fff;font-weight:700;font-size:40px;border-radius:99px;padding:14px 46px 17px;white-space:nowrap;overflow:hidden;
  display:flex;align-items:center;gap:16px;background:linear-gradient(180deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,.06) 100%);backdrop-filter:blur(12px);
  border:1.5px solid rgba(255,255,255,.35);box-shadow:inset 0 2px 0 rgba(255,255,255,.35),0 14px 30px rgba(0,0,0,.3)}}
.glass::before{{content:"";position:absolute;left:6%;right:6%;top:3px;height:46%;border-radius:99px;background:linear-gradient(180deg,rgba(255,255,255,.28),rgba(255,255,255,0))}}
.glass b{{font-weight:800;font-size:62px;line-height:1;{GT}}}
''',f'''<div class="s"><svg class="fw" viewBox="0 0 1080 1350">{fw3}</svg>{brand(True)}
<div class="ttl" style="top:322px;font-size:80px;color:#fff;filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))">يمكنكم الإصدار الآن</div>
<div class="ghost">2027</div>
<img class="pl" src="{PLANE}" alt="">
<div class="glass"><span>تذاكر الخطوط الجوية العراقية بعمولة</span><b>{PC}</b></div>
{contacts(True)}</div>''')

for name,(css,body) in out.items():
    open(os.path.join(D,name+'.html'),'w').write(page(body,css))
print('ok',len(out))
