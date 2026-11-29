# يبني "أساس.png" من صورة إعلان العراقية المرفوعة ×2 (2560×3200):
# 1- إزالة الخط الأبيض المتوهج فوق الطائرة يميناً (انعكاس مرآتي للسماء فوقه مع تلاشٍ ناعم)
# 2- سماء القوس بتدرّج أخضرنا (خلط 60% فوق الأصل، الطائرة البيضاء لا تتأثر)
# 3- السماء الخلفية الفاتحة بالأخضر الفاتح
# الاستخدام: python3 "بناء الأساس.py" <الصورة المرفوعة ×2> <الخرج> [نسبة الأخضر=0.6]
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1], sys.argv[2]
mix = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = im.shape; S = W / 1280.0          # الإحداثيات أدناه بمقياس الأصل 1280×1600
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = xx / S, yy / S

# 1) الخط المتوهج: يبدأ عند y≈645.5 من مقدمة الطائرة حتى x≈1170
y0 = 641.5
a = np.clip((684 - Y) / 22, 0, 1); a = a * a * (3 - 2 * a)
a[Y < y0 - 4] = 0
a *= np.clip((Y - (y0 - 4)) / 2, 0, 1)
a *= np.clip((1175 - X) / 25, 0, 1)
# مقدمة الطائرة (قطع ناقص تقريبي) لا تُمس
nose = ((X - 637) / 84) ** 2 + ((Y - 724) / 76) ** 2 < 1
noseS = np.asarray(Image.fromarray((nose * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(3 * S))).astype(np.float32) / 255
a *= (1 - noseS) * (X > 600)
my = np.clip(2 * (y0 - 1.5) * S - yy, 0, H - 1).astype(int)   # انعكاس حول الخط
mir = im[my, xx.astype(int)]
im = im * (1 - a[..., None]) + mir * a[..., None]

# 2) سماء القوس: تدرّج أخضرنا للبكسلات المشبعة فقط
x1, y1, x2, y2, rad = 196, 306, 1084, 893, 218
cx = np.clip(X, x1 + rad, x2 - rad); cy = y1 + rad
arch = (X >= x1) & (X <= x2) & (Y >= y1) & (Y <= y2) & ~((Y < y1 + rad) & (((X - cx) ** 2 + (Y - cy) ** 2) > rad ** 2))
sat = (im.max(2) - im.min(2)) / np.maximum(im.max(2), 1)
wt = np.clip((sat - .12) / .25, 0, 1) * arch          # الطائرة البيضاء والغيوم لا تتأثر
L = (im @ np.array([.3, .59, .11], np.float32)) / 255
stops = np.array([[0, 8, 40, 24], [.35, 14, 77, 44], [.6, 47, 122, 80], [.85, 170, 205, 180], [1, 240, 248, 242]], np.float32)
duo = np.stack([np.interp(L, stops[:, 0], stops[:, i]) for i in (1, 2, 3)], -1)   # تدرّج بأخضرنا (#0E4D2C ثم #2F7A41)
k = mix * wt[..., None]
im = im * (1 - k) + duo * k

# 3) السماء الخلفية الفاتحة
r, g, b = im[..., 0], im[..., 1], im[..., 2]
lum = (r + g + b) / 3
w = np.clip((g - r - 6) / 10, 0, 1) * np.clip((lum - 160) / 20, 0, 1) * ~arch
w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3 * S))).astype(np.float32) / 255
gain = np.array([1.025, 0.995, 0.935], np.float32)
im = im * (1 + (gain - 1) * w[..., None])
Image.fromarray(np.clip(im + .5, 0, 255).astype(np.uint8)).save(out)
