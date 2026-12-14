"""خريطة الأرض بالألوان الطبيعية وحواف حادة:
الألوان من صورة ناسا Blue Marble (ملكية عامة)، والسواحل والبحيرات من Natural Earth 1:10m (متجهة).
لون اليابسة يُمدّ إلى ما بعد الساحل ولون البحر كذلك، ثم يُقصّان بقناع الساحل الحاد، فلا يظهر الضباب عند التقريب.
الناتج: public/world.png (8192×4096) وpublic/patch.png (رقعة الشرق الأوسط من نسخة مكبّرة ×4 بـ EDSR).
الاستخدام: python3 tools/gen_natural.py <land10.json>
"""
import json, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

polys = json.load(open(sys.argv[1]))


def unwrap(r):
    out = [list(r[0])]
    for lon, lat in r[1:]:
        prev = out[-1][0]
        while lon - prev > 180: lon -= 360
        while lon - prev < -180: lon += 360
        out.append([lon, lat])
    return out


fixed = []
for p in polys:
    rings = [unwrap(r) for r in p]
    lons = [q[0] for q in rings[0]]
    fixed.append(rings)
    if min(lons) < -180: fixed.append([[[a + 360, b] for a, b in r] for r in rings])
    if max(lons) > 180: fixed.append([[[a - 360, b] for a, b in r] for r in rings])
polys = fixed


def land_mask(W, H, L0, L1, B0, B1, ss=2):
    sx, sy = W * ss / (L1 - L0), H * ss / (B1 - B0)
    def xy(r):
        return [((lon - L0) * sx, (B1 - lat) * sy) for lon, lat in r]
    def inside(r):
        lons = [p[0] for p in r]; lats = [p[1] for p in r]
        return not (max(lons) < L0 - 1 or min(lons) > L1 + 1 or max(lats) < B0 - 1 or min(lats) > B1 + 1)
    m = Image.new('L', (W * ss, H * ss), 0)
    d = ImageDraw.Draw(m)
    sel = [p for p in polys if inside(p[0])]
    for p in sel: d.polygon(xy(p[0]), fill=255)
    for p in sel:
        for h in p[1:]: d.polygon(xy(h), fill=0)
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255


def extend(img, m):
    """يمدّ ألوان المنطقة m إلى خارجها (تطبيع بالتمويه على عدة مقاييس)."""
    out = img * m[..., None]
    have = m.copy()
    res = np.where(m[..., None] > 0.5, img, 0).astype(np.float32)
    filled = m > 0.5
    for s in (1.5, 4, 10, 25, 60, 150):
        num = cv2.GaussianBlur(img * m[..., None], (0, 0), s)
        den = cv2.GaussianBlur(m, (0, 0), s)[..., None]
        ok = (den[..., 0] > 0.04) & ~filled
        res[ok] = (num / np.maximum(den, 1e-6))[ok]
        filled |= ok
    res[~filled] = img[~filled]
    return res


def build(src, W, H, L0, L1, B0, B1, denoise):
    """src: صورة الألوان للمنطقة نفسها (أي دقة)."""
    sh, sw = src.shape[:2]
    m_lo = land_mask(sw, sh, L0, L1, B0, B1)
    s = src.astype(np.float32)
    if denoise:
        s = cv2.bilateralFilter(s, 7, 18, 3)
    land = extend(s, (m_lo > 0.5).astype(np.float32) * np.clip((m_lo - 0.5) * 4 + 0.5, 0, 1))
    sea = extend(cv2.GaussianBlur(s, (0, 0), 1.2), (m_lo < 0.5).astype(np.float32))
    land = cv2.resize(land, (W, H), interpolation=cv2.INTER_CUBIC)
    sea = cv2.resize(sea, (W, H), interpolation=cv2.INTER_CUBIC)
    m = land_mask(W, H, L0, L1, B0, B1)[..., None]
    img = sea * (1 - m) + land * m
    # حافة ضحلة خفيفة على جهة البحر تُبرز الساحل
    edge = cv2.GaussianBlur(m[..., 0], (0, 0), max(1.0, W / (L1 - L0) * 0.04)) * (1 - m[..., 0])
    img = img * (1 - edge[..., None] * 0.35) + np.array([150, 190, 200], np.float32) * (edge[..., None] * 0.35)
    return np.clip(img, 0, 255).astype(np.uint8)


bm = np.asarray(Image.open('tools/blue-marble-4096.jpg').convert('RGB'))
world = build(bm, 8192, 4096, -180, 180, -90, 90, denoise=True)
Image.fromarray(world).save('public/world.png', optimize=True)
print('world')

# الرقعة: حدود صورة EDSR بالضبط
P = dict(L0=2343 / 4096 * 360 - 180, L1=2776 / 4096 * 360 - 180, B0=90 - 819 / 2048 * 180, B1=90 - 477 / 2048 * 180)
ed = np.asarray(Image.open('tools/blue-marble-middle-east-edsr-x4.jpg').convert('RGB'))
PW = int((P['L1'] - P['L0']) * 110); PH = int((P['B1'] - P['B0']) * 110)
pt = build(ed, PW, PH, P['L0'], P['L1'], P['B0'], P['B1'], denoise=True)
yy, xx = np.mgrid[0:PH, 0:PW]
fm = 0.1
fx = np.minimum(xx / (PW * fm), (PW - 1 - xx) / (PW * fm)).clip(0, 1)
fy = np.minimum(yy / (PH * fm), (PH - 1 - yy) / (PH * fm)).clip(0, 1)
al = fx * fy; al = al * al * (3 - 2 * al)
Image.fromarray(np.dstack([pt, (al * 255).astype(np.uint8)]), 'RGBA').save('public/patch.png', optimize=True)
print('patch', PW, PH, P)
