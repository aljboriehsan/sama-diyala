# Five more B2B "يمكنكم الإصدار الآن" posts (22 Dec 2026):
# 1 golden ticket, 2 issued in a minute, 3 real office wall, 4 weekly (7 days), 5 plane in white sky.
# python3 build.py && node ../../07-أدوات/export_png.js *.html
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import G, M, GOLD, DG, LG, LOGO_W, LOGO_G, wa, page, brand

COMM='6.5%'; PC=f'<span class="pc">{COMM}</span>'
WALL='../../08-الصور/المكتب - جدار العراقية والكاونتر (لقطة من المقطع).jpg'
EM='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.3-8-5.3zM5.2 7 12 11.5 18.8 7H5.2z"/></svg>'

CSS=f'''
.pc{{unicode-bidi:isolate;direction:ltr;display:inline-block}}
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
<div class="st"><i style="background:{GOLD}"></i><i style="background:{'#fff' if dark else M}"></i></div>'''
HEAD=lambda dark,greet='صباح الخير',gc=None: f'''<div class="greet" style="top:298px;font-size:44px;color:{gc or (GOLD if dark else DG)}">{greet}</div>
<div class="ttl" style="top:358px;font-size:80px;color:{'#fff' if dark else G}">يمكنكم الإصدار الآن</div>'''

out={}
# ---------- 1: golden ticket ----------
out['1 - التذكرة الذهبية']=(CSS+f'''
.s{{background:radial-gradient(ellipse 85% 60% at 50% 55%,#fff 0%,{LG} 100%)}}
.bp{{position:absolute;left:66px;right:66px;top:540px;height:500px;display:flex;filter:drop-shadow(0 22px 34px rgba(120,90,20,.28))}}
.bp .main{{flex:1;position:relative;border-radius:30px 0 0 30px;background:linear-gradient(135deg,#F3DC98 0%,{GOLD} 45%,#B08A35 100%);
  -webkit-mask:radial-gradient(circle 26px at 0 0,#0000 98%,#000) top left/100% 51% no-repeat,radial-gradient(circle 26px at 0 100%,#0000 98%,#000) bottom left/100% 51% no-repeat;
  border-radius:0 30px 30px 0;padding:34px 46px 0 40px;color:{G}}}
.bp .main::after{{content:"";position:absolute;inset:0;border-radius:inherit;background:linear-gradient(115deg,transparent 30%,rgba(255,255,255,.38) 45%,transparent 60%)}}
.bp .stub{{width:280px;position:relative;background:linear-gradient(160deg,#17693E,{G});border-radius:30px 0 0 30px;
  -webkit-mask:radial-gradient(circle 26px at 100% 0,#0000 98%,#000) top right/100% 51% no-repeat,radial-gradient(circle 26px at 100% 100%,#0000 98%,#000) bottom right/100% 51% no-repeat;
  display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;gap:6px}}
.bp .cut{{position:absolute;right:0;top:30px;bottom:30px;border-right:4px dashed rgba(201,164,76,.75)}}
.top{{display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:24px;position:relative;z-index:1}}
.top em{{font-style:normal;direction:ltr;letter-spacing:3px;font-size:19px;opacity:.75}}
.rt{{display:flex;align-items:center;justify-content:space-between;margin:30px 0 26px;position:relative;z-index:1}}
.rt .c{{text-align:center}} .rt .c b{{display:block;font-weight:800;font-size:58px;line-height:1.05}}
.rt .c small{{display:block;font-weight:700;font-size:22px;letter-spacing:3px;direction:ltr;opacity:.75;margin-top:4px}}
.rt .ln{{flex:1;margin:0 24px;border-top:4px dotted rgba(14,77,44,.55);position:relative;height:0}}
.rt .ln svg{{position:absolute;left:50%;top:-24px;width:44px;height:44px;transform:translateX(-50%)}}
.tkn{{position:relative;z-index:1;text-align:center;margin-top:96px}}
.tkn span{{display:block;font-weight:700;font-size:42px;line-height:1.1}}
.tkn b{{display:block;font-weight:800;font-size:56px;line-height:1.3;white-space:nowrap}}
.fl{{display:flex;gap:16px;position:relative;z-index:1}}
.fl div{{flex:1;background:rgba(255,255,255,.4);border-radius:16px;padding:14px 18px}}
.fl span{{display:block;font-weight:500;font-size:20px;opacity:.8}}
.fl b{{display:block;font-weight:800;font-size:30px;line-height:1.3}}
.stub img{{width:74px;margin-bottom:14px}}
.stub span{{font-weight:700;font-size:26px;color:#CFE3D4}}
.stub b{{font-weight:800;font-size:84px;line-height:1;color:{GOLD};direction:ltr}}
.stub small{{font-weight:500;font-size:20px;color:#CFE3D4;margin-top:6px}}
''',f'''<div class="s">{brand(False)}{HEAD(False)}
<div class="bp"><div class="main">
<div class="top"><span>بطاقة الإصدار</span><em>BOARDING PASS</em></div>
<div class="tkn"><span>تذاكر</span><b>الخطوط الجوية العراقية</b></div>
</div><div class="stub"><div class="cut"></div><img src="{LOGO_W}" alt=""><span>عمولة الإصدار</span><b>{COMM}</b><small>على كل تذكرة</small></div></div>
{contacts(False)}</div>''')

