# يفصل شعار العراقية من أعلى الأساس: يُخرج أساساً بلا الشعار (السماء مرمّمة) وطبقة الشعار بشفافية.
# الاستخدام: python3 "فصل شعار العراقية.py" <الأساس> <أساس بلا الشعار> <الشعار PNG>
import sys, numpy as np, cv2
from PIL import Image
src, out_bg, out_logo = sys.argv[1:4]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32)
S = im.shape[1] / 1280
x1, y1, x2, y2 = [int(v * S) for v in (566, 70, 730, 186)]     # حول الشعار (78–178، 574–722)
crop = im[y1:y2, x1:x2]
L = crop.mean(2)
bgest = cv2.GaussianBlur(crop, (0, 0), 25).mean(2)
mask = (L < bgest - 6).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((11, 11), np.uint8))
bg = cv2.inpaint(crop.astype(np.uint8), mask, 9, cv2.INPAINT_TELEA).astype(np.float32)
bg = cv2.GaussianBlur(bg, (0, 0), 6 * S) * (mask[..., None] > 0) + bg * (mask[..., None] == 0)
fg = np.array([18, 71, 13], np.float32)                          # أخضر العراقية #12470D
bl = bg.mean(2); fl = fg.mean()
alpha = np.clip((bl - L) / (bl - fl), 0, 1)
alpha[mask == 0] = 0
logo = np.dstack([np.broadcast_to(fg, crop.shape), alpha * 255]).astype(np.uint8)
# شدّ الحواف الشفافة إلى صفر حتى لا تبقى هالة
logo[..., 3][logo[..., 3] < 12] = 0
ys, xs = np.where(logo[..., 3] > 0)
Image.fromarray(logo[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA').save(out_logo)
# تنعيم قوي داخل منطقة الشعار مع حواف متدرجة حتى لا يبقى أثر خطوط
m2 = cv2.GaussianBlur(cv2.dilate(mask, np.ones((25, 25), np.uint8)).astype(np.float32) / 255, (0, 0), 8)[..., None]
bg = bg * (1 - m2) + cv2.GaussianBlur(bg, (0, 0), 10 * S) * m2
res = im.copy(); res[y1:y2, x1:x2] = bg
Image.fromarray(np.clip(res + .5, 0, 255).astype(np.uint8)).save(out_bg)
print('logo', xs.max() - xs.min() + 1, ys.max() - ys.min() + 1)
