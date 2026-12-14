"""يولّد خامة الكرة بهوية سماء ديالى من بيانات Natural Earth 1:10m (متجهة، فتبقى حادة):
public/world.png (8192×4096) للكرة كلها، وpublic/patch.png رقعة الشرق الأوسط بدقة عالية للقطة القريبة.
الاستخدام: python3 tools/gen_textures.py <land10.json>
"""
import json, sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

polys = json.load(open(sys.argv[1]))


def unwrap(r):
    """يجعل خطوط الطول متصلة عبر خط 180 حتى لا تظهر خطوط أفقية عبر الخريطة."""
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
topo = Image.open('tools/topology.png').convert('F')

OCEAN = np.array([7, 46, 28], float)      # أخضر داكن للبحر
OCEAN_COAST = np.array([16, 72, 44], float)
LAND_LO = np.array([32, 104, 64], float)   # يابسة منخفضة
LAND_HI = np.array([96, 150, 98], float)   # مرتفعات
GOLD = np.array([214, 186, 110], float)

PATCH = dict(L0=22.0, L1=68.0, B0=12.0, B1=50.0)


RELIEF = 0.45


def render(W, H, L0, L1, B0, B1, ss=2, coast_w=1.0):
    sx, sy = W * ss / (L1 - L0), H * ss / (B1 - B0)
    def xy(r):
        return [((lon - L0) * sx, (B1 - lat) * sy) for lon, lat in r]
    def inside(r):
        lons = [p[0] for p in r]; lats = [p[1] for p in r]
        return not (max(lons) < L0 - 1 or min(lons) > L1 + 1 or max(lats) < B0 - 1 or min(lats) > B1 + 1)
    m = Image.new('L', (W * ss, H * ss), 0)
    d = ImageDraw.Draw(m)
    sel = [p for p in polys if inside(p[0])]
    for p in sel:
        d.polygon(xy(p[0]), fill=255)
    for p in sel:
        for h in p[1:]:
            d.polygon(xy(h), fill=0)
    # خط الساحل
    c = Image.new('L', (W * ss, H * ss), 0)
    dc = ImageDraw.Draw(c)
    lw = max(1, round(coast_w * ss))
    for p in sel:
        for r in p:
            dc.line(xy(r) + [xy(r)[0]], fill=255, width=lw)
    mask = np.asarray(m.resize((W, H), Image.LANCZOS), float) / 255
    coast = np.asarray(c.resize((W, H), Image.LANCZOS), float) / 255
    # ارتفاعات للتظليل
    tw, th = topo.size
    box = ((L0 + 180) / 360 * tw, (90 - B1) / 180 * th, (L1 + 180) / 360 * tw, (90 - B0) / 180 * th)
    el = np.asarray(topo.transform((W, H), Image.EXTENT, box, Image.BICUBIC), float) / 255
    el = cv2.GaussianBlur(el.astype(np.float32), (0, 0), max(1.0, 0.2 * W / (L1 - L0)))
    gy, gx = np.gradient(el)
    k = W / (L1 - L0) / 11.4  # تطبيع الميل بين الدقتين
    shade = np.clip(1 + (-gx * 0.8 - gy * 0.6) * 60 / k * RELIEF, 0.85, 1.12)
    hmix = np.clip(el * 1.6, 0, 1)[..., None] * (0.35 + 0.65 * RELIEF)
    land = (LAND_LO * (1 - hmix) + LAND_HI * hmix) * shade[..., None]
    # توهج خفيف للبحر قرب الساحل
    glow = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), W / 700)
    ocean = OCEAN * (1 - glow[..., None] * 0.9) + OCEAN_COAST * (glow[..., None] * 0.9)
    img = ocean * (1 - mask[..., None]) + land * mask[..., None]
    a = (coast * 0.55)[..., None]
    img = img * (1 - a) + GOLD * a
    return np.clip(img, 0, 255).astype(np.uint8)


world = render(8192, 4096, -180, 180, -90, 90, ss=2, coast_w=1.1)
Image.fromarray(world).save('public/world.png', optimize=True)
print('world')

P = PATCH
PW = int((P['L1'] - P['L0']) * 110); PH = int((P['B1'] - P['B0']) * 110)
pt = render(PW, PH, P['L0'], P['L1'], P['B0'], P['B1'], ss=2, coast_w=2.0)
yy, xx = np.mgrid[0:PH, 0:PW]
m = 0.1
fx = np.minimum(xx / (PW * m), (PW - 1 - xx) / (PW * m)).clip(0, 1)
fy = np.minimum(yy / (PH * m), (PH - 1 - yy) / (PH * m)).clip(0, 1)
al = fx * fy; al = al * al * (3 - 2 * al)
Image.fromarray(np.dstack([pt, (al * 255).astype(np.uint8)]), 'RGBA').save('public/patch.png', optimize=True)
print('patch', PW, PH, P)