# ---------- 2: issued in a minute ----------
import math
ticks=''.join(f'<line x1="0" y1="-188" x2="0" y2="{-172 if i%5 else -160}" transform="rotate({i*6})" stroke="{GOLD if i%5==0 else "rgba(255,255,255,.35)"}" stroke-width="{5 if i%5==0 else 2.5}" stroke-linecap="round"/>' for i in range(60))
C=2*math.pi*205
watch=f'''<svg class="sw" viewBox="-250 -290 500 540">
<rect x="-30" y="-282" width="60" height="34" rx="9" fill="{GOLD}"/><rect x="-12" y="-252" width="24" height="26" fill="{GOLD}"/>
<g transform="rotate(42)"><rect x="-16" y="-250" width="32" height="30" rx="7" fill="{GOLD}"/></g>
<circle r="226" fill="#0B3F24" stroke="{GOLD}" stroke-width="10"/>
<circle r="205" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="16"/>
<circle r="205" fill="none" stroke="url(#ga)" stroke-width="16" stroke-linecap="round" stroke-dasharray="{C*0.97:.1f} {C:.1f}" transform="rotate(-90)"/>
<defs><linearGradient id="ga" x1="0" y1="-1" x2="0" y2="1"><stop offset="0" stop-color="#F3DC98"/><stop offset="1" stop-color="{GOLD}"/></linearGradient></defs>
{ticks}
<text y="10" text-anchor="middle" font-family="T" font-weight="800" font-size="128" fill="#fff" style="direction:ltr">01:00</text>
<text y="78" text-anchor="middle" font-family="T" font-weight="700" font-size="36" fill="{GOLD}">دقيقة واحدة</text>
<circle cy="-205" r="13" fill="#fff" transform="rotate(349)"/></svg>'''
out['2 - الإصدار خلال دقيقة']=(CSS+f'''
.s{{background:radial-gradient(ellipse 85% 60% at 50% 50%,#17693E 0%,{G} 70%)}}
.sw{{position:absolute;left:50%;top:478px;width:440px;height:475px;transform:translateX(-50%);filter:drop-shadow(0 20px 30px rgba(0,0,0,.3))}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);top:1060px;background:linear-gradient(180deg,#E3C474,{GOLD});color:{G};font-weight:800;font-size:34px;border-radius:99px;padding:10px 38px 12px;white-space:nowrap}}
''',f'''<div class="s">{brand(True)}{HEAD(True)}
{watch}
<div class="sub" style="top:978px;font-size:50px;font-weight:800;color:#fff">تذكرتكم تصدر خلال دقيقة</div>
<div class="pill">تذاكر الخطوط الجوية العراقية · بعمولة {PC}</div>
{contacts(True)}</div>''')

