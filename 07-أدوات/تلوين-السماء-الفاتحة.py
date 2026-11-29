# يقرّب لون السماء الفاتحة (النعناعي المائل للأزرق) من أخضرنا الفاتح #E9F2EA
# يمسّ فقط البكسلات الفاتحة التي فيها ميل أخضر/أزرق خارج القوس (لا الطائرة البيضاء ولا صورة القوس ولا الشعار).
# الاستخدام: python3 تلوين-السماء-الفاتحة.py <الدخل> <الخرج> [x1 y1 x2 y2 r : مستطيل مدوّر الزوايا العليا يُستثنى، بنسبة من العرض]
import sys, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
H, W, _ = im.shape
r, g, b = im[..., 0], im[..., 1], im[..., 2]
lum = (r + g + b) / 3
w = np.clip((g - r - 8) / 10, 0, 1) * np.clip((lum - 165) / 20, 0, 1)
if len(sys.argv) >= 8:
    x1, y1, x2, y2, rad = [float(v) * W for v in sys.argv[3:8]]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    inside = (xx >= x1) & (xx <= x2) & (yy >= y1) & (yy <= y2)
    cx = np.clip(xx, x1 + rad, x2 - rad); cy = np.minimum(yy, y1 + rad)
    corner = (yy < y1 + rad) & (((xx - cx) ** 2 + (yy - cy) ** 2) > rad ** 2)
    w[inside & ~corner] = 0
# تنعيم الأوزان حتى لا تظهر بقع
from PIL import ImageFilter
w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(W / 400))).astype(np.float32) / 255
gain = np.array([1.055, 1.006, 0.988], np.float32)
res = im * (1 + (gain - 1) * w[..., None])
Image.fromarray(np.clip(res + .5, 0, 255).astype(np.uint8)).save(out)
