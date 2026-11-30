# يحوّل السماء الخضراء الباهتة حول القوس في "أساس - بلا شعار العراقية.png" إلى تدرّج أخضر فاقع (الغيوم البيضاء والطائرة تبقى)
# الاستخدام: python3 "أساس أخضر فاقع.py" <الأساس> <الخرج>
import sys, numpy as np
from PIL import Image, ImageFilter
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32)
H, W, _ = im.shape; S = W / 1280.0
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = xx / S, yy / S
x1, y1, x2, y2, rad = 196, 306, 1084, 893, 218
cx = np.clip(X, x1 + rad, x2 - rad); cy = y1 + rad
arch = (X >= x1) & (X <= x2) & (Y >= y1) & (Y <= y2) & ~((Y < y1 + rad) & (((X - cx) ** 2 + (Y - cy) ** 2) > rad ** 2))
r, g, b = im[..., 0], im[..., 1], im[..., 2]
L = (r * .3 + g * .59 + b * .11)
green = g - (r + b) / 2                      # السماء الخضراء الباهتة؛ الغيوم والطائرة محايدة
w = np.clip((green - 1.5) / 6, 0, 1) * ~arch
w = np.asarray(Image.fromarray((w * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2 * S))).astype(np.float32) / 255
# تدرّج عمودي مع ميل خفيف: أفتح وأشد إشراقاً أعلى اليمين، أعمق نحو الأسفل
t = np.clip((Y / 1600) * .85 + (1 - X / 1280) * .15, 0, 1)
stops = np.array([[0, 46, 160, 88], [.45, 26, 128, 66], [1, 12, 88, 46]], np.float32)
grad = np.stack([np.interp(t, stops[:, 0], stops[:, i]) for i in (1, 2, 3)], -1)
Lm = np.median(L[w > .9]) if (w > .9).any() else 220
tex = np.clip(L / Lm, .75, 1.25)[..., None]     # يبقي نسيج الغيوم الخفيفة
new = grad * (0.7 + 0.3 * tex)
im = im * (1 - w[..., None]) + new * w[..., None]
Image.fromarray(np.clip(im + .5, 0, 255).astype(np.uint8)).save(sys.argv[2])