# ---------- 3: real office wall ----------
out['3 - من مكتب الوكيل العام']=(CSS+f'''
.s{{background:#fff}}
.ph{{position:absolute;left:40px;right:40px;top:270px;height:600px;border-radius:30px;overflow:hidden;box-shadow:0 18px 40px rgba(14,77,44,.18)}}
.ph img{{position:absolute;left:0;top:-500px;width:1000px}}
.ph::after{{content:"";position:absolute;inset:0;border-radius:30px;box-shadow:inset 0 0 0 3px rgba(201,164,76,.9)}}
.tagp{{position:absolute;right:64px;top:820px;z-index:3;background:{G};color:#fff;font-weight:700;font-size:26px;border-radius:99px;padding:9px 24px 11px;box-shadow:0 8px 18px rgba(0,0,0,.2)}}
.tagp b{{color:{GOLD};font-weight:800}}
''',f'''<div class="s">{brand(False)}
<div class="ph"><img src="{WALL}" alt=""></div>
<div class="tagp">من مكتب <b>الوكيل العام</b></div>
<div class="greet" style="top:912px;font-size:44px;color:{DG}">صباح الخير</div>
<div class="ttl" style="top:968px;font-size:76px;color:{G}">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:1066px;font-size:31px;color:#3c5a47">تذاكر الخطوط الجوية العراقية بعمولة {PC}</div>
{contacts(False)}</div>''')

# ---------- 4: weekly (one per day) ----------
DAYS=[('السبت','green','خصومات جديدة على تذاكر الخطوط الجوية العراقية ذهاباً وإياباً'),
      ('الأحد','light','رحلات العراقية إلى خمس وجهات في تركيا: إسطنبول وصبيحة وأنقرة وأنطاليا وسامسون'),
      ('الاثنين','cream','بغداد – بكين مروراً بالبصرة، وبغداد – غوانزو برحلات مباشرة'),
      ('الثلاثاء','green','رحلات البصرة – مسقط، رحلة واحدة أسبوعياً كل يوم ثلاثاء'),
      ('الأربعاء','light','رحلات داخلية من بغداد إلى أربيل والسليمانية والبصرة'),
      ('الخميس','cream','الإصدار فوري على كل وجهات الخطوط الجوية العراقية'),
      ('الجمعة','green','رحلات العراقية من بغداد إلى موسكو ودلهي وبكين وغوانزو')]
BG={'green':f'radial-gradient(ellipse 85% 60% at 50% 45%,#17693E 0%,{G} 70%)','light':f'radial-gradient(ellipse 85% 60% at 50% 45%,#fff 0%,{LG} 100%)','cream':'radial-gradient(ellipse 85% 60% at 50% 45%,#fff 0%,#F6F1E4 100%)'}
for i,(day,th,news) in enumerate(DAYS,1):
    dark=th=='green'; tc='#fff' if dark else G
    greet='جمعة مباركة' if day=='الجمعة' else 'صباح الخير'
    news=news.replace('6.5%',PC)
    out[f'4 - أسبوعية/{i} - {day}']=(CSS+f'''
.s{{background:{BG[th]}}}
.cal{{position:absolute;left:50%;top:296px;width:520px;transform:translateX(-50%);border-radius:28px;overflow:hidden;background:#fff;box-shadow:0 20px 40px rgba(0,0,0,{.28 if dark else .14})}}
.cal .h{{background:linear-gradient(180deg,#E3C474,{GOLD});color:{G};text-align:center;font-weight:800;font-size:40px;padding:22px 0 18px;position:relative}}
.cal .h i{{position:absolute;top:-12px;width:20px;height:40px;border-radius:10px;background:{G};border:4px solid #fff}}
.cal .b{{text-align:center;font-weight:800;font-size:128px;line-height:1;color:{G};padding:30px 0 40px}}
.nw{{position:absolute;left:90px;right:90px;top:870px;border-radius:24px;padding:26px 34px 28px;background:{'rgba(255,255,255,.1)' if dark else '#fff'};border:2px solid {'rgba(201,164,76,.7)' if dark else 'rgba(201,164,76,.55)'};text-align:center;{'' if dark else 'box-shadow:0 12px 26px rgba(14,77,44,.1);'}}}
.nw .l{{display:inline-block;background:{GOLD};color:{G};font-weight:800;font-size:22px;border-radius:99px;padding:5px 18px 7px;margin-bottom:12px}}
.nw .t{{font-weight:700;font-size:33px;line-height:1.4;color:{tc};text-wrap:balance}}
''',f'''<div class="s">{brand(dark)}
<div class="cal"><div class="h"><i style="left:120px"></i><i style="right:120px"></i>{greet}</div><div class="b">{day}</div></div>
<div class="ttl" style="top:676px;font-size:72px;color:{tc}">يمكنكم الإصدار الآن</div>
<div class="sub" style="top:772px;font-size:31px;color:{'#CFE3D4' if dark else '#3c5a47'}">تذاكر الخطوط الجوية العراقية بعمولة {PC}</div>
<div class="nw"><div class="l">جديد العراقية</div><div class="t">{news}</div></div>
{contacts(dark)}</div>''')

