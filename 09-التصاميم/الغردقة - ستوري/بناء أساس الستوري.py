# يمد صورة إير كايرو (1122x1402) إلى نسبة الستوري 9:16 بإنزالها وملء السماء أعلاها وأسفلها بانعكاس متكرر
import sys, numpy as np
from PIL import Image
src, out, off_px = sys.argv[1], sys.argv[2], int(sys.argv[3])   # off_px: إزاحة الصورة للأسفل بمقياس الستوري (عرض 1080)
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W = im.shape[:2]; k = W / 1080
TH = int(round(1920 * k)); off = int(round(off_px * k))
res = np.zeros((TH, W, 3), np.float32); res[off:off+H] = im
def pingpong(band, n):
    B = len(band); idx = [i % (2*B) for i in range(n)]; idx = [i if i < B else 2*B-1-i for i in idx]
    return band[idx]
res[:off] = pingpong(im[:160], off)[::-1]
nb = TH - off - H
if nb > 0: res[off+H:] = pingpong(im[::-1][:160], nb)
for y0 in (off, off+H):   # دمج خفيف عند خطي الوصل
    for d in range(-6, 7):
        y = y0 + d
        if 0 < y < TH-1: res[y] = (res[y-1] + res[y] * 2 + res[y+1]) / 4
Image.fromarray(np.clip(res, 0, 255).astype(np.uint8)).save(out)
print(W, TH, off)
