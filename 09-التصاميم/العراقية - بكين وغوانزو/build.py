# Iraqi Airways fares to China: Beijing (via Basra) and Guangzhou (direct), clean design with boarding pass.
# Generates "إعلان - <الوجهة>.html" (1080x1350); export with: node ../../07-أدوات/export_png.js <page>
import sys; sys.path.insert(0,'../../07-أدوات')
from social_post import FONTS, wa, NUMBERS

ARROW='<svg viewBox="0 0 120 14"><line x1="18" y1="7" x2="118" y2="7" stroke="#C9A44C" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/><path d="M2 7 L17 1 L13 7 L17 13 Z" fill="#C9A44C"/></svg>'

DESTS=[
 dict(key='بكين', base='أساس - بكين.jpg', dark=False,
      kicker='من بغداد، مروراً بالبصرة',
      route=[('BGW','بغداد'),('BSR','البصرة'),('PEK','بكين')],
      ow='1,130,000', rt='2,050,000', ow0='1,185,000', rt0='2,130,000', path='عبر البصرة'),
 dict(key='غوانزو', base='أساس - غوانزو.jpg', dark=True,
      kicker='رحلات مباشرة من بغداد',
      route=[('BGW','بغداد'),('CAN','غوانزو')],
      ow='1,420,000', rt='2,575,000', ow0='1,490,000', rt0='2,675,000', path='رحلة مباشرة'),
]

CSS='''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#222}
.ad{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:T;color:var(--ink)}
.photo{position:absolute;inset:0;background:var(--img) 50% 0/1080px 1350px no-repeat}
.shade-top{position:absolute;inset:0 0 auto 0;height:760px;background:var(--shade)}
.shade-bot{position:absolute;inset:auto 0 0 0;height:560px;background:linear-gradient(0deg,rgba(4,14,10,.82) 0%,rgba(4,14,10,.4) 50%,rgba(4,14,10,0) 100%)}
.head{position:absolute;top:56px;left:0;right:0;display:flex;flex-direction:column;align-items:center}
.top{display:flex;align-items:center;gap:30px}
.brand{display:flex;flex-direction:column;align-items:center}
.lockup{display:flex;align-items:center;gap:16px}
.lockup img{height:84px;display:block}
.lockup .nm{font-weight:800;font-size:64px;line-height:1;white-space:nowrap;padding-bottom:6px}
.tg{margin-top:10px;font-weight:700;line-height:1.25;text-align:center;white-space:nowrap}
.tg span{display:block}
.vd{width:2px;height:96px;background:var(--gold)}
.bird{height:54px;display:block}
.kicker{margin-top:34px;font-weight:700;font-size:44px;line-height:1.2;color:var(--accent)}
.dest{font-weight:800;font-size:158px;line-height:1.05;margin-top:2px}
.prices{margin-top:22px;display:flex;align-items:stretch;gap:44px}
.pc{display:flex;flex-direction:column;align-items:center}
.pc .lb{font-weight:700;font-size:34px;line-height:1.2}
.pc .old{position:relative;display:flex;align-items:baseline;gap:7px;margin-top:4px;font-weight:700;opacity:.85}
.pc .old .on{font-size:38px;line-height:1.1;direction:ltr}
.pc .old .oc{font-size:22px}
.pc .old u{position:absolute;left:-6px;right:-6px;top:50%;height:4px;margin-top:-2px;background:#D7262E;border-radius:2px;transform:rotate(-7deg)}
.pc .pr{display:flex;align-items:baseline;gap:10px;color:var(--accent);margin-top:0}
.pc .num{font-weight:800;font-size:82px;line-height:1;direction:ltr}
.pc .cur{font-weight:700;font-size:34px}
.pv{width:2px;background:var(--gold);opacity:.8}
.perf{margin-top:24px;width:440px;height:2px;background-image:radial-gradient(circle,rgba(201,164,76,.9) 1.2px,transparent 1.6px);background-size:12px 2px;background-repeat:repeat-x}

.pass{position:absolute;left:56px;right:56px;bottom:112px;height:282px;display:flex;direction:rtl}
.pass .main{flex:1;min-width:0;background:rgba(255,255,255,.66);backdrop-filter:blur(10px) saturate(1.1);-webkit-backdrop-filter:blur(10px);border-radius:0 22px 22px 0;padding:26px 34px 22px;color:#0E4D2C;position:relative;border-left:2.5px dashed #BFD2C4;
  -webkit-mask:radial-gradient(circle at 0 0,transparent 16px,#000 16.5px) top/100% 51% no-repeat,radial-gradient(circle at 0 100%,transparent 16px,#000 16.5px) bottom/100% 51% no-repeat}
.pass .stub{width:290px;flex:none;background:rgba(14,77,44,.74);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-radius:22px 0 0 22px;padding:26px 26px;color:#fff;display:flex;flex-direction:column;
  -webkit-mask:radial-gradient(circle at 100% 0,transparent 16px,#000 16.5px) top/100% 51% no-repeat,radial-gradient(circle at 100% 100%,transparent 16px,#000 16.5px) bottom/100% 51% no-repeat}
.row1{display:flex;align-items:center;justify-content:space-between;gap:18px}
.bplogo{height:58px;display:block;flex:none}
.route{display:flex;align-items:flex-start;gap:10px}
.route .code{font-weight:800;font-size:var(--code,50px);letter-spacing:2px;line-height:1;direction:ltr;text-align:center}
.route .city{font-weight:500;font-size:24px;color:#4E7A5B;margin-top:4px;text-align:center}
.route svg{margin-top:16px;width:var(--arw,78px);height:14px;flex:none}
.fields{margin-top:28px;display:grid;grid-template-columns:1fr 1.1fr 1fr;gap:16px}
.f .k{font-weight:500;font-size:24px;color:#4E7A5B;margin-bottom:4px}
.f .v{font-weight:800;font-size:33px;line-height:1.25;white-space:nowrap}
.stub .k{font-weight:500;font-size:24px;color:#B8D6BE}
.stub .air img{height:46px;display:block;margin:14px 0 14px}
.stub .air b{display:block;font-weight:800;font-size:34px;line-height:1.3}

.foot{position:absolute;left:40px;right:40px;bottom:42px;display:flex;justify-content:center;align-items:center;gap:26px;color:#fff}
.foot .n{direction:ltr;display:flex;align-items:center;gap:9px;font-weight:700;font-size:30px;word-spacing:-3px;white-space:nowrap}
.foot .n svg{width:30px;height:30px;flex:none}
.foot .sp{width:2px;height:30px;background:#C9A44C;opacity:.7}
.stripes{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:7px}
.stripes i{display:block;width:44px;height:6px;transform:skewX(-35deg);border-radius:1px}
.stripes i:nth-child(1){background:#C9A44C}.stripes i:nth-child(2){background:#2F7A41}
'''

