"""يمدّ سماء صورة الواجهة 3 (أرسلها إحسان) للأعلى 140 بكسل حتى تتسع للترويسة:
لون كل عمود من متوسط صفوف السماء (2-50) منعّماً أفقياً، مع تعتيم خفيف نحو الأعلى وحبيبات."""
import numpy as np, cv2
src = '../../08-الصور/المكتب - الواجهة ليلاً 3 (مصححة الكتابة).jpg'
im = cv2.imread(src).astype(np.float32)
H, W = im.shape[:2]; E = 140
col = im[2:50].mean(0)
col = cv2.GaussianBlur(col[None], (0, 0), sigmaX=25, sigmaY=0.1)[0]
t = np.linspace(0, 1, E)[:, None, None]          # 0 at top, 1 at the photo edge
ext = col[None] * (0.86 + 0.14 * t)
ext += np.random.default_rng(1).normal(0, 1.0, (E, W, 1))
out = np.vstack([ext, im])
# blend the seam
for i in range(6):
    a = (i + 1) / 7
    out[E + i] = out[E + i] * a + ext[-1] * (1 - a)
cv2.imwrite('أساس - الصورة 3 بسماء ممدودة.jpg', out.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print(out.shape)
