# Five B2B "يمكنكم الإصدار الآن" posts on images Ihsan generated in ChatGPT (22 Dec 2026).
# python3 "بناء الأساسات.py" && python3 build.py && node ../../07-أدوات/export_png.js *.html
import os, sys
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(D))
sys.path.insert(0, os.path.join(R,'07-أدوات'))
from social_post import G, M, GOLD, DG, LG, LOGO_W, LOGO_G, wa, page, brand

COMM='6.5%'; PC=f'<span class="pc">{COMM}</span>'
EM='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1zm1 2.4V17h16V7.4l-8 5.3-8-5.3zM5.2 7 12 11.5 18.8 7H5.2z"/></svg>'
CSS=f'''
.pc{{unicode-bidi:isolate;direction:ltr;display:inline-block}}
.s{{background-size:1080px 1350px}}
.ttl{{position:absolute;left:0;right:0;text-align:center;font-weight:800;line-height:1.1;z-index:5}}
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
.pill{{position:absolute;left:50%;transform:translateX(-50%);overflow:hidden;white-space:nowrap;z-index:5;
  display:flex;align-items:center;gap:18px;font-weight:700;font-size:38px;border-radius:99px;padding:12px 46px 14px}}
.pill::before{{content:"";position:absolute;left:6%;right:6%;top:3px;height:46%;border-radius:99px;background:linear-gradient(180deg,rgba(255,255,255,.5),rgba(255,255,255,0))}}
.pill::after{{content:"";position:absolute;top:0;bottom:0;left:64%;width:26%;transform:skewX(-20deg);background:linear-gradient(90deg,transparent,rgba(255,255,255,.3),transparent)}}
.pill span,.pill b{{position:relative;z-index:1}}
.pill b{{font-weight:800;font-size:62px;line-height:1}}
.pill.gold{{color:{G};background:linear-gradient(180deg,#F1DA97 0%,{GOLD} 55%,#B08A35 100%);box-shadow:0 14px 30px rgba(0,0,0,.35),inset 0 -5px 12px rgba(120,80,10,.25)}}
.pill.gold b{{color:{G}}}
.pill.glass{{color:#fff;background:linear-gradient(180deg,rgba(47,122,65,.66) 0%,rgba(14,77,44,.82) 100%);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  border:2px solid rgba(255,255,255,.55);box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -6px 14px rgba(0,0,0,.18),0 14px 30px rgba(14,77,44,.28)}}
.pill.glass b{{color:{GOLD};text-shadow:0 2px 6px rgba(0,0,0,.25)}}
'''
def contacts(dark, glass=False):
    c='#fff' if dark else G; k='rgba(233,242,234,.8)' if dark else '#4f6f5b'
    ib=GOLD if dark else M; ic=G if dark else '#fff'
    box='' if not glass else 'background:rgba(255,255,255,.62);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-radius:26px;padding:14px 30px;border:1.5px solid rgba(255,255,255,.8);left:70px;right:70px;'
    return f'''<div class="ct" style="color:{c};{box}">
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{wa(ic)}</span><div><div class="k" style="color:{k}">للإصدار والاستفسار</div><div class="v">077 0006 9900</div><div class="v">077 0756 4440</div></div></div>
<span class="sep" style="background:{GOLD}"></span>
<div class="it"><span class="ic" style="background:{ib};color:{ic}">{EM}</span><div><div class="k" style="color:{k}">البريد الإلكتروني</div><div class="v em">samaa_dyala1@yahoo.com</div></div></div></div>
<div class="st"><i style="background:{GOLD}"></i><i style="background:{'#fff' if dark else M}"></i></div>'''
TTL=lambda top,dark,fs=80: f'<div class="ttl" style="top:{top}px;font-size:{fs}px;color:{"#fff" if dark else G}">يمكنكم الإصدار الآن</div>'
PILL=lambda top,kind: f'<div class="pill {kind}" style="top:{top}px"><span>تذاكر الخطوط الجوية العراقية بعمولة</span><b>{PC}</b></div>'
BG=lambda n: f'<div class="s" style="background-image:url(\'عناصر/{n}.jpg\')">'

out={}
out['1 - ألعاب نارية والطائرة']=(CSS,BG(1)+brand(True)+TTL(300,True)+PILL(972,'gold')+contacts(True)+'</div>')

out['2 - التذكرة البيضاء']=(CSS+f'''
.tk{{position:absolute;left:289px;width:726px;top:575px;height:363px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{G};z-index:4}}
.tk .bp{{position:absolute;left:30px;top:26px;direction:ltr;letter-spacing:3px;font-weight:700;font-size:17px;color:{DG}}}
.tk .ar{{position:absolute;right:30px;top:22px;font-weight:700;font-size:22px;color:{DG}}}
.tk span{{font-weight:700;font-size:44px;line-height:1.1}}
.tk b{{font-weight:800;font-size:58px;line-height:1.35;white-space:nowrap}}
.tk i{{width:120px;height:4px;border-radius:2px;background:{GOLD};margin-top:18px}}
.sb{{position:absolute;left:63px;width:226px;top:575px;height:363px;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#CFE3D4;z-index:4;gap:4px}}
.sb img{{width:64px;margin-bottom:12px}}
.sb span{{font-weight:700;font-size:23px}}
.sb b{{font-weight:800;font-size:72px;line-height:1.05;color:{GOLD};direction:ltr}}
.sb small{{font-weight:500;font-size:19px}}
''',BG(2)+brand(False)+TTL(352,False,78)+f'''
<div class="tk"><div class="bp">BOARDING PASS</div><div class="ar">بطاقة الإصدار</div><span>تذاكر</span><b>الخطوط الجوية العراقية</b><i></i></div>
<div class="sb"><img src="{LOGO_W}" alt=""><span>عمولة الإصدار</span><b>{COMM}</b><small>على كل تذكرة</small></div>'''+contacts(False)+'</div>')

out['3 - النافذة والطائرة']=(CSS,BG(3)+brand(False)+TTL(940,False,72)+PILL(1036,'glass')+contacts(False)+'</div>')
out['4 - المطار المصغر']=(CSS,BG(4)+brand(True)+TTL(300,True)+PILL(990,'gold')+contacts(True)+'</div>')
out['5 - الطائرة في السماء الزرقاء']=(CSS,BG(5)+brand(False)+TTL(300,False)+PILL(962,'glass')+contacts(False,glass=True)+'</div>')

out['6 - كرة الثلج']=(CSS,BG(6)+brand(True)+TTL(1000,True,68)+PILL(1090,'gold')+contacts(True)+'</div>')
out['7 - تذكرة المدرج']=(CSS,BG(7)+brand(True)+TTL(310,True)+PILL(1005,'gold')+contacts(True)+'</div>')

for name,(css,body) in out.items():
    open(os.path.join(D,name+'.html'),'w').write(page(body,css))
print('ok',len(out))
