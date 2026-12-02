# يقص صور الوجهات إلى 1242×2208 (1080×1920 مع هامش 15% لحركة التقريب) حول نقطة التركيز
import os, sys
from PIL import Image, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(HERE, '..', '..', '08-الصور', 'وجهات')
W, H = 1242, 2208
PHOTOS = {  # المفتاح: (الملف، تركيز أفقي، تركيز عمودي)
    'istanbul': ('إسطنبول - ترام شارع الاستقلال ليلاً (الأصل).jpg', .50, .50),
    'beirut':   ('بيروت - صخرة الروشة (طبيعية بأفق مستوٍ).jpg', .42, .50),
    'ankara':   ('ويكيميديا (للريل)/أنقرة.jpg', .50, .45),
    'amman':    ('عمّان - معبد هرقل في جبل القلعة (الأصل، ويكيميديا).jpg', .62, .45),
    'cairo':    ('مصر - القاهرة والنيل عند الغروب (أرسلها إحسان).jpg', .55, .55),
    'muscat':   ('ويكيميديا (للريل)/مسقط - مظلة كورنيش مطرح.jpg', .33, .50),
    'moscow':   ('ويكيميديا (للريل)/موسكو.jpg', .50, .50),
    'delhi':    ('ويكيميديا (للريل)/دلهي - بوابة الهند ليلاً.jpg', .42, .40),
    'guangzhou':('ويكيميديا (للريل)/غوانزو - برج كانتون ليلاً.jpg', .52, .50),
}
for k, (f, fx, fy) in PHOTOS.items():
    p = os.path.join(R, f)
    if not os.path.exists(p): print('missing', k); continue
    im = Image.open(p).convert('RGB'); w, h = im.size
    s = max(W / w, H / h); nw, nh = round(w * s), round(h * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = min(max(round(fx * nw - W / 2), 0), nw - W); y = min(max(round(fy * nh - H / 2), 0), nh - H)
    im = im.crop((x, y, x + W, y + H))
    if s > 1.2: im = im.filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = ImageEnhance.Color(im).enhance(1.08)
    im.save(os.path.join(HERE, 'عناصر', 'صور', k + '.jpg'), quality=92); print('ok', k, round(s, 2))
