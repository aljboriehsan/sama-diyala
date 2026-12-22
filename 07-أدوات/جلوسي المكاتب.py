# Adds gloss and finishing effects to four offices posts (22 Dec 2026, Ihsan's request).
# Run from the repo root: python3 "07-أدوات/جلوسي المكاتب.py"  (idempotent; keeps "إعلان - قبل الجلوسي.html").
import os, shutil
B='09-التصاميم/'
MARK='/*gloss*/'
GT='background:linear-gradient(180deg,#F7E6AE 0%,#E0BF67 40%,#C9A44C 64%,#A8862F 100%);-webkit-background-clip:text;background-clip:text;color:transparent'
GTD='background:linear-gradient(180deg,#D7B562 0%,#B8933A 52%,#8C6C22 100%);-webkit-background-clip:text;background-clip:text;color:transparent'
GLOSS='linear-gradient(180deg,rgba(255,255,255,{a}) 0%,rgba(255,255,255,{b}) 48%,rgba(255,255,255,0) 52%)'
SHEEN='linear-gradient(105deg,transparent 52%,rgba(255,255,255,.55) 58%,transparent 64%)'
GOLDBG='linear-gradient(180deg,#F3DC98 0%,#D9B866 45%,#C9A44C 60%,#B08A35 100%)'
GREENBG='linear-gradient(180deg,#1E7A49 0%,#14603A 50%,#0E4D2C 100%)'
STAR='<svg class="spk" style="{s}" viewBox="0 0 24 24"><path d="M12 0C13 8 16 11 24 12 16 13 13 16 12 24 11 16 8 13 0 12 8 11 11 8 12 0Z"/></svg>'
def stars(lst,col): return ''  # sparkles removed at Ihsan's request (22 Dec 2026)
def _stars_unused(lst,col): return ''.join(STAR.format(s=f'left:{x}px;top:{y}px;width:{w}px;height:{w}px;opacity:{o};fill:{col}') for x,y,w,o in lst)
SPK='.spk{position:absolute;z-index:6;filter:drop-shadow(0 0 6px rgba(255,236,170,.8))}'

def win(dark):
    box_bg = f'background:{GLOSS.format(a=.85,b=.25)},linear-gradient(180deg,#fff,#EEF4EF)' if dark else f'background:{GLOSS.format(a=.32,b=.08)},{GREENBG}'
    sq_bg = f'background:{GLOSS.format(a=.35,b=.1)},linear-gradient(180deg,#3E8F55,#2F7A41)' if dark else f'background:{GLOSS.format(a=.5,b=.15)},{GOLDBG}'
    bigsq = f'background:{GLOSS.format(a=.75,b=.2)},linear-gradient(180deg,#fff,#E9F2EA)' if dark else f'background:{GLOSS.format(a=.32,b=.08)},{GREENBG}'
    ct = ('background:linear-gradient(180deg,rgba(255,255,255,.16),rgba(255,255,255,.04));backdrop-filter:blur(8px);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.35),0 10px 24px rgba(0,0,0,.18)' if dark
          else 'background:linear-gradient(180deg,#fff 0%,rgba(255,255,255,.75) 100%);box-shadow:inset 0 1.5px 0 #fff,0 10px 24px rgba(14,77,44,.12)')
    css=f'''{MARK}
.kick{{{GT if dark else GTD};filter:drop-shadow(0 3px 8px rgba({'0,0,0,.28' if dark else '168,134,47,.25'}))}}
.box{{position:relative;{box_bg};border:1px solid rgba(255,255,255,{.9 if dark else .25})}}
.sq{{{sq_bg};border:1px solid rgba(255,255,255,.5)}}
.row.big .box{{background:{SHEEN},{GLOSS.format(a=.55,b=.18)},{GOLDBG};border:1px solid rgba(255,244,210,.9);box-shadow:0 8px 22px rgba(168,134,47,.35)}}
.row.big .box b{{text-shadow:0 1px 0 rgba(255,255,255,.35)}}
.row.big .sq{{{bigsq}}}
.ct{{{ct}}}
.glow{{position:absolute;left:190px;top:150px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(233,206,128,{.28 if dark else .22}) 0%,rgba(233,206,128,0) 62%);z-index:0}}
.win .glare{{position:absolute;inset:0;border-radius:230px;background:linear-gradient(128deg,rgba(255,255,255,.34) 0%,rgba(255,255,255,.08) 30%,rgba(255,255,255,0) 42%),linear-gradient(308deg,rgba(255,255,255,.16) 0%,rgba(255,255,255,0) 22%);z-index:2}}
{SPK}'''
    sp=stars([(282,236,30,.9),(760,260,22,.8),(800,690,34,.85),(250,720,18,.7),(905,410,16,.6)],'#F3DC98')
    return css,[('<div class="win">','<div class="glow"></div><div class="win">'),('alt=""></div>\n  <img class="plane"','alt=""><i class="glare"></i></div>\n  <img class="plane"'),('<div class="stripes">',sp+'<div class="stripes">')]