# ---------- 5: plane in a white sky ----------
cloud=lambda x,y,s,o: f'<div class="mist" style="left:{x}px;top:{y}px;transform:scale({s});opacity:{o}"><i style="left:0;top:40px;width:120px;height:80px"></i><i style="left:70px;top:0;width:160px;height:120px"></i><i style="left:170px;top:25px;width:140px;height:95px"></i><i style="left:250px;top:55px;width:110px;height:70px"></i><i style="left:40px;top:70px;width:260px;height:70px"></i></div>'
out['5 - الطائرة في السماء البيضاء']=(CSS+f'''
.s{{background:linear-gradient(180deg,#fff 0%,#F7FBF7 55%,{LG} 100%)}}
.mist{{position:absolute;width:380px;height:150px;transform-origin:0 0;filter:blur(16px)}}
.mist i{{position:absolute;border-radius:50%;background:#CFE3D4}}
.trail{{position:absolute;left:0;top:470px;width:1080px;height:520px}}
.pl{{position:absolute;left:430px;top:560px;width:560px;transform:rotate(-9deg);filter:drop-shadow(0 18px 18px rgba(14,77,44,.18))}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);top:1004px;overflow:hidden;white-space:nowrap;
  display:flex;align-items:center;gap:18px;color:#fff;font-weight:700;font-size:40px;border-radius:99px;padding:14px 48px 16px;
  background:linear-gradient(180deg,rgba(47,122,65,.62) 0%,rgba(14,77,44,.78) 100%);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  border:2px solid rgba(255,255,255,.55);box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -6px 14px rgba(0,0,0,.18),0 14px 30px rgba(14,77,44,.28)}}
.pill::before{{content:"";position:absolute;left:6%;right:6%;top:3px;height:46%;border-radius:99px;background:linear-gradient(180deg,rgba(255,255,255,.5),rgba(255,255,255,0))}}
.pill::after{{content:"";position:absolute;top:0;bottom:0;left:-30%;width:30%;transform:skewX(-20deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.28),transparent);animation:none;left:62%}}
.pill span,.pill b{{position:relative;z-index:1}}
.pill b{{color:{GOLD};font-weight:800;font-size:66px;line-height:1;text-shadow:0 2px 6px rgba(0,0,0,.25)}}
''',f'''<div class="s">{cloud(-60,520,1.3,.55)}{cloud(760,470,1.0,.5)}{cloud(620,880,1.2,.45)}{cloud(40,860,.9,.35)}
{brand(False)}{HEAD(False)}
<svg class="trail" viewBox="0 0 1080 520"><path d="M40 470 C 220 440, 340 260, 462 148" fill="none" stroke="{GOLD}" stroke-width="5" stroke-dasharray="2 16" stroke-linecap="round"/><circle cx="40" cy="470" r="10" fill="{GOLD}"/></svg>
<img class="pl" src="عناصر/الطائرة.png" alt="">
<div class="pill"><span>تذاكر الخطوط الجوية العراقية بعمولة</span><b>{PC}</b></div>
{contacts(False)}</div>''')

for name,(css,body) in out.items():
    p=os.path.join(D,name+'.html'); os.makedirs(os.path.dirname(p),exist_ok=True)
    h=page(body,css)
    if '/' in name: h=h.replace('../../','../../../').replace('src="عناصر/','src="../عناصر/')
    open(p,'w').write(h)
print('ok',len(out))
