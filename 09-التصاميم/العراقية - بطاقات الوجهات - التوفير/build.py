# Iraqi Airways destination cards with the saving (27 Dec 2026, Ihsan): same design as the Beijing/Guangzhou
# savings posts, round trip only, prices from the internal staff list (21 Dec 2026). Moscow and Delhi left out
# (flights suspended). No kicker and no top capsule (Ihsan, 27 Dec); Beirut shows no discount at all. One way + round trip (27 Dec); a row without an official price shows the price only.
# One way = the lowest (B) one-way fare of the internal list, no discount on it. Posts only. Bases: بناء الأساسات.py. Export: node ../../07-أدوات/export_png.js *.html
import sys; sys.path.insert(0,'../../07-أدوات')
from social_post import FONTS, wa, NUMBERS
SRC=''

def n(x): return int(x.replace(',',''))
def f(x): return f'{x:,}'

DESTS=[
 dict(key='إسطنبول', base='أساس - إسطنبول.jpg', dark=False, kicker='رحلات يومية من بغداد', route=[('BGW','بغداد'),('IST','إسطنبول')], path='مطار إسطنبول', rows=[('ذهاب','','','349,000'),('ذهاب وإياب','','589,000','570,000')]),
 dict(key='إسطنبول', fn='إسطنبول صبيحة', base='أساس - إسطنبول صبيحة.jpg', dark=False, kicker='رحلات يومية إلى مطار صبيحة', route=[('BGW','بغداد'),('SAW','صبيحة')], path='مطار صبيحة', rows=[('ذهاب','','','328,000'),('ذهاب وإياب','','550,000','535,000')]),
 dict(key='أنقرة', base='أساس - أنقرة.jpg', dark=False, kicker='كل سبت وأربعاء من بغداد', route=[('BGW','بغداد'),('ESB','أنقرة')], path='', rows=[('ذهاب','','','327,000'),('ذهاب وإياب','','538,000','525,000')]),
 dict(key='سامسون', base='أساس - سامسون.jpg', dark=True, kicker='', route=[('BGW','بغداد'),('SZF','سامسون')], path='', rows=[('ذهاب','','','321,000'),('ذهاب وإياب','','491,000','475,000')]),
 dict(key='أنطاليا', base='أساس - أنطاليا.jpg', dark=True, kicker='', route=[('BGW','بغداد'),('AYT','أنطاليا')], path='', rows=[('ذهاب','','','349,000'),('ذهاب وإياب','','555,000','540,000')]),
 dict(key='بيروت', base='أساس - بيروت.jpg', dark=False, kicker='رحلات من بغداد', route=[('BGW','بغداد'),('BEY','بيروت')], path='', rows=[('ذهاب','','','252,000'),('ذهاب وإياب','','','410,000')]),
 dict(key='عمّان', base='أساس - عمّان.jpg', dark=True, kicker='رحلات من بغداد', route=[('BGW','بغداد'),('AMM','عمّان')], path='', rows=[('ذهاب','','','320,000'),('ذهاب وإياب','','596,000','580,000')]),
 dict(key='القاهرة', base='أساس - القاهرة.jpg', dark=True, kicker='رحلات من بغداد', route=[('BGW','بغداد'),('CAI','القاهرة')], path='', rows=[('ذهاب','','','367,000'),('ذهاب وإياب','','603,000','585,000')]),
 dict(key='مسقط', base='أساس - مسقط.jpg', dark=True, kicker='رحلات من بغداد', route=[('BGW','بغداد'),('MCT','مسقط')], path='', rows=[('ذهاب','','','350,000'),('ذهاب وإياب','','618,000','600,000')]),
]
ARROWS2='<svg class="a2" viewBox="0 0 120 30"><line x1="20" y1="8" x2="116" y2="8" stroke="#C9A44C" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/><path d="M3 8 L18 2 L14 8 L18 14 Z" fill="#C9A44C"/><line x1="4" y1="22" x2="100" y2="22" stroke="#2F7A41" stroke-width="2.5" stroke-dasharray="3 6" stroke-linecap="round"/><path d="M117 22 L102 16 L106 22 L102 28 Z" fill="#2F7A41"/></svg>'

