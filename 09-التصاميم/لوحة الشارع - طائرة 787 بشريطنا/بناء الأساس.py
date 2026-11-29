# يبني أساس لوحة 4×2 م من صورة طائرة (نسبة 2:1): الصورة مصغّرة داخل اللوحة حتى تتسع للعناصر،
# وما حولها سماء متدرجة من ألوان سماء الصورة نفسها، والحواف متلاشية بنعومة.
# الاستخدام: python3 "بناء الأساس.py" <المصدر> <الخرج> <العرض بالبكسل (1600 للمعاينة، 6400 للطباعة)>
import sys, numpy as np
from PIL import Image, ImageFilter
src, out, W = sys.argv[1], sys.argv[2], int(sys.argv[3])
H = W // 2; k = W / 1600
FG_W, OX, OY, FEATHER = 1419, 96, 14, 120          # بقياس 1600×800
im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32)
# لون السماء لكل صف: متوسط البكسلات الزرقاء فقط (بلا الطائرة)
sky = (a[..., 2] - a[..., 0] > 45)
rows = np.array([a[y][sky[y]].mean(0) if sky[y].sum() > 50 else np.nan * np.ones(3) for y in range(a.shape[0])])
for c in range(3):
    v = rows[:, c]; idx = np.arange(len(v)); ok = ~np.isnan(v); rows[:, c] = np.interp(idx, idx[ok], v[ok])
# تنعيم عمودي قوي حتى لا تظهر خطوط أفقية من الغيوم
from scipy.ndimage import gaussian_filter1d
rows = gaussian_filter1d(rows, sigma=im.height / 18, axis=0, mode='nearest')
# مدّ التدرج على ارتفاع اللوحة: الصورة تبدأ عند OY، فنمدّ لونها الأعلى والأسفل
fh = FG_W / im.width * im.height
ys = (np.arange(H) / k - OY) / fh * im.height
ys = np.clip(ys, 0, im.height - 1)
bg = np.stack([np.interp(ys, np.arange(im.height), rows[:, c]) for c in range(3)], -1)
bg = np.repeat(bg[:, None, :], W, 1)
fgw, fgh = round(FG_W * k), round(fh * k)
fg = np.asarray(im.resize((fgw, fgh), Image.LANCZOS)).astype(np.float32)
yy, xx = np.mgrid[0:fgh, 0:fgw].astype(np.float32); F = FEATHER * k
d = np.minimum.reduce([xx, fgw - 1 - xx, yy, fgh - 1 - yy]) / F
al = np.clip(d, 0, 1); al = al * al * (3 - 2 * al)
x0, y0 = round(OX * k), round(OY * k)
y1, x1 = min(H, y0 + fgh), min(W, x0 + fgw)
reg = bg[y0:y1, x0:x1]; A = al[:y1 - y0, :x1 - x0, None]
bg[y0:y1, x0:x1] = fg[:y1 - y0, :x1 - x0] * A + reg * (1 - A)
Image.fromarray(np.clip(bg + .5, 0, 255).astype(np.uint8)).save(out)
