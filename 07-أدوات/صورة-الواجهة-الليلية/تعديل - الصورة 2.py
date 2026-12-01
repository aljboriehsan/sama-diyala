# تعديل الصورة الثانية لواجهة المكتب ليلاً (لقطة أوسع، 1 كانون الأول 2026، بطلب إحسان: نفس تعديلات الأولى):
# تصحيح اللافتة (الألف في السطر الثاني، ونقطتا التاء المربوطة المطفأتان في "الجوية"، وتوحيد أخضر السطرين الأخيرين)،
# وإزالة تشويش، وسماء "الساعة الزرقاء" بدل السماء السوداء، وتدرّج لوني وتوهج، وقص 4:5 من الأعلى. الخطوط العمودية مستقيمة فلا تصحيح ميلان.
# الاستخدام: python3 "تعديل - الصورة 2.py" <الصورة> <الخرج>
import sys, cv2, numpy as np
from PIL import Image, ImageOps
src, out = sys.argv[1], sys.argv[2]

# 0) تصحيحات اللافتة (بطلب إحسان) بإحداثيات الصورة الأصلية بعد تدويرها:
#  أ- السطر الثاني "الخطوطا لجوية": نقل الألف 11 بكسل يساراً لتصير "الخطوط الجوية"
#  ب- السطر الأول: لوح نقطتَي التاء المربوطة في "الجوية" مطفأ، فيُرسم مضاءً بنسيج لوح مضاء من اللافتة نفسها
def fix_sign(a):
    a = a.copy()
    # أ- الألف: إزاحة 6 بكسل يساراً
    y0, y1 = 815, 890
    patch = a[y0:y1, 811:836].copy()
    wall = np.median(a[y0:y1, 803:811].astype(np.float32), 1)[:, None, :]
    rng = np.random.default_rng(1)
    a[y0:y1, 803:838] = np.clip(wall + rng.normal(0, 1.5, (y1 - y0, 35, 3)), 0, 255).astype(np.uint8)
    a[y0:y1, 805:830] = patch
    for x, t in ((838, .35), (839, .7)):
        a[y0:y1, x] = np.clip(wall[:, 0] * (1 - t) + a[y0:y1, x].astype(np.float32) * t, 0, 255).astype(np.uint8)
    # ب- لوح نقطتي التاء المربوطة المطفأ فوق "الجوية"
    S = 6; X0, Y0, X1, Y1 = 649, 657, 691, 669
    w, h = (X1 - X0) * S, (Y1 - Y0) * S
    outer = np.zeros((h, w), np.uint8); inner = np.zeros((h, w), np.uint8)
    def rr(img, x0, y0, x1, y1, rad):
        cv2.rectangle(img, (x0 + rad, y0), (x1 - rad, y1), 255, -1); cv2.rectangle(img, (x0, y0 + rad), (x1, y1 - rad), 255, -1)
        for cx, cy in [(x0 + rad, y0 + rad), (x1 - rad, y0 + rad), (x0 + rad, y1 - rad), (x1 - rad, y1 - rad)]: cv2.circle(img, (cx, cy), rad, 255, -1)
    rr(outer, 0, 0, w - 1, h - 1, int(4.5 * S)); rr(inner, 3 * S, 3 * S, w - 1 - 3 * S, h - 1 - 3 * S, int(2.5 * S))
    outer = cv2.resize(outer, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    inner = cv2.resize(inner, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255
    face = np.array([96, 205, 131], np.float32) + rng.normal(0, 6, (Y1 - Y0, X1 - X0, 1)).astype(np.float32)
    rim = np.array([200, 228, 222], np.float32)
    reg = a[Y0:Y1, X0:X1].astype(np.float32)
    a[Y0:Y1, X0:X1] = np.clip(reg * (1 - outer) + (rim * (1 - inner) + face * inner) * outer, 0, 255).astype(np.uint8)
    # ج- أخضر "محافظة" و"للسفر والسياحة" على باقي كلمات السطرين (إزاحة Lab لكل كلمة)
    lab = cv2.cvtColor(a, cv2.COLOR_RGB2LAB).astype(np.float32)
    tgt = np.array([187.0, 84.4, 155.0], np.float32)
    for (x0b, x1b, y0b, y1b), m in [((528, 617, 952, 1022), (214.3, 85.6, 141.4)), ((738, 1042, 952, 1022), (209.5, 85.8, 142.0)),
                                    ((733, 812, 1057, 1127), (202.4, 85.5, 147.9)), ((818, 1062, 1057, 1127), (208.1, 85.3, 142.6))]:
        reg = a[y0b:y1b, x0b:x1b].astype(np.float32); r_, g_ = reg[..., 0], reg[..., 1]
        w_ = np.clip((g_ - r_ - 40) / 50, 0, 1) * np.clip((g_ - 130) / 40, 0, 1)
        w_ = cv2.GaussianBlur(w_, (0, 0), 0.8)[..., None]
        lab[y0b:y1b, x0b:x1b] += (tgt - np.array(m, np.float32)) * w_
    return cv2.cvtColor(np.clip(lab, 0, 255).astype(np.uint8), cv2.COLOR_Lab2RGB)

im = fix_sign(np.asarray(ImageOps.exif_transpose(Image.open(src)).convert('RGB')))
H, W = im.shape[:2]

# 1) قص 4:5 من الأعلى (السماء السوداء واسعة)
h = int(round(W * 5 / 4)); img = im[H - h:H].copy()
H, W = img.shape[:2]

# 2) تشويش التصوير الليلي
img = cv2.fastNlMeansDenoisingColored(img, None, 5, 5, 7, 21)
f = img.astype(np.float32) / 255

# 3) السماء: البكسلات الداكنة المائلة للبنفسجي في الأعلى
r, g, b = f[..., 0], f[..., 1], f[..., 2]
lum = f.mean(2)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
off = 2016 - H                                     # إزاحة القص عن الأصل
roof = np.where(xx < 345, 668, np.where(xx < 1150, 605 + (xx - 345) * (640 - 605) / 805, 900)) - off   # خط الأسطح المقاس
sky = ((lum < 0.16) & (yy < roof - 3)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(sky, 8)
keep = np.zeros_like(sky)
for i in range(1, n):                         # فقط المناطق المتصلة بحافة الصورة العليا أو الجانبية الكبيرة
    x, y, ww, hh, a = st[i]
    if a > 200: keep[lab == i] = 1
keep = cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
m = cv2.GaussianBlur(keep.astype(np.float32), (0, 0), 2.5)[..., None]
t = (yy / (H * 0.30)).clip(0, 1)[..., None]
top = np.array([0.020, 0.055, 0.150], np.float32); hor = np.array([0.150, 0.290, 0.560], np.float32)
skyc = top * (1 - t) + hor * t
skyc = skyc * (0.85 + 0.3 * (lum[..., None] / max(lum[keep > 0].mean(), 1e-3) - 1) * 0.5 + 0.15)   # نسيج الغيوم الخفيف
f = f * (1 - m) + skyc * m

# 4) التدرّج اللوني
f = np.clip(f, 0, 1) ** 0.85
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
