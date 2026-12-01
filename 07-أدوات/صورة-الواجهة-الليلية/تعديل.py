# تعديل صورة واجهة المكتب الليلية (1 كانون الأول 2026، بطلب إحسان: "مبهرة"):
# 1- تصحيح ميلان الخطوط العمودية (التصوير من الأسفل) بنسبة 75% ثم قص الحواف
# 2- إزالة تشويش خفيفة  3- سماء "الساعة الزرقاء" بدل السماء البنفسجية الرمادية
# 4- تدرّج لوني: تباين وظلال أعمق وإبراز الإضاءة الخضراء بتوهج  5- حدة وتظليل أطراف خفيف
# الاستخدام: python3 تعديل.py <الصورة> <الخرج>
import sys, cv2, numpy as np
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]
im = np.asarray(ImageOps.exif_transpose(Image.open(src)).convert('RGB'))
H, W = im.shape[:2]

# 1) الميلان: خطان عموديان مرجعيان مقاسان بـ Hough (يسار x≈541 بزاوية -5.5°، يمين x≈1312 بزاوية +2.4°)
def xat(xm, ym, deg, y): return xm + np.tan(np.radians(deg)) * (y - ym)
L0, L1 = xat(541, 1534, -5.47, 0), xat(541, 1534, -5.47, H)
R0, R1 = xat(1312, 1275, 2.44, 0), xat(1312, 1275, 2.44, H)
k = 0.75
srcq = np.float32([[L0, 0], [R0, 0], [R1, H], [L1, H]])
dstq = np.float32([[L0 + (L1 - L0) * k, 0], [R0 + (R1 - R0) * k, 0], [R1, H], [L1, H]])
M = cv2.getPerspectiveTransform(srcq, dstq)
warp = cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_LANCZOS4, borderValue=(0, 0, 0))
valid = cv2.warpPerspective(np.full((H, W), 255, np.uint8), M, (W, H), flags=cv2.INTER_NEAREST)
cols = np.where((valid[:60] > 0).all(0))[0]; x0, x1 = cols.min() + 4, cols.max() - 4
w = x1 - x0; h = int(round(w * 4 / 3)); h = min(h, H); y0 = H - h    # نسبة 3:4 كالأصل، والقص من الأعلى
img = warp[y0:H, x0:x1].copy()
H, W = img.shape[:2]

# 2) تشويش التصوير الليلي
img = cv2.fastNlMeansDenoisingColored(img, None, 3, 3, 7, 21)
f = img.astype(np.float32) / 255

# 3) السماء: البكسلات الداكنة المائلة للبنفسجي في الأعلى
r, g, b = f[..., 0], f[..., 1], f[..., 2]
lum = f.mean(2)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
sky = ((b > r - 0.01) & (b > g) & (lum < 0.55) & (yy < H * 0.40)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(sky, 8)
keep = np.zeros_like(sky)
for i in range(1, n):                         # فقط المناطق المتصلة بحافة الصورة العليا أو الجانبية الكبيرة
    x, y, ww, hh, a = st[i]
    if a > 3000 and (y <= 2 or x <= 2 or x + ww >= W - 2): keep[lab == i] = 1
keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
m = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 2.5)[..., None]
t = (yy / (H * 0.30)).clip(0, 1)[..., None]
top = np.array([0.020, 0.055, 0.150], np.float32); hor = np.array([0.150, 0.290, 0.560], np.float32)
skyc = top * (1 - t) + hor * t
skyc = skyc * (0.85 + 0.3 * (lum[..., None] / max(lum[keep > 0].mean(), 1e-3) - 1) * 0.5 + 0.15)   # نسيج الغيوم الخفيف
f = f * (1 - m) + skyc * m

# 4) التدرّج اللوني
f = np.clip(f, 0, 1) ** 0.92
s = 1 / (1 + np.exp(-(f - 0.5) * 7)); s = (s - s.min()) / (s.max() - s.min())
f = f * 0.62 + s * 0.38
L = f.mean(2, keepdims=True)
f = f + np.clip(1 - L / 0.35, 0, 1) * np.array([-0.004, 0.006, 0.016], np.float32)   # ظلال مائلة للأزرق
f = f * (1 + np.clip((L - 0.55) / 0.45, 0, 1) * np.array([0.03, 0.01, -0.02], np.float32))  # إضاءات دافئة قليلاً
# توهج الأحرف الخضراء والإضاءة البيضاء
grn = ((f[..., 1:2] - f[..., 0:1]) > 0.12) * np.clip((f[..., 1:2] - 0.5) / 0.4, 0, 1) * f
wht = np.clip((f.min(2, keepdims=True) - 0.85) / 0.15, 0, 1) * f
glow = cv2.GaussianBlur(grn, (0, 0), 9) * 0.9 + cv2.GaussianBlur(grn, (0, 0), 30) * 0.8 + cv2.GaussianBlur(wht, (0, 0), 14) * 0.35
f = 1 - (1 - np.clip(f, 0, 1)) * (1 - np.clip(glow, 0, 1) * 0.55)
# حيوية الألوان (الأخضر أكثر)
hsv = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_RGB2HSV)
hue = hsv[..., 0]; isg = ((hue > 90) & (hue < 160)).astype(np.float32)
hsv[..., 1] = np.clip(hsv[..., 1] * (1.06 + 0.12 * isg), 0, 1)
f = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
# 5) حدة وتظليل أطراف
bl = cv2.GaussianBlur(f, (0, 0), 1.2); f = f + 0.45 * (f - bl)
bl = cv2.GaussianBlur(f, (0, 0), 25); f = f + 0.12 * (f - bl)
v = 1 - 0.22 * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H * 0.55) / (H * 0.7)) ** 2)
f *= np.clip(v, 0.7, 1)[..., None]
Image.fromarray(np.clip(f * 255 + 0.5, 0, 255).astype(np.uint8)).save(out, quality=96)
print(W, H)
