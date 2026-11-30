# يولّد تصاميم باقي وجهات العراقية بأسعار بعد الخصم (جدول 30 تشرين الثاني 2026) بنسخة "أبيض جلوس"
# من ملفَي إسطنبول والواجهة في ../وجهات (يُشغَّل بعد build.py وbuild_discount.py وbuild_white.py هناك)
import os, re
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', 'وجهات')
DEST = [  # (الملف، الوجهة، المطار، السابق، بعد الخصم، نوع التذكرة)
    ('1 - موسكو', 'موسكو', 'مطار فنوكوفو VKO', '943,000', '915,000', 'ذهاب وإياب'),
    ('2 - عمان', 'عمّان', 'مطار الملكة علياء AMM', '596,000', '580,000', 'ذهاب وإياب'),
    ('3 - بيروت', 'بيروت', 'مطار رفيق الحريري BEY', '419,000', '410,000', 'ذهاب وإياب'),
    ('4 - القاهرة', 'القاهرة', 'مطار القاهرة الدولي CAI', '595,000', '575,000', 'ذهاب وإياب'),
    ('5 - مسقط', 'مسقط', 'مطار مسقط الدولي MCT', '618,000', '595,000', 'ذهاب وإياب'),
    ('6 - دلهي', 'دلهي', 'مطار إنديرا غاندي DEL', '1,358,000', '1,300,000', 'محددة أو مفتوحة'),
    ('7 - غوانزو', 'غوانزو', 'مطار غوانزو بايون CAN', '2,672,000', '2,590,000', 'مفتوحة العودة'),
]
ist = open(os.path.join(SRC, '1 - إسطنبول (أبيض جلوس).html')).read()
for fn, city, apt, old, new, tk in DEST:
    s = ist.replace('<div class="ttl">بغداد – إسطنبول – بغداد</div>', f'<div class="ttl">بغداد – {city} – بغداد</div>')
    s = s.replace('مطار إسطنبول IST', apt).replace('<s>589,000</s>', f'<s>{old}</s>').replace('<b>570,000</b>', f'<b>{new}</b>')
    det = f'''<div class="det">
    <div class="dt"><span class="k">الانطلاق</span><span class="v">من بغداد</span></div>
    <div class="dt wide"><span class="k">التذكرة</span><span class="v">{tk}</span></div>
    <div class="dt"><span class="k">الطيران</span><span class="v">العراقية</span></div>
  </div>'''
    s2 = re.sub(r'<div class="det">.*?</div>\s*</div>', det, s, count=1, flags=re.S)
    assert s2 != s and city in s2 and new in s2
    s2 = re.sub(r'<title>.*?</title>', f'<title>بغداد – {city} – بغداد</title>', s2)
    s2 = s2.replace('"../', '"../').replace('</style>', '.dsc .pr b{font-size:clamp(60px,82px,82px)!important}\n</style>', 1)
    s2 = re.sub(r'<div class="nt n1">.*?</div>', '', s2, count=1, flags=re.S)  # ملاحظة الأوقات لا تلزم هنا
    open(os.path.join(HERE, fn + '.html'), 'w').write(s2); print('ok', fn)

cov = open(os.path.join(SRC, '0 - الواجهة (أبيض جلوس).html')).read()
chips = ''.join(f'<div class="ch2">{c}</div>' for c in ['موسكو', 'عمّان', 'بيروت', 'القاهرة', 'مسقط', 'دلهي', 'غوانزو'])
cov = re.sub(r'<div class="grid">.*?</div></div>', f'<div class="grid">{chips}</div>', cov, count=1, flags=re.S)
cov = cov.replace('<div class="cttl">رحلات العراقية إلى تركيا</div>', '<div class="cttl">أسعار جديدة على رحلات العراقية</div>')
cov = cov.replace('5 وجهات من بغداد، ذهاب وإياب', '7 وجهات من بغداد، بعد الخصم')
cov = re.sub(r'<title>.*?</title>', '<title>أسعار جديدة على رحلات العراقية</title>', cov)
cov = cov.replace('</style>', '.cv .grid{top:180px!important;gap:16px 16px!important;left:200px!important;width:880px!important}\n.ch2{min-width:190px!important;height:80px!important;font-size:40px!important;padding:6px 24px 0!important}\n</style>', 1)
cov = re.sub(r'<div class="nt n1">.*?</div>', '', cov, count=1, flags=re.S)
cov = re.sub(r'<b>الأسعار والمواعيد</b>', '<b>السعر الجديد</b>', cov)
assert 'موسكو' in cov and '7 وجهات' in cov
open(os.path.join(HERE, '0 - الواجهة.html'), 'w').write(cov); print('ok cover')

# دلهي: سعران في البطاقة نفسها (بطلب إحسان): محددة العودة 975,000 ومفتوحة العودة بعد الخصم
p = os.path.join(HERE, '6 - دلهي.html'); d = open(p).read()
two = """<div class="pc gl gold dsc dl2">
      <div class="col"><div class="lb2">محددة العودة</div><div class="pr"><b>975,000</b><span>د.ع</span></div></div>
      <div class="vs"></div>
      <div class="col"><div class="lb2">مفتوحة العودة</div><div class="old"><s>1,358,000</s> د.ع</div><div class="pr"><b>1,300,000</b><span>د.ع</span></div></div>
    </div>"""
d2 = re.sub(r'<div class="pc gl gold dsc">.*?</div>\s*</div>\s*</div>', two, d, count=1, flags=re.S)
assert d2 != d and '975,000' in d2
d2 = d2.replace('</style>', """.dl2{padding:0 34px!important;justify-content:space-around!important;align-items:center!important}
.dl2 .col{display:flex;flex-direction:column;align-items:center;justify-content:center;height:100%;padding-top:4px}
.dl2 .lb2{font-family:Tajawal;font-weight:700;font-size:32px;line-height:1;margin-bottom:6px}
.dl2 .old{font-size:24px!important;margin-bottom:-4px}
.dl2 .pr b{font-size:60px!important}
.dl2 .pr span{font-size:28px!important}
.dl2 .vs{width:2px;align-self:stretch;margin:26px 0;background:linear-gradient(180deg,rgba(14,77,44,0),rgba(14,77,44,.45),rgba(14,77,44,0))}
</style>""", 1)
open(p, 'w').write(d2); print('ok delhi two prices')
