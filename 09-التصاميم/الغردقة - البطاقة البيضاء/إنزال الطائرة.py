# ينزل الطائرة داخل الأساس بمقدار S بكسل (بقياس اللوحة 1600×800) ويملأ أعلى الصورة بانعكاس سماء الصورة نفسها
# الاستخدام: python3 "إنزال الطائرة.py" <المصدر> <الخرج> <S>
import sys, numpy as np
from PIL import Image
src, out, S = sys.argv[1], sys.argv[2], float(sys.argv[3])
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = im.shape; s = int(round(S * W / 1600))
res = np.empty_like(im); res[s:] = im[:H - s]
B = 80                                          # أعلى 80 صفاً من الصورة: سماء فقط بلا جناح
band = im[:B]
idx = np.array([(i % (2 * B)) for i in range(s)]); idx = np.where(idx < B, idx, 2 * B - 1 - idx)
top = band[idx][::-1].copy()                    # انعكاس متكرر للشريط العلوي (ذهاب وإياب)
# استمرار تدرّج السماء: الأعلى أغمق قليلاً كما في الصورة
g = (im[:40].mean((0, 1)) - im[40:80].mean((0, 1))) / 40   # تغيّر اللون لكل صف
k = np.arange(s, 0, -1)[:, None, None]
top = top + g * k
res[:s] = top
# دمج ناعم عند خط الالتقاء
for i in range(6):
    a = (i + 1) / 7
    res[s - 3 + i] = res[s - 3 + i] * a + res[s - 4] * (1 - a) if i < 3 else res[s - 3 + i]
Image.fromarray(np.clip(res + .5, 0, 255).astype(np.uint8)).save(out)
