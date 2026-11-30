# يولّد نسخ "بعد الخصم" لوجهات تركيا الخمس من ملفاتها الحالية (يُشغَّل بعد build.py)
# سعر ذهاب وإياب بعد الخصم كبيراً، والسعر السابق صغيراً مشطوباً (جدول 30 تشرين الثاني 2026 في 15-الأسعار/تذاكر العراقية.md)
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DEST = [('1 - إسطنبول', '589,000', '570,000'), ('2 - إسطنبول صبيحة', '550,000', '535,000'),
        ('3 - أنقرة', '538,000', '525,000'), ('4 - أنطاليا', '555,000', '540,000'), ('5 - سامسون', '491,000', '475,000')]
css = '''
.dsc{flex-direction:row!important;justify-content:space-between!important;padding:0 54px}
.dsc .dl{display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.dsc .lb{font-size:46px!important}
.dsc .tg{font-family:TajawalT;font-weight:700;font-size:23px;background:#0E4D2C;color:#F1DA95;border-radius:999px;padding:5px 16px 7px}
.dsc .dp{display:flex;flex-direction:column;align-items:flex-end}
.dsc .old{font-family:TajawalT;font-weight:600;font-size:30px;color:rgba(14,77,44,.62);direction:rtl}
.dsc .old s{text-decoration:none;position:relative;direction:ltr;display:inline-block}
.dsc .old s::after{content:"";position:absolute;left:-4px;right:-4px;top:52%;height:3px;background:#B3261E;transform:rotate(-8deg);border-radius:2px}
.dsc .pr b{font-size:82px!important}
.dsc .pr span{font-size:34px!important}
'''
for fn, old, new in DEST:
    s = open(os.path.join(HERE, fn + '.html')).read()
    block = f'''<div class="prices">
    <div class="pc gl gold dsc">
      <div class="dl"><div class="lb">ذهاب وإياب</div><div class="tg">سعر جديد بعد الخصم</div></div>
      <div class="dp"><div class="old"><s>{old}</s> د.ع</div><div class="pr"><b>{new}</b><span>د.ع</span></div></div>
    </div>
  </div>
  '''
    s2 = re.sub(r'<div class="prices">.*?</div>\s*</div>\s*</div>\s*(?=<div class="det">)', block, s, count=1, flags=re.S)
    assert s2 != s and s2.count('class="det"') == 1
    s2 = s2.replace('</style>', css + '</style>', 1)
    open(os.path.join(HERE, fn + ' (بعد الخصم).html'), 'w').write(s2)
    print('ok', fn)
