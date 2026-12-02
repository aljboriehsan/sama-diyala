# يقص صور الوجهات إلى 1242×2208 (1080×1920 مع هامش 15% لحركة التقريب) ويوحّد ألوانها وإضاءتها في "جو واحد":
# تسوية التعريض وتوازن الأبيض، ثم مطابقة متوسط الإضاءة وتباينها مع هدف واحد، ثم تدرّج لوني موحّد
# (ظلال مائلة للأخضر المزرق وإضاءات دافئة) وتشبّع موحّد، وحدة خفيفة. وقبلها نقل ألوان جزئي (Reinhard) نحو صورة إسطنبول عند الغروب.
import os, numpy as np, cv2
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(HERE, '..', '..', '08-الصور', 'وجهات'); S = os.path.join(V, 'صور الريل (أرسلها إحسان)')
W, H = 1242, 2208
PHOTOS = {  # المفتاح: (الملف، تركيز أفقي، تركيز عمودي، تكبير إضافي)
    'istanbul':  (os.path.join(S, 'إسطنبول - برج غلطة من البحر.jpg'), .49, .50, 1.00),
    'beirut':    (os.path.join(S, 'بيروت - خليج جونية من الأعلى.jpg'), .55, .58, 1.20),
    'ankara':    (os.path.join(S, 'أنقرة - ضريح أتاتورك.jpg'), .62, .58, 1.30),
    'amman':     (os.path.join(S, 'عمّان - المدينة والعلم.jpg'), .45, .50, 1.00),
    'cairo':     (os.path.join(V, 'مصر - القاهرة والنيل عند الغروب (أرسلها إحسان).jpg'), .55, .55, 1.00),
    'muscat':    (os.path.join(S, 'مسقط - المدينة والبحر.jpg'), .55, .57, 1.25),
    'moscow':    (os.path.join(S, 'موسكو - موسكو سيتي.jpg'), .52, .50, 1.00),
    'delhi':     (os.path.join(S, 'دلهي - بوابة الهند.jpg'), .52, .50, 1.00),
    'guangzhou': (os.path.join(S, 'غوانزو - برج كانتون.jpg'), .48, .50, 1.00),
}
def crop(im, fx, fy, z):
    h, w = im.shape[:2]; s = max(W / w, H / h) * z
    im = cv2.resize(im, (round(w * s), round(h * s)), interpolation=cv2.INTER_LANCZOS4 if s > 1 else cv2.INTER_AREA)
    nh, nw = im.shape[:2]
    x = min(max(round(fx * nw - W / 2), 0), nw - W); y = min(max(round(fy * nh - H / 2), 0), nh - H)
    return im[y:y + H, x:x + W], s
def transfer(f, ref, kl=0.45, kab=0.75):
    # نقل ألوان (Reinhard في Lab) نحو صورة مرجعية واحدة حتى تصير الصور كلها بجو واحد
    a = cv2.cvtColor(f.astype(np.float32), cv2.COLOR_RGB2LAB); r = cv2.cvtColor(ref.astype(np.float32), cv2.COLOR_RGB2LAB)
    ma, sa = a.reshape(-1, 3).mean(0), a.reshape(-1, 3).std(0) + 1e-3; mr, sr = r.reshape(-1, 3).mean(0), r.reshape(-1, 3).std(0)
    t = (a - ma) / sa * sr + mr; k = np.array([kl, kab, kab], np.float32)
    return np.clip(cv2.cvtColor(a + (t - a) * k, cv2.COLOR_LAB2RGB), 0, 1)
def grade(f):
    # 1) تسوية: مدّ القنوات بين النسبتين 0.5% و99.5% (بنصف القوة) وتوازن أبيض جزئي
    lo = np.percentile(f, 0.5, axis=(0, 1)); hi = np.percentile(f, 99.5, axis=(0, 1))
    f = f * 0.5 + np.clip((f - lo.mean()) / (hi.mean() - lo.mean()), 0, 1) * 0.5
    m = f.reshape(-1, 3).mean(0); f = f * (1 + 0.35 * (m.mean() / m - 1))
    # 2) مطابقة الإضاءة: متوسط 0.45 وانحراف 0.24 (بثلثي القوة)
    L = f @ np.array([.299, .587, .114], np.float32); mu, sd = L.mean(), L.std()
    Ln = (L - mu) / max(sd, 1e-3) * 0.24 + 0.45; Lt = L + (Ln - L) * 0.67
    f = f * (np.clip(Lt, 0.005, 1.2) / np.maximum(L, 0.005))[..., None]
    f = np.clip(f, 0, 1)
    # 3) منحنى S خفيف
    s = 1 / (1 + np.exp(-(f - 0.5) * 6)); s = (s - s.min()) / (s.max() - s.min()); f = f * 0.7 + s * 0.3
    # 4) تدرّج موحّد: ظلال أخضر مزرق وإضاءات دافئة ذهبية (ألوان الهوية)
    L = (f @ np.array([.299, .587, .114], np.float32))[..., None]
    sh = np.clip(1 - L / 0.45, 0, 1); hl = np.clip((L - 0.55) / 0.45, 0, 1)
    f = f + sh * np.array([-0.012, 0.020, 0.018], np.float32) + hl * np.array([0.035, 0.018, -0.025], np.float32)
    # 5) تشبّع موحّد: متوسط التشبع نحو 0.38
    hsv = cv2.cvtColor(np.clip(f, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    k = np.clip(0.38 / max(hsv[..., 1].mean(), 0.05), 0.85, 1.6); hsv[..., 1] = np.clip(hsv[..., 1] * (1 + (k - 1) * 0.8), 0, 1)
    f = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    # 6) حدة ووضوح خفيف
    b = cv2.GaussianBlur(f, (0, 0), 1.0); f = f + 0.35 * (f - b)
    b = cv2.GaussianBlur(f, (0, 0), 18); f = f + 0.10 * (f - b)
    return np.clip(f, 0, 1)
os.makedirs(os.path.join(HERE, 'عناصر', 'صور'), exist_ok=True)
REF = None   # المرجع: إسطنبول عند الغروب (دفء ذهبي وماء أزرق)
for k, (p, fx, fy, z) in PHOTOS.items():
    im = np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255
    c, s = crop(im, fx, fy, z)
    if REF is None: REF = c.copy()
    g = grade(transfer(c.astype(np.float32), REF) if k != 'istanbul' else c.astype(np.float32))
    Image.fromarray((g * 255 + .5).astype(np.uint8)).save(os.path.join(HERE, 'عناصر', 'صور', k + '.jpg'), quality=93)
    print('ok', k, 'scale', round(s, 2))
