# يولّد تصميماً مستقلاً لكل وجهة تركية من قالب "رحلات العراقية إلى تركيا" (../إعلان.html)
# الأسعار: أقل سعر ذهاب وأقل سعر ذهاب وإياب في جدول "تذاكر العراقية" (اعتمدها إحسان 29 تشرين الثاني 2026)
# الاستخدام: python3 build.py   ثم يُصدَّر كل ملف بـ render_plain.js بمقياس 1.6875
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'إعلان.html')).read()

DEST = [  # (الملف، العنوان، المطار، الأيام، الإقلاع من بغداد، العودة، ذهاب، ذهاب وإياب)
    ('1 - إسطنبول', 'بغداد – إسطنبول', 'مطار إسطنبول IST', 'يومياً', '07:00', '11:00', '349,000', '638,000'),
    ('2 - إسطنبول صبيحة', 'بغداد – إسطنبول', 'مطار صبيحة SAW', 'يومياً', '11:00', '14:45', '328,000', '596,000'),
    ('3 - أنقرة', 'بغداد – أنقرة', 'مطار أنقرة ESB', 'السبت والأربعاء', '06:00', '09:30', '327,000', '595,000'),
    ('4 - أنطاليا', 'بغداد – أنطاليا', 'مطار أنطاليا AYT', 'الاثنين والخميس', '18:00', '21:30', '349,000', '629,000'),
    ('5 - سامسون', 'بغداد – سامسون', 'مطار سامسون SZF', 'الأربعاء والجمعة', '10:10', '13:10', '321,000', '575,000'),
]

css = '''
/* تصميم الوجهة الواحدة */
.ttl{position:absolute;left:0;right:0;top:20px;text-align:center;font-family:Tajawal;font-weight:700;font-size:76px;line-height:88px;background:linear-gradient(180deg,#FFFFFF 30%,#D9EBDD 100%);-webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 3px 6px rgba(0,0,0,.25))}
.apt{position:absolute;left:0;right:0;top:112px;display:flex;justify-content:center;align-items:center;gap:14px;font-family:TajawalT;font-weight:600;font-size:31px;color:#E2C67A}
.apt i{display:block;width:60px;height:2px;background:linear-gradient(90deg,rgba(201,164,76,0),#C9A44C)}.apt i:last-child{transform:scaleX(-1)}
.prices{position:absolute;left:228px;width:824px;top:170px;height:172px;display:flex;gap:24px;direction:rtl}
.pc{flex:1;border-radius:26px;color:#0E4D2C;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}
.pc .lb{font-family:Tajawal;font-weight:700;font-size:34px;line-height:1;position:relative;z-index:1}
.pc::after{height:34%!important;opacity:.55}
.pc>div{position:relative;z-index:1}
.pc .fr{font-family:TajawalT;font-weight:600;font-size:22px;margin-top:8px;opacity:.85}
.pc .pr{display:flex;align-items:baseline;gap:10px;direction:rtl;margin-top:2px}
.pc .pr b{font-family:Tajawal;font-weight:700;font-size:64px;line-height:1.05;direction:ltr}
.pc .pr span{font-family:TajawalT;font-weight:700;font-size:28px}
.det{position:absolute;left:228px;width:824px;top:362px;height:122px;display:flex;gap:18px;direction:rtl}
.dt{flex:1;min-width:0;border-radius:22px;background:linear-gradient(180deg,rgba(255,255,255,.13),rgba(255,255,255,.05));border:1.5px solid rgba(201,164,76,.6);box-shadow:inset 0 1px 0 rgba(255,255,255,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px}
.dt .k{font-family:TajawalT;font-weight:600;font-size:27px;color:#D6E8DA;white-space:nowrap}
.dt .v{font-family:Tajawal;font-weight:700;font-size:42px;line-height:1.05;color:#fff;white-space:nowrap}
.dt .v.tm{direction:ltr;color:#F1DA95}
.dt .v.sm{font-size:33px}
.dt.wide{flex:1.45}
.bar{top:512px!important}
.nt{top:626px!important;font-size:23px!important}
.n0{position:absolute;top:660px;left:0;right:0;text-align:center;font-family:TajawalT;font-weight:500;font-size:20px;color:#BFD8C5}
'''

panel_re = re.compile(r'<div class="panel">.*?\n</div>\n</div>\n<script>', re.S)
bar = re.search(r'<div class="bar gl gold">.*?</div></div>', src, re.S).group(0)
notes = re.findall(r'<div class="nt n[12]">.*?</div>', src, re.S)

for fn, ttl, apt, days, dep, ret, ow, rt in DEST:
    sm = ' sm' if len(days) > 8 else ''
    panel = f'''<div class="panel">
  <div class="ttl">{ttl}</div>
  <div class="apt"><i></i>{apt}<i></i></div>
  <div class="prices">
    <div class="pc gl gold"><div class="lb">ذهاب</div><div class="fr">ابتداءً من</div><div class="pr"><b>{ow}</b><span>د.ع</span></div></div>
    <div class="pc gl wht"><div class="lb">ذهاب وإياب</div><div class="fr">ابتداءً من</div><div class="pr"><b>{rt}</b><span>د.ع</span></div></div>
  </div>
  <div class="det">
    <div class="dt wide"><span class="k">أيام التشغيل</span><span class="v{sm}">{days}</span></div>
    <div class="dt"><span class="k">الإقلاع من بغداد</span><span class="v tm">{dep}</span></div>
    <div class="dt"><span class="k">إقلاع العودة</span><span class="v tm">{ret}</span></div>
  </div>
  {bar}
  {notes[0]}
  {notes[1]}
</div>
</div>
<script>'''
    out = panel_re.sub(lambda m: panel, src, count=1)
    out = out.replace('</style>', css + '</style>', 1)
    out = out.replace('url("أساس - بلا شعار العراقية.png")', 'url("../أساس - بلا شعار العراقية.png")')
    out = out.replace('src="شعار العراقية (من الإعلان).png"', 'src="../شعار العراقية (من الإعلان).png"')
    out = out.replace('"../../07-أدوات/', '"../../../07-أدوات/').replace('"../../01-الشعار/', '"../../../01-الشعار/')
    out = re.sub(r'<title>.*?</title>', f'<title>{ttl}</title>', out)
    assert 'class="ttl"' in out
    open(os.path.join(HERE, fn + '.html'), 'w').write(out)
    print('ok', fn)
