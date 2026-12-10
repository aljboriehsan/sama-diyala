# ينقل طائرة أور من مكانها في الصورة (فوق الكتابة) إلى المساحة بين الكتابة والبطاقة.
# يفصل الطائرة عن السماء بالفرق عن خلفية مقدّرة، ويملأ مكانها القديم بترميم السماء،
# ويمدّ السماء للأعلى (اختياري) بانعكاس أعلى الصورة حتى تنزل المعالم.
# الاستخدام: python3 "نقل الطائرة.py" <المصدر> <الخرج> x0,y0,x1,y1 <x الجديد> <y الجديد> <المقياس> [مد السماء]
import sys, numpy as np, cv2
src, out, box, nx, ny, sc = sys.argv[1:7]
ext = int(sys.argv[7]) if len(sys.argv) > 7 else 0
x0, y0, x1, y1 = map(int, box.split(',')); nx, ny, sc = int(nx), int(ny), float(sc)
im = cv2.imread(src).astype(np.float32)
crop = im[y0:y1, x0:x1]
# خلفية السماء: صورة مموّهة جداً من إطار المربع (الحواف سماء فقط)
ring = np.zeros(crop.shape[:2], np.uint8); ring[6:-6, 6:-6] = 255
bg = cv2.inpaint(crop.astype(np.uint8), ring, 25, cv2.INPAINT_TELEA).astype(np.float32)
bg = cv2.GaussianBlur(bg, (0, 0), 6)
d = np.abs(crop - bg).sum(2)
m = (d > 38).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(m)
keep = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA]); m = np.where(lab == keep, 255, 0).astype(np.uint8)
# ملء الثقوب داخل الطائرة (النوافذ والظلال)
ff = m.copy(); h, w = m.shape; cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 255); m = m | cv2.bitwise_not(ff)
alpha = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)
alpha = np.clip(alpha * 1.15, 0, 1)
# إزالة الطائرة من مكانها
full = np.zeros(im.shape[:2], np.uint8)
full[y0:y1, x0:x1] = cv2.dilate(m, np.ones((9, 9), np.uint8))
clean = cv2.inpaint(im.astype(np.uint8), full, 9, cv2.INPAINT_TELEA).astype(np.float32)
# حبيبات خفيفة حتى لا تبدو البقعة المرمّمة ملساء
noise = np.random.default_rng(1).normal(0, 1.6, clean.shape).astype(np.float32)
clean = np.where(full[..., None] > 0, clean + noise, clean)
# مد السماء للأعلى
if ext:
    B = 70; band = clean[:B]
    idx = np.array([i % (2 * B) for i in range(ext)]); idx = np.where(idx < B, idx, 2 * B - 1 - idx)
    top = band[idx][::-1].copy()
    g = (clean[:35].mean((0, 1)) - clean[35:70].mean((0, 1))) / 35
    top = top + g * np.arange(ext, 0, -1)[:, None, None]
    clean = np.vstack([top, clean])
    for i in range(8):
        a = (i + 1) / 9; r = ext - 4 + i
        clean[r] = clean[r] * a + clean[ext - 5] * (1 - a)
# لصق الطائرة في مكانها الجديد
pl = crop; al = alpha
if sc != 1:
    pl = cv2.resize(pl, None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC)
    al = cv2.resize(al, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR)
ph, pw = al.shape
reg = clean[ny:ny + ph, nx:nx + pw]
clean[ny:ny + ph, nx:nx + pw] = reg * (1 - al[..., None]) + pl * al[..., None]
cv2.imwrite(out, np.clip(clean + .5, 0, 255).astype(np.uint8))
cv2.imwrite(out.rsplit('.', 1)[0] + ' - قناع.png', m)
print(clean.shape)
