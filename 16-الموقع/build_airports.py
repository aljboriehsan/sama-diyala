"""يقرأ airports.xlsx (جدول المطارات) ويكتب assets/airports.js الذي يستعمله البحث في نموذج الحجز.
الاستعمال بعد أي تعديل على الجدول: python3 build_airports.py ثم python3 build_single.py
الأعمدة: الرمز، المدينة، المطار، الدولة، City، Airport، Country، القسم."""
import json, pathlib, openpyxl
here = pathlib.Path(__file__).parent
ws = openpyxl.load_workbook(here / 'airports.xlsx', read_only=True).active
rows, seen = [], set()
for r in ws.iter_rows(min_row=2, values_only=True):
    if not r or not r[0]:
        continue
    r = [str(v or '').strip() for v in r[:8]]
    code = r[0].upper()
    assert len(code) == 3 and code.isalpha(), f'رمز غير صالح: {code}'
    assert code not in seen, f'رمز مكرر: {code}'
    seen.add(code)
    sec = {'العراق': 0, 'المنطقة والدول العربية': 1}.get(r[7], 2)
    rows.append([code, *r[1:7], sec])
js = '/* مولّد من airports.xlsx بأداة build_airports.py، لا يُعدَّل يدوياً */\nwindow.AIRPORTS=' + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + ';\n'
(here / 'assets' / 'airports.js').write_text(js, encoding='utf-8')
print(len(rows), 'airports ->', 'assets/airports.js', round(len(js.encode()) / 1024, 1), 'KB')
