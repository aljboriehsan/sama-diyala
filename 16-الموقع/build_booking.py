"""واجهة الحجز وحدها (الواجهة الخضراء ونموذج الحجز) في ملف واحد، من index.html نفسه، فتأخذ كل تعديلاته.
الاستعمال: python3 build_booking.py  ← samaa-diyala-booking.html في المجلد نفسه وفي 13-جاهز-للنشر."""
import re
from build_single import here, embed

s = (here / 'index.html').read_text(encoding='utf-8')
cuts = [
    (r'<header>.*?</header>\n?', 'الترويسة'),
    (r'<section class="band iawrap" id="iraqi">.*?</footer>\n?', 'الأقسام بعد الحجز'),
    (r'<a class="fab".*?</a>\n?', 'الزر العائم'),
]
for pat, name in cuts:
    s, n = re.subn(pat, '', s, count=1, flags=re.S)
    assert n == 1, 'لم يُعثر على: ' + name
# زر اللغة (كان في الترويسة المحذوفة) يوضع في الواجهة الخضراء مقابل الرمز
btn = '<button class="lang hlang" id="lang" type="button" lang="en">English</button>'
s, n = re.subn(r'<span class="hsp" aria-hidden="true"></span>', btn, s, count=1)
assert n == 1, 'لم يُعثر على: مكان زر اللغة'
css = (".hrow{grid-template-columns:var(--lw) minmax(0,1fr) minmax(var(--lw),auto)}"
       ".hlang{justify-self:end;background:transparent;border-color:rgba(255,255,255,.6);color:#fff;font-size:14px;padding:6px 12px}"
       ".hlang:hover{background:rgba(255,255,255,.12)}"
       "@media(max-width:600px){.hero{position:relative;padding-top:40px}.hrow{grid-template-columns:var(--lw) minmax(0,1fr)}"
       ".hlang{position:absolute;top:8px;inset-inline-end:max(5vw,16px);min-height:28px;padding:2px 10px;font-size:12px}}")
s, n = re.subn(r'</style>', css + '</style>', s, count=1)
assert n == 1
# البطاقات والفيزا غير معروضة هنا، فتُفرَّغ قوائمها حتى لا تُضمَّن صورها
s, n = re.subn(r'const tickets=\[.*?\n\];', 'const tickets=[];', s, count=1, flags=re.S)
assert n == 1, 'لم يُعثر على: قائمة تذاكر العراقية'
s, n = re.subn(r'const offers=\[.*?\n\];\nconst visas=\[.*?\n\];', 'const offers=[];\nconst visas=[];', s, count=1, flags=re.S)
assert n == 1, 'لم يُعثر على: قوائم البطاقات'
embed(s, 'samaa-diyala-booking.html')
