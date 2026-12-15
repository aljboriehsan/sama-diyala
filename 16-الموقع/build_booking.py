"""واجهة الحجز وحدها (الواجهة الخضراء ونموذج الحجز) في ملف واحد، من index.html نفسه، فتأخذ كل تعديلاته.
الاستعمال: python3 build_booking.py  ← samaa-diyala-booking.html في المجلد نفسه وفي 13-جاهز-للنشر."""
import re
from build_single import here, embed

s = (here / 'index.html').read_text(encoding='utf-8')
cuts = [
    (r'<header>.*?</header>\n?', 'الترويسة'),
    (r'<section class="band" id="offers">.*?</footer>\n?', 'الأقسام بعد الحجز'),
    (r'<a class="fab".*?</a>\n?', 'الزر العائم'),
]
for pat, name in cuts:
    s, n = re.subn(pat, '', s, count=1, flags=re.S)
    assert n == 1, 'لم يُعثر على: ' + name
embed(s, 'samaa-diyala-booking.html')
