# تعديل صورة واجهة المكتب الليلية (1 كانون الأول 2026، بطلب إحسان: "مبهرة"):
# 1- تصحيح ميلان الخطوط العمودية (التصوير من الأسفل) بنسبة 75% ثم قص الحواف
# 2- إزالة تشويش خفيفة  3- سماء "الساعة الزرقاء" بدل السماء البنفسجية الرمادية
# 4- تدرّج لوني: تباين وظلال أعمق وإبراز الإضاءة الخضراء بتوهج  5- حدة وتظليل أطراف خفيف
# 0- تصحيح اللافتة: الألف في السطر الثاني، ونقطتا التاء المربوطة المطفأتان في السطر الأول، وتوحيد أخضر السطرين الأخيرين
# الاستخدام: python3 تعديل.py <الصورة> <الخرج>
import sys, cv2, numpy as np
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]

# 0) تصحيحات اللافتة (بطلب إحسان) بإحداثيات الصورة الأصلية بعد تدويرها:
#  أ- السطر الثاني "الخطوطا لجوية": نقل الألف 11 بكسل يساراً لتصير "الخطوط الجوية"
#  ب- السطر الأول: لوح نقطتَي التاء المربوطة في "الجوية" مطفأ، فيُرسم مضاءً بنسيج لوح مضاء من اللافتة نفسها
def fix_sign(a):
    a = a.copy()
    y0, y1 = 548, 640
    patch = a[y0:y1, 860:893].copy()
    wall = np.median(a[y0:y1, 849:861].astype(np.float32), 1)[:, None, :]
    a[y0:y1, 849:893] = np.clip(wall + np.random.default_rng(1).normal(0, 1.5, (y1 - y0, 44, 3)), 0, 255).astype(np.uint8)
    a[y0:y1, 849:882] = patch
    a[y0:y1, 882:896] = np.clip(wall + np.random.default_rng(2).normal(0, 1.5, (y1 - y0, 14, 3)), 0, 255).astype(np.uint8)  # يمحو هالة الألف القديمة
    for x, t in ((896, .35), (897, .7)):                                  # وصل ناعم مع حافة الطاء
        a[y0:y1, x] = np.clip(wall[:, 0] * (1 - t) + a[y0:y1, x].astype(np.float32) * t, 0, 255).astype(np.uint8)
    S = 4; X0, Y0, X1, Y1 = 640, 328, 700, 347
    w, h = (X1 - X0) * S, (Y1 - Y0) * S
    outer = np.zeros((h, w), np.uint8); inner = np.zeros((h, w), np.uint8)
    def rr(img, x0, y0, x1, y1, rad):
        cv2.rectangle(img, (x0 + rad, y0), (x1 - rad, y1), 255, -1); cv2.rectangle(img, (x0, y0 + rad), (x1, y1 - rad), 255, -1)
        for cx, cy in [(x0 + rad, y0 + rad), (x1 - rad, y0 + rad), (x0 + rad, y1 - rad), (x1 - rad, y1 - rad)]: cv2.circle(img, (cx, cy), rad, 255, -1)
    rr(outer, 0, 0, w - 1, h - 1, 7 * S); rr(inner, int(4.5 * S), int(4.5 * S), w - 1 - int(4.5 * S), h - 1 - int(4.5 * S), 4 * S)
    outer = cv2.resize(outer, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    inner = cv2.resize(inner, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    tex = cv2.resize(a[333:346, 310:348], (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_CUBIC).astype(np.float32)
    tex = tex * 0.6 + np.array([70, 214, 122], np.float32) * 0.4            # أخضر مشبع كباقي الأحرف
    rim = np.array([206, 226, 228], np.float32)
    reg = a[Y0:Y1, X0:X1].astype(np.float32)
    lit = rim * (1 - inner) + tex * inner
    a[Y0:Y1, X0:X1] = np.clip(reg * (1 - outer) + lit * outer, 0, 255).astype(np.uint8)
    # ج- السطران الأخيران: أخضر "محافظة" و"للسفر والسياحة" (أعمق وأشبع) يُعمَّم على باقي الكلمات (فرق Lab مقاس)
    lab = cv2.cvtColor(a, cv2.COLOR_RGB2LAB).astype(np.float32)
    shift = np.array([202.5, 70.0, 172.2], np.float32) - np.array([218.8, 77.6, 153.3], np.float32)
    for x0b, x1b, y0b, y1b in [(440, 576, 712, 818), (798, 1192, 712, 818), (783, 1222, 858, 962)]:
        reg = a[y0b:y1b, x0b:x1b].astype(np.float32); r_, g_ = reg[..., 0], reg[..., 1]
        w_ = (np.clip((g_ - r_ - 40) / 50, 0, 1) * np.clip((g_ - 140) / 40, 0, 1))[..., None]
        w_ = cv2.GaussianBlur(w_[..., 0], (0, 0), 0.8)[..., None]
        lab[y0b:y1b, x0b:x1b] += shift * w_
    a = cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_Lab2RGB)
    return a

im = fix_sign(np.asarray(ImageOps.exif_transpose(Image.open(src)).convert('RGB')))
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