CSS='''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden;background:#222}
.ad{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:T;color:var(--ink)}
.photo{position:absolute;inset:0;background:var(--img) 50% 0/1080px 1350px no-repeat}
.shade-top{position:absolute;inset:0 0 auto 0;height:620px;background:var(--shade)}
.shade-bot{position:absolute;inset:auto 0 0 0;height:640px;background:linear-gradient(0deg,rgba(4,14,10,.86) 0%,rgba(4,14,10,.45) 55%,rgba(4,14,10,0) 100%)}
.head{position:absolute;top:56px;left:0;right:0;display:flex;flex-direction:column;align-items:center}
.top{display:flex;align-items:center;gap:30px}
.brand{display:flex;flex-direction:column;align-items:center}
.lockup{display:flex;align-items:center;gap:16px}
.lockup img{height:84px;display:block}
.lockup .nm{font-weight:800;font-size:64px;line-height:1;white-space:nowrap;padding-bottom:6px}
.tg{margin-top:10px;font-weight:700;line-height:1.25;text-align:center;white-space:nowrap}
.tg span{display:block}
.vd{width:2px;height:96px;background:#C9A44C}
.bird{height:54px;display:block}
.kicker{margin-top:34px;font-weight:700;font-size:44px;line-height:1.2;color:var(--accent)}
.dest{font-weight:800;font-size:166px;line-height:1.05;margin-top:40px}
.save{margin-top:14px;display:flex;align-items:center;gap:14px;font-weight:800;font-size:38px;color:#0E4D2C;background:linear-gradient(180deg,#EBD08A,#C9A44C 70%,#B8933E);border-radius:99px;padding:8px 34px 10px;box-shadow:0 8px 22px rgba(0,0,0,.18)}
.save b{direction:ltr;font-size:46px}

.panel{position:absolute;left:56px;right:56px;bottom:112px;background:rgba(255,255,255,.74);backdrop-filter:blur(12px) saturate(1.1);-webkit-backdrop-filter:blur(12px);border-radius:26px;padding:22px 34px 18px;color:#0E4D2C}
.row1{position:relative;display:flex;justify-content:center;align-items:center;min-height:82px}
.bplogo{position:absolute;right:0;top:50%;transform:translateY(-50%);height:56px}
.bird2{position:absolute;left:0;top:50%;transform:translateY(-50%);height:40px}
.route{display:flex;align-items:center;gap:20px}
.pt{text-align:center}
.city2{font-weight:800;font-size:var(--city,44px);line-height:1.1;white-space:nowrap}
.code2{font-weight:700;font-size:22px;letter-spacing:3px;color:#4E7A5B;direction:ltr;margin-top:2px}
.route svg.a2{width:var(--arw,110px);height:30px;flex:none}
.tbl{margin-top:14px;border-top:2.5px dashed #BFD2C4}
.tr{display:grid;grid-template-columns:auto 1fr 1.3fr auto;align-items:center;gap:14px;padding:22px 0;border-bottom:1.5px dashed #CFDDD3}
.tr:last-child{border-bottom:0}
.tr.nd{grid-template-columns:auto 1fr}.tr.nd .new{justify-self:end}
.tr .lb b{display:block;font-weight:800;font-size:40px;line-height:1.1;white-space:nowrap}
.tr .lb small{display:block;font-weight:700;font-size:24px;color:#A8862F}
.old{position:relative;justify-self:center;font-weight:700;font-size:32px;color:#6F7F76;direction:rtl;white-space:nowrap}
.old bdi{direction:ltr}
.old u{position:absolute;left:-5px;right:-5px;top:50%;height:3.5px;margin-top:-2px;background:#D7262E;transform:rotate(-8deg);border-radius:2px}
.new{justify-self:center;display:flex;align-items:baseline;gap:8px;flex-direction:row-reverse;direction:ltr;white-space:nowrap}
.new b{font-weight:800;font-size:58px;line-height:1}
.new i{font-style:normal;font-weight:700;font-size:26px;color:#A8862F}
.sv{justify-self:end;background:#0E4D2C;color:#fff;border-radius:99px;padding:8px 20px 10px;text-align:center;line-height:1.05;white-space:nowrap}
.sv small{display:block;font-weight:700;font-size:19px;color:#C9A44C}
.sv b{font-weight:800;font-size:31px;direction:ltr;display:inline-block}
.panel .ft{margin-top:4px;text-align:center;font-weight:700;font-size:21px;color:#4E7A5B}

.foot{position:absolute;left:40px;right:40px;bottom:42px;display:flex;justify-content:center;align-items:center;gap:26px;color:#fff}
.foot .n{direction:ltr;display:flex;align-items:center;gap:9px;font-weight:700;font-size:30px;word-spacing:-3px;white-space:nowrap}
.foot .n svg{width:30px;height:30px;flex:none}
.foot .sp{width:2px;height:30px;background:#C9A44C;opacity:.7}
.stripes{position:absolute;left:50%;bottom:16px;transform:translateX(-50%);display:flex;gap:7px}
.stripes i{display:block;width:44px;height:6px;transform:skewX(-35deg);border-radius:1px}
.stripes i:nth-child(1){background:#C9A44C}.stripes i:nth-child(2){background:#2F7A41}
'''
STORY='''
html,body,.ad{height:1920px}
.photo{background-size:1080px 1920px}
.shade-top{height:900px}
.shade-bot{height:1000px}
.head{top:196px}
.dest{font-size:176px;margin-top:92px}
.save{margin-top:22px}
.panel{bottom:340px}
.foot{bottom:262px}
.stripes{bottom:232px}
'''
JS='''<script>document.fonts.ready.then(()=>{
const l=document.getElementById('lockup'),t=document.getElementById('tg'),a=t.children[0],W=l.getBoundingClientRect().width;
let f=40;t.style.fontSize=f+'px';while(a.getBoundingClientRect().width>W&&f>10){f-=.25;t.style.fontSize=f+'px';}
let ws=0;for(let i=0;i<60;i++){const d=W-a.getBoundingClientRect().width;if(Math.abs(d)<.4)break;ws+=d/4*.9;a.style.wordSpacing=ws+'px';}
// keep the route between the two logos, smaller if needed
const r=document.querySelector('.route'),p=document.querySelector('.row1'),lg=document.querySelector('.bplogo'),bd=document.querySelector('.bird2');
const room=()=>p.clientWidth-2*Math.max(lg.getBoundingClientRect().width,bd.getBoundingClientRect().width)-36;
let cf=44,w2=110;while(r.getBoundingClientRect().width>room()&&cf>30){cf-=1;w2=Math.max(64,w2-3);r.style.setProperty('--city',cf+'px');r.style.setProperty('--arw',w2+'px');}
document.body.dataset.ready='1'})</script>'''