# new route style (approved direction, 20 Dec 2026): Arabic city on top and larger, airport code under it,
# route centred in the white part, two opposite arrows (out and back) for round trips
ARROWS2='<svg class="a2" viewBox="0 0 120 30"><line x1="20" y1="8" x2="116" y2="8" stroke="#C9A44C" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/><path d="M3 8 L18 2 L14 8 L18 14 Z" fill="#C9A44C"/><line x1="4" y1="22" x2="100" y2="22" stroke="#2F7A41" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/><path d="M117 22 L102 16 L106 22 L102 28 Z" fill="#2F7A41"/></svg>'
NEWROUTE='''
.row1{position:relative;justify-content:center;min-height:86px}
.bplogo{position:absolute;right:0;top:50%;transform:translateY(-50%)}
.route{align-items:center;gap:22px}
.pt{text-align:center}
.city2{font-weight:800;font-size:var(--city,46px);line-height:1.1;white-space:nowrap}
.code2{font-weight:700;font-size:24px;letter-spacing:3px;color:#4E7A5B;direction:ltr;margin-top:2px}
.route svg.a2{width:var(--arw,120px);height:30px;margin:0;flex:none}
.fields{margin-top:22px}
.row1.flow{justify-content:flex-start;gap:18px} .row1.flow .bplogo{position:static;transform:none} .row1.flow .route{flex:1;justify-content:space-evenly}
'''

# story 1080x1920: header top:196 apart from the destination, pass bottom:340, numbers bottom:268
STORY='''
html,body{height:1920px}
.ad{height:1920px}
.photo{background-size:1080px 1920px}
.shade-top{height:1000px}
.shade-bot{height:900px}
.head{top:196px}
.kicker{margin-top:88px}
.dest{font-size:170px}
.prices{margin-top:30px}
.perf{margin-top:34px}
.pass{bottom:340px}
.foot{bottom:262px}
.stripes{bottom:232px}
'''

JS='''<script>document.fonts.ready.then(()=>{
const l=document.getElementById('lockup'),t=document.getElementById('tg'),a=t.children[0],W=l.getBoundingClientRect().width;
let f=40;t.style.fontSize=f+'px';while(a.getBoundingClientRect().width>W&&f>10){f-=.25;t.style.fontSize=f+'px';}
let ws=0;for(let i=0;i<60;i++){const d=W-a.getBoundingClientRect().width;if(Math.abs(d)<.4)break;ws+=d/4*.9;a.style.wordSpacing=ws+'px';}
// keep the route inside the white part of the pass
const r=document.querySelector('.route'),m=document.querySelector('.main'),lg=document.querySelector('.bplogo');
let c=50,aw=78;const room=()=>m.clientWidth-68-lg.getBoundingClientRect().width-18;
if(r.querySelector('.city2')){let cf=46,w2=120;const room2=()=>m.clientWidth-68-2*(lg.getBoundingClientRect().width+18);
const fit=(rm,min)=>{while(r.getBoundingClientRect().width>rm()&&cf>min){cf-=1;w2=Math.max(70,w2-3);r.style.setProperty('--city',cf+'px');r.style.setProperty('--arw',w2+'px');}};
fit(room2,42);
// not enough room to centre (e.g. three cities): route sits beside the logo and fills the rest
if(r.getBoundingClientRect().width>room2()){cf=46;w2=84;r.style.setProperty('--city','46px');r.style.setProperty('--arw','84px');r.parentElement.classList.add('flow');fit(room,30);}}
else while(r.getBoundingClientRect().width>room()&&c>34){c-=1;aw=Math.max(44,aw-2);r.style.setProperty('--code',c+'px');r.style.setProperty('--arw',aw+'px');}
document.body.dataset.ready='1'})</script>'''

