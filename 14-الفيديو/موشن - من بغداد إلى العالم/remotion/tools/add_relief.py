"""يضيف ظل تضاريس حاداً فوق خريطة الألوان الطبيعية (ناتج gen_natural.py) حتى تبقى اللقطة القريبة عالية الجودة.
الارتفاعات من بلاطات Terrain Tiles المفتوحة على AWS (terrarium): z5 للكرة كاملة وz7 لرقعة الشرق الأوسط.
الألوان لا تتغير، فقط تفاصيل الجبال والوديان تصير حادة.
الاستخدام: python3 tools/add_relief.py <world.png الطبيعية> <patch.png الطبيعية> <مجلد البلاطات>
الناتج: public/world.png وpublic/patch.png
"""
import math, os, sys
import numpy as np
import cv2
from PIL import Image

W_IN, P_IN, TILES = sys.argv[1:4]


def tx(lon, z): return int((lon + 180) / 360 * 2 ** z)
def ty(lat, z):
    r = math.radians(lat); return int((1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z)


def elevation(W, H, L0, L1, B0, B1, z, xs, ys):
    M = np.zeros((len(ys) * 256, len(xs) * 256), np.float32)
    for i, y in enumerate(ys):
        for j, x in enumerate(xs):
            a = np.asarray(Image.open(os.path.join(TILES, f'z{z}_{x}_{y}.png')).convert('RGB'), np.float32)
            M[i * 256:(i + 1) * 256, j * 256:(j + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    n = 2 ** z
    lon = L0 + (np.arange(W) + 0.5) * (L1 - L0) / W
    lat = np.clip(B1 - (np.arange(H) + 0.5) * (B1 - B0) / H, -85.0, 85.0)
    mx = ((lon + 180) / 360 * n - xs[0]) * 256 - 0.5
    r = np.radians(lat)
    my = ((1 - np.log(np.tan(r) + 1 / np.cos(r)) / math.pi) / 2 * n - ys[0]) * 256 - 0.5
    X, Y = np.meshgrid(mx.astype(np.float32), my.astype(np.float32))
    return cv2.remap(M, X, Y, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE), lat


def hillshade(e, lat, px_deg, exag):
    my_ = 111320 / px_deg
    mx_ = my_ * np.maximum(np.cos(np.radians(lat)), 0.05)[:, None]
    gy, gx = np.gradient(e)
    gx = gx / mx_ * exag; gy = gy / my_ * exag
    az, alt = math.radians(315), math.radians(45)
    lx, ly, lz = math.cos(alt) * math.sin(az), math.cos(alt) * math.cos(az), math.sin(alt)
    hs = (-gx * lx + gy * ly + lz) / np.sqrt(gx * gx + gy * gy + 1)
    return np.clip(hs / lz, 0, 1.8)


def apply(img, e, lat, px_deg, exag, k):
    rgb = img[..., :3].astype(np.float32)
    land = np.clip(cv2.GaussianBlur((e > 0).astype(np.float32), (0, 0), 1.0), 0, 1)
    hs = hillshade(cv2.GaussianBlur(e, (0, 0), 0.6), lat, px_deg, exag)
    f = 1 + k * (hs - 1)
    rgb = rgb * (1 + (f - 1) * land)[..., None]
    out = np.clip(rgb, 0, 255).astype(np.uint8)
    return np.dstack([out, img[..., 3]]) if img.shape[2] == 4 else out


w = np.asarray(Image.open(W_IN).convert('RGB'))
H, W = w.shape[:2]
e, lat = elevation(W, H, -180, 180, -90, 90, 5, list(range(32)), list(range(32)))
Image.fromarray(apply(w, e, lat, W / 360, 14, 0.45)).save('public/world.png', optimize=True)
print('world.png')

L0, L1, B0, B1 = 25.927734375, 63.984375, 18.017578125, 48.076171875  # مطابقة لـ src/patch.ts
p = np.asarray(Image.open(P_IN).convert('RGBA'))
Hp, Wp = p.shape[:2]
z = 7
e, lat = elevation(Wp, Hp, L0, L1, B0, B1, z, list(range(tx(25, z), tx(65, z) + 1)), list(range(ty(49, z), ty(17, z) + 1)))
Image.fromarray(apply(p, e, lat, Wp / (L1 - L0), 8, 0.5), 'RGBA').save('public/patch.png', optimize=True)
print('patch.png')