def page(d, story=False):
    dark=d['dark']
    ink='#FFFFFF' if dark else '#0E4D2C'
    accent='#C9A44C' if dark else '#A8862F'
    shade=('linear-gradient(180deg,rgba(6,22,48,.66) 0%,rgba(6,22,48,.55) 60%,rgba(6,22,48,0) 100%)' if dark
           else 'linear-gradient(180deg,rgba(255,255,255,.45) 0%,rgba(255,255,255,.3) 60%,rgba(255,255,255,0) 100%)')
    logo='../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - '+('أبيض' if dark else 'أخضر')+'.svg'
    bird='../../06-مصادر-الشعار/العراقية/طائر العراقية - '+('أبيض' if dark else 'أخضر')+'.png'
    img=SRC+(d['base'].replace('.jpg',' - ستوري.jpg') if story else d['base'])
    route=ARROWS2.join(f'<div class="pt"><div class="city2">{nm}</div><div class="code2">{c}</div></div>' for c,nm in d['route'])
    def row(lb,sm,o,nw):
        lab=f'<div class="lb"><b>{lb}</b>{f"<small>{sm}</small>" if sm else ""}</div>'
        if d.get('nd') or not o: return f'<div class="tr">{lab}<span></span><span class="new"><b>{nw}</b><i>د.ع</i></span><span></span></div>'
        return (f'<div class="tr">{lab}<span class="old"><bdi>{o}</bdi> د.ع<u></u></span><span class="new"><b>{nw}</b><i>د.ع</i></span>'
                f'<span class="sv"><small>خصم</small><b>{f(n(o)-n(nw))}</b></span></div>')
    rows=''.join(row(*r) for r in d['rows'])
    nums='<span class="sp"></span>'.join(f'<span class="n">{wa("#C9A44C")}{x}</span>' for x in NUMBERS)
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>بغداد – {d.get('fn',d['key'])} – التوفير</title>
<style>{FONTS}:root{{--ink:{ink};--accent:{accent};--img:url("{img}");--shade:{shade}}}{CSS}{STORY if story else ''}</style></head><body>
<div class="ad">
  <div class="photo"></div><div class="shade-top"></div><div class="shade-bot"></div>
  <div class="head">
    <div class="top">
      <div class="brand"><div class="lockup" id="lockup"><img src="{logo}" alt=""><div class="nm">سماء ديالى</div></div>
        <div class="tg" id="tg"><span>الوكيل العام للخطوط الجوية العراقية</span><span>في محافظة ديالى</span></div></div>
      <div class="vd"></div><img class="bird" src="{bird}" alt="">
    </div>
    <div class="dest">{d['key']}</div>
  </div>
  <div class="panel">
    <div class="row1"><img class="bplogo" src="../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - أخضر.svg" alt=""><div class="route">{route}</div><img class="bird2" src="../../06-مصادر-الشعار/العراقية/طائر العراقية - أخضر.png" alt=""></div>
    <div class="tbl">{rows}</div>
    <div class="ft">على متن الخطوط الجوية العراقية · {d['path']+' · ' if d['path'] else ''}السعر للشخص الواحد</div>
  </div>
  <div class="foot">{nums}</div>
  <div class="stripes"><i></i><i></i></div>
</div>{JS}</body></html>'''

for d in DESTS:
    for story in (False, True):
        fn=('ستوري' if story else 'إعلان')+f" - {d.get('fn',d['key'])}.html"; open(fn,'w').write(page(d,story)); print(fn)