def page(d, story=False, new_route=False):
    dark=d['dark']
    ink='#FFFFFF' if dark else '#0E4D2C'
    accent='#C9A44C' if dark else '#A8862F'
    shade=('linear-gradient(180deg,rgba(6,22,48,.66) 0%,rgba(6,22,48,.6) 55%,rgba(6,22,48,.3) 85%,rgba(6,22,48,0) 100%)' if dark
           else 'linear-gradient(180deg,rgba(255,255,255,.42) 0%,rgba(255,255,255,.3) 60%,rgba(255,255,255,0) 100%)')
    logo='../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - '+('أبيض' if dark else 'أخضر')+'.svg'
    bird='../../06-مصادر-الشعار/العراقية/طائر العراقية - '+('أبيض' if dark else 'أخضر')+'.png'
    if new_route:
        route=ARROWS2.join(f'<div class="pt"><div class="city2">{n}</div><div class="code2">{c}</div></div>' for c,n in d['route'])
    else:
        route=ARROW.join(f'<div><div class="code">{c}</div><div class="city">{n}</div></div>' for c,n in d['route'])
    nums='<span class="sp"></span>'.join(f'<span class="n">{wa("#C9A44C")}{n}</span>' for n in NUMBERS)
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>بغداد – {d['key']} – الخطوط الجوية العراقية</title>
<style>{FONTS}:root{{--ink:{ink};--accent:{accent};--gold:#C9A44C;--img:url("{d['base'].replace('.jpg',' - ستوري.jpg') if story else d['base']}");--shade:{shade}}}{CSS}{STORY if story else ''}{NEWROUTE if new_route else ''}</style></head><body>
<div class="ad">
  <div class="photo"></div><div class="shade-top"></div><div class="shade-bot"></div>
  <div class="head">
    <div class="top">
      <div class="brand"><div class="lockup" id="lockup"><img src="{logo}" alt=""><div class="nm">سماء ديالى</div></div>
        <div class="tg" id="tg"><span>الوكيل العام للخطوط الجوية العراقية</span><span>في محافظة ديالى</span></div></div>
      <div class="vd"></div><img class="bird" src="{bird}" alt="">
    </div>
    <div class="kicker">{d['kicker']}</div>
    <div class="dest">{d['key']}</div>
    <div class="prices">
      <div class="pc"><div class="lb">ذهاب</div><div class="old"><span class="on">{d['ow0']}</span><span class="oc">د.ع</span><u></u></div><div class="pr"><span class="num">{d['ow']}</span><span class="cur">د.ع</span></div></div>
      <div class="pv"></div>
      <div class="pc"><div class="lb">ذهاب وإياب</div><div class="old"><span class="on">{d['rt0']}</span><span class="oc">د.ع</span><u></u></div><div class="pr"><span class="num">{d['rt']}</span><span class="cur">د.ع</span></div></div>
    </div>
    <div class="perf"></div>
  </div>
  <div class="pass">
    <div class="main">
      <div class="row1"><img class="bplogo" src="../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - أخضر.svg" alt=""><div class="route">{route}</div></div>
      <div class="fields">
        <div class="f"><div class="k">الانطلاق</div><div class="v">من بغداد</div></div>
        <div class="f"><div class="k">المسار</div><div class="v">{d['path']}</div></div>
        <div class="f"><div class="k">العودة</div><div class="v">مفتوحة</div></div>
      </div>
    </div>
    <div class="stub">
      <div class="k">على متن</div>
      <div class="air"><img src="../../06-مصادر-الشعار/العراقية/طائر العراقية - أبيض.png" alt=""><b>الخطوط الجوية<br>العراقية</b></div>
    </div>
  </div>
  <div class="foot">{nums}</div>
  <div class="stripes"><i></i><i></i></div>
</div>{JS}</body></html>'''

for d in DESTS:
    # NEW_ROUTE (20 Dec 2026): Arabic city on top, code below, centred, two arrows
    fn=f"إعلان - {d['key']}.html"; open(fn,'w').write(page(d,new_route=True)); print(fn)
    fn=f"ستوري - {d['key']}.html"; open(fn,'w').write(page(d,True,new_route=True)); print(fn)
    fn=f"إعلان - {d['key']} - المسار القديم.html"; open(fn,'w').write(page(d)); print(fn)
    fn=f"ستوري - {d['key']} - المسار القديم.html"; open(fn,'w').write(page(d,True)); print(fn)
