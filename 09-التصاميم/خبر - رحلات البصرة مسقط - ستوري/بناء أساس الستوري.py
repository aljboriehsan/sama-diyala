"""أساس الستوري من صورة الواجهة 3 المصححة: سماء ممدودة للأعلى 390 بكسل (لون كل عمود من صفوف السماء،
مع تعتيم نحو الأعلى)، وأرضية ممدودة للأسفل 330 بكسل بانعكاس صفوفها الأخيرة مع تعتيم تدريجي."""
import numpy as np, cv2
im = cv2.imread('../../08-الصور/المكتب - الواجهة ليلاً 3 (مصححة الكتابة).jpg').astype(np.float32)
H, W = im.shape[:2]; E, B = 390, 330
rng = np.random.default_rng(2)
col = cv2.GaussianBlur(im[2:50].mean(0)[None], (0, 0), sigmaX=25, sigmaY=0.1)[0]
t = np.linspace(0, 1, E)[:, None, None]
top = col[None] * (0.74 + 0.26 * t ** 0.8) + rng.normal(0, 1.0, (E, W, 1))
bot = im[H - B:][::-1].copy()
k = np.linspace(1, 0.45, B)[:, None, None]
bot = cv2.GaussianBlur(bot, (0, 0), 2.5) * k
out = np.vstack([top, im, bot])
for i in range(6):
    a = (i + 1) / 7; out[E + i] = out[E + i] * a + top[-1] * (1 - a)
cv2.imwrite('أساس الستوري.jpg', out.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print(out.shape, 'scaled height at 1080:', out.shape[0] * 1080 / W)
