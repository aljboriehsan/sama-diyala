"""يبني نسخة من الصفحة في ملف واحد (الخطوط والصور مضمّنة) تعمل على الهاتف والحاسوب بلا إنترنت تقريباً.
الاستعمال: python3 build_single.py  ← samaa-diyala-website-home.html في المجلد نفسه وفي 13-جاهز-للنشر."""
import base64, re, pathlib, shutil
here = pathlib.Path(__file__).parent


def embed(s, out_name):
    """يضمّن الخطوط والمطارات والصور في الصفحة ويكتبها في المجلد وفي 13-جاهز-للنشر."""
    fonts = here.parent / '07-أدوات' / 'خطوط'
    ff = ''
    for w in (500, 700, 800):
        for sub, rng in (('arabic', 'U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200E,U+2010-2011,U+204F,U+2E41'), ('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+2074,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')):
            b = base64.b64encode((fonts / f'tajawal-{sub}-{w}-normal.woff2').read_bytes()).decode()
            ff += f"@font-face{{font-family:Tajawal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}\n"
    # نزيل روابط Google Fonts ونضع الخطوط المضمّنة
    s = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', s)
    s = re.sub(r'<link href="https://fonts\.googleapis\.com[^>]*>\n?', '', s)
    s = s.replace('<style>', '<style>\n' + ff, 1)
    # بيانات المطارات تُضمَّن نصاً داخل الصفحة
    js = (here / 'assets' / 'airports.js').read_text(encoding='utf-8')
    tag = '<script src="assets/airports.js"></script>'
    assert tag in s, 'وسم المطارات غير موجود'
    s = s.replace(tag, '<script>\n' + js + '</script>')
    mime = {'.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml'}
    for f in sorted((here / 'assets').iterdir()):
        key = 'assets/' + f.name
        if key in s:
            s = s.replace(key, f'data:{mime[f.suffix]};base64,' + base64.b64encode(f.read_bytes()).decode())
    assert 'assets/' not in s, 'بقي مسار صورة غير مضمّن'
    out = here / out_name
    out.write_text(s, encoding='utf-8')
    shutil.copy(out, here.parent / '13-جاهز-للنشر' / out.name)
    print(out.name, round(out.stat().st_size / 1024), 'KB')


if __name__ == '__main__':
    embed((here / 'index.html').read_text(encoding='utf-8'), 'samaa-diyala-website-home.html')