def light():
    css=f'''{MARK}
.greet{{{GTD};filter:drop-shadow(0 3px 6px rgba(168,134,47,.22))}}
.ttl{{background:linear-gradient(180deg,#1E7A49 0%,#0E4D2C 70%);-webkit-background-clip:text;background-clip:text;color:transparent}}
.glow{{position:absolute;left:140px;top:430px;width:800px;height:560px;border-radius:50%;background:radial-gradient(ellipse,rgba(233,206,128,.26) 0%,rgba(233,206,128,.08) 40%,rgba(233,206,128,0) 66%)}}
.tk .a{{background:{SHEEN},{GLOSS.format(a=.55,b=.18)},{GOLDBG}}}
.tk .n{{text-shadow:0 1px 0 rgba(255,255,255,.35)}}
.tk .b{{background:{GLOSS.format(a=.3,b=.08)},{GREENBG}}}
.ct .ic{{background:{GLOSS.format(a=.4,b=.1)},linear-gradient(180deg,#3E8F55,#2F7A41);box-shadow:0 6px 14px rgba(47,122,65,.3),inset 0 1px 0 rgba(255,255,255,.4)}}
{SPK}'''
    sp=stars([(150,560,30,.85),(930,520,22,.8),(880,860,30,.8),(200,880,18,.7),(560,500,14,.6)],'#E2C26E')
    return css,[('<img class="plane"','<div class="glow"></div><img class="plane"'),('<div class="stripes">',sp+'<div class="stripes">')]

def office():
    css=f'''{MARK}
.greet{{{GT};filter:drop-shadow(0 3px 8px rgba(0,0,0,.35))}}
.ttl{{background:linear-gradient(180deg,#FFFFFF 0%,#FFFFFF 55%,#DDEBE0 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 4px 12px rgba(0,0,0,.3))}}
.comm .n{{{GT};filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))}}
.flare{{position:absolute;right:-140px;top:-160px;width:760px;height:760px;border-radius:50%;background:radial-gradient(circle,rgba(255,240,200,.22) 0%,rgba(255,240,200,.06) 38%,rgba(255,240,200,0) 62%);z-index:1;mix-blend-mode:screen}}
.line{{position:absolute;left:330px;right:330px;top:770px;height:2px;background:linear-gradient(90deg,transparent,rgba(232,206,128,.9),transparent);z-index:3}}
.ct{{background:linear-gradient(180deg,rgba(255,255,255,.12),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.2);border-radius:24px;padding:16px 34px;left:70px;right:70px;
  backdrop-filter:blur(10px);box-shadow:inset 0 1.5px 0 rgba(255,255,255,.3),0 14px 30px rgba(0,0,0,.25)}}
.ct .ic{{background:{GLOSS.format(a=.55,b=.18)},{GOLDBG} !important;box-shadow:0 6px 14px rgba(0,0,0,.25),inset 0 1px 0 rgba(255,255,255,.5)}}
{SPK}'''
    sp=stars([(780,1040,30,.9),(250,1050,20,.75),(905,880,16,.6)],'#F3DC98')
    return css,[('<div class="sh"></div>','<div class="sh"></div><div class="flare"></div><div class="line"></div>'),('<div class="stripes">',sp+'<div class="stripes">')]

JOBS=[('عمولة الإصدار - النافذة/إعلان.html',win(True)),('عمولة الإصدار - النافذة/إعلان - أبيض.html',win(False)),
      ('عمولة الإصدار - فاتح/إعلان.html',light()),('عمولة الإصدار - خمسة نماذج/2 - المكتب/إعلان.html',office())]
for f,(css,ins) in JOBS:
    p=B+f; s=open(p).read()
    if MARK in s: print('skip',f); continue
    bk=p.replace('.html',' - قبل الجلوسي.html')
    if not os.path.exists(bk): shutil.copy(p,bk)
    i=s.rindex('</style>'); s=s[:i]+css+'\n'+s[i:]
    for a,b in ins:
        assert s.count(a)==1,(f,a); s=s.replace(a,b)
    open(p,'w').write(s); print('ok',f)
