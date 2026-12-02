"""يفرّغ لوحة المحل المجاور (يسار الصورة الثانية للواجهة الليلية) ويخفي كتاباته.
1- اللوحة (x 0-326, y 600-1091): تُستبدل بسطح أملس من نموذج متعدد حدود (درجة 4) لكل قناة،
   مُدرَّب على بكسلات اللوحة غير الكتابة، مع حبيبات بمستوى ضجيج الصورة وتدرّج عند الحواف.
2- شريط الشعارات الداكن تحت اللوحة: داخل المربعات يصير لوناً داكناً أملس.
3- كتابة الكاونتر وشعاره داخل المحل: inpaint على البكسلات الملوّنة/الداكنة فقط.
الاستخدام: python3 "إخفاء لوحة المحل المجاور.py" <الداخل> <الخارج>
"""
import sys, numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src).astype(np.float32)          # BGR
H, W = im.shape[:2]
rng = np.random.default_rng(7)

def polyfit_fill(img, x0, y0, x1, y1, keep, deg=4):
    reg = img[y0:y1, x0:x1]
    h, w = reg.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    u = (xx / (w - 1)) * 2 - 1; v = (yy / (h - 1)) * 2 - 1
    terms = [u**i * v**j for i in range(deg + 1) for j in range(deg + 1 - i)]
    A = np.stack([t.ravel() for t in terms], 1)
    m = keep.ravel()
    model = np.zeros_like(reg)
    for c in range(3):
        coef, *_ = np.linalg.lstsq(A[m], reg[..., c].ravel()[m], rcond=None)
        model[..., c] = (A @ coef).reshape(h, w)
    return model

# ---------- 1) the sign panel ----------
x0, y0, x1, y1 = 0, 600, 326, 1091
reg = im[y0:y1, x0:x1]
lum = reg.mean(2)
smooth = cv2.medianBlur(lum.astype(np.uint8), 61).astype(np.float32)
text = (np.abs(lum - smooth) > 5)
gb = reg[..., 1] - (reg[..., 0] + reg[..., 2]) / 2      # greenish letters
text |= gb > 6
text = cv2.dilate(text.astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool)
model = polyfit_fill(im, x0, y0, x1, y1, ~text)
# residual noise of clean area -> grain
res = (reg - model)[~text]
sd = float(np.clip(res.std(), 0, 2.2))
grain = rng.normal(0, sd, model.shape[:2]).astype(np.float32)
grain = cv2.GaussianBlur(grain, (0, 0), 0.8)[..., None] * 1.6
new = model + grain
# feather on right and top edges (left edge is the image border, bottom meets the dark strip)
h, w = new.shape[:2]
a = np.ones((h, w), np.float32)
f = 5
a[:, w - f:] *= np.linspace(1, 0, f)[None, :]
a[:f, :] *= np.linspace(0, 1, f)[:, None]
a = a[..., None]
im[y0:y1, x0:x1] = new * a + reg * (1 - a)

# ---------- 2) dark logo tiles strip ----------
# model = row profile (median across the strip) + column profile measured on the clean top rows
# (keeps the thin lighter gaps between tiles), then blended over the logos' band only.
sy0, sy1, sx1 = 1094, 1151, 318
strip = im[sy0:sy1, 0:sx1].copy()
rowp = np.median(strip, 1)                          # (h,3)
top = strip[0:9].mean(0)                            # (w,3) clean rows
colp = top - np.median(top, 0)
colp = cv2.GaussianBlur(colp[None].astype(np.float32), (0, 0), sigmaX=1.0, sigmaY=0.1)[0]
model = rowp[:, None, :] + colp[None, :, :]
model += rng.normal(0, 1.0, model.shape[:2])[..., None]
h = strip.shape[0]
a = np.ones((h, 1, 1), np.float32)
a[:4, 0, 0] = np.linspace(0, 1, 4); a[-4:, 0, 0] = np.linspace(1, 0, 4)
im[sy0:sy1, 0:sx1] = model * a + strip * (1 - a)

# ---------- 3) counter logo + text inside the shop ----------
cx0, cy0, cx1, cy1 = 0, 1408, 116, 1490
c = im[cy0:cy1, cx0:cx1]
cl = c.mean(2)
cg = c[..., 1] - (c[..., 0] + c[..., 2]) / 2
cm = (cg > 6) | (cl < np.percentile(cl, 90) - 28)
# keep the dark plant stem crossing the logo (neutral dark, x 60-84, above y 1450)
yy, xx = np.mgrid[cy0:cy1, cx0:cx1]
stem = (xx > 58) & (xx < 86) & (yy < 1452) & (cg < 6)
cm &= ~stem
cm = cv2.dilate(cm.astype(np.uint8), np.ones((5, 5), np.uint8))
pad = 12
big = im[cy0 - pad:cy1 + pad, 0:cx1 + pad].clip(0, 255).astype(np.uint8)
mk = np.zeros(big.shape[:2], np.uint8); mk[pad:pad + cm.shape[0], 0:cm.shape[1]] = cm
big = cv2.inpaint(big, mk, 6, cv2.INPAINT_TELEA)
im[cy0 - pad:cy1 + pad, 0:cx1 + pad] = big.astype(np.float32)

cv2.imwrite(out, im.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('saved', out)
