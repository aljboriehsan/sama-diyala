# Shared pieces for 1080×1350 social posts built as HTML (Tajawal, new agent line, three numbers).
# Pages live in 09-التصاميم/<folder>/, so asset paths are relative to that depth (../../).
G='#0E4D2C'; M='#2F7A41'; GOLD='#C9A44C'; DG='#A8862F'; LG='#E9F2EA'

def _ff(fam, w, file_w):
    out=''
    for rng,sub in (('U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E','arabic'),('U+0000-00FF,U+2000-206F,U+2190-21FF','latin')):
        out+=f'@font-face{{font-family:{fam};font-weight:{w};src:url("../../07-أدوات/خطوط/tajawal-{sub}-{file_w}-normal.woff2");unicode-range:{rng}}}\n'
    return out
FONTS=''.join(_ff('T',w,fw) for w,fw in ((500,500),(700,700),(800,800)))

LOGO_W='../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - أبيض.svg'
LOGO_G='../../01-الشعار/أحادي بلا الاسم الصغير/الرمز - أخضر.svg'
PHOTOS='../../08-الصور/وجهات/'

WA_PATH='M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 2.1.9 3 1 4 .8.7-.1 1.9-.8 2.2-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.3z'
def wa(fill): return f'<svg viewBox="0 0 32 32" fill="{fill}"><path d="{WA_PATH}"/></svg>'

# Approved numbers, in order, same size.
NUMBERS=['0774 1777 500','077 0006 9900','077 0756 4440']

BASE=FONTS+f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{background:#fff}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;direction:rtl;font-family:T}}
.brand{{position:absolute;left:0;right:0;top:64px;display:flex;flex-direction:column;align-items:center;z-index:5}}
.lockup{{display:flex;align-items:center;gap:16px}}
.lockup img{{height:92px;display:block}}
.lockup .nm{{font-weight:800;font-size:70px;line-height:1;white-space:nowrap;padding-bottom:8px}}
.tg{{margin-top:12px;font-weight:700;line-height:1.25;text-align:center;white-space:nowrap}}
.tg span{{display:block}}
.nums{{position:absolute;left:0;right:0;bottom:0;height:120px;display:flex;justify-content:center;align-items:center;gap:34px;direction:rtl;z-index:5}}
.nums .n{{direction:ltr;display:flex;align-items:center;gap:10px;font-weight:700;font-size:31px;letter-spacing:.3px;word-spacing:-3px;white-space:nowrap}}
.nums .n i{{width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex:none}}
.nums .n i svg{{width:23px;height:23px}}
.nums .sep{{width:2px;height:34px;opacity:.5}}
.stripes{{position:absolute;left:-60px;right:-60px;height:34px;transform:rotate(-3deg);z-index:4}}
.stripes b{{position:absolute;left:0;right:0;display:block}}
.pg{{position:absolute;left:56px;top:78px;font-weight:700;font-size:26px;letter-spacing:1px;direction:ltr;z-index:6}}
'''

# Fit the two-line agent line: line 1 spans the lockup width exactly, line 2 centred at the same size.
FIT='''<script>document.fonts.ready.then(()=>{
const l=document.getElementById('lockup'),t=document.getElementById('tg');
if(l&&t){const a=t.children[0],W=l.getBoundingClientRect().width;let f=40;t.style.fontSize=f+'px';
while(a.getBoundingClientRect().width>W&&f>10){f-=0.25;t.style.fontSize=f+'px';}
let ws=0;for(let i=0;i<60;i++){const d=W-a.getBoundingClientRect().width;if(Math.abs(d)<0.4)break;ws+=d/4*0.9;a.style.wordSpacing=ws+'px';}}
(window.afterFit||(()=>{}))();document.body.dataset.ready='1'})</script>'''

def brand(dark):
    c='#fff' if dark else G
    return f'''<div class="brand"><div class="lockup" id="lockup"><img src="{LOGO_W if dark else LOGO_G}" alt=""><div class="nm" style="color:{c}">سماء ديالى</div></div>
<div class="tg" id="tg" style="color:{c}"><span>الوكيل العام للخطوط الجوية العراقية</span><span>في محافظة ديالى</span></div></div>'''

def numbers(dark, bg=None, stripes_bottom=104):
    """Bottom band with the three approved numbers. dark=True → white text on green band."""
    c='#fff' if dark else G
    icbg=GOLD if dark else G
    icfill=G if dark else '#fff'
    band=f'background:{bg};' if bg else ''
    items=f'<span class="sep" style="background:{GOLD}"></span>'.join(
        f'<span class="n" style="color:{c}"><i style="background:{icbg}">{wa(icfill)}</i>{n}</span>' for n in NUMBERS)
    st=f'<div class="stripes" style="bottom:{stripes_bottom}px"><b style="top:0;height:9px;background:{GOLD}"></b><b style="top:15px;height:16px;background:{M}"></b></div>'
    return st+f'<div class="nums" style="{band}">{items}</div>'

def page(body, css='', js=''):
    return f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body>{body}{js}{FIT}</body></html>'
