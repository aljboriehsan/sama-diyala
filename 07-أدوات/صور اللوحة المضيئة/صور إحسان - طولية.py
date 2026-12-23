# Vertical 9:16 versions (2160x3840) of the board photos (Ihsan, 23 Dec 2026), from the cleaned bases of
# "صور إحسان - تجهيز.py" (neighbour blurred). Generators stay cropped out: where the board has sky above it,
# the frame is a wider crop with the night sky extended upward; where the board touches the top, a narrower crop.
# Usage: python3 "صور إحسان - طولية.py" <bases dir> <out dir>
import sys, os, numpy as np, cv2
B, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
V = [  # base, out name, crop (x0, y0, x1, y1), extend sky on top?
  ("IMG_5994", "1 - من الأمام على الشارع", (0, 0, 1120, 1440), True),
  ("IMG_5976", "2 - من الأمام مع المباني", (330, 0, 1246, 1145), True),
  ("IMG_5991", "3 - من الأسفل مع الواجهة", (350, 0, 1366, 1270), True),
  ("IMG_5989", "4 - من الأسفل والواجهة قريبة", (110, 0, 1122, 1799), False),
  ("IMG_5981", "5 - من تحت اللوحة", (0, 0, 1449, 1911), True),
  ("IMG_5982", "6 - اللوحة والواجهة", (300, 0, 1319, 1811), False),
]
rng = np.random.default_rng(7)

def extend_sky(c, H):
    h, w = c.shape[:2]; add = H - h
    if add <= 0: return c[-H:]
    band = c[:40].astype(np.float32)
    col = cv2.GaussianBlur(band.mean(axis=0, keepdims=True), (0, 0), sigmaX=w / 6)      # 1 x w x 3, smooth
    noise_sd = float(np.clip(band.std(axis=0).mean() * 0.5, 1.5, 5))
    ys = np.linspace(1, 0, add)[:, None, None]                                          # 1 at the top
    sky = col * (1 - 0.35 * ys ** 1.3)                                                  # a little darker upward
    sky = sky + rng.normal(0, noise_sd, (add, w, 1)).astype(np.float32)
    sky = cv2.GaussianBlur(sky, (0, 0), 0.7)
    out = np.vstack([sky, c.astype(np.float32)])
    # soften the seam: blend the first 70 rows of the photo into the smooth sky
    k = 70; a = np.linspace(0, 1, k)[:, None, None]
    out[add:add + k] = out[add:add + k] * a + (col + rng.normal(0, noise_sd, (k, w, 1))) * (1 - a)
    return np.clip(out, 0, 255).astype(np.uint8)

def finish(im):
    im = cv2.fastNlMeansDenoisingColored(im, None, 6, 6, 7, 21)
    up = cv2.resize(im, (2160, 3840), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    g = cv2.cvtColor(up.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
    e = cv2.magnitude(cv2.Sobel(g, cv2.CV_32F, 1, 0, 3), cv2.Sobel(g, cv2.CV_32F, 0, 1, 3))
    m = np.clip((cv2.GaussianBlur(e, (0, 0), 2) - 18) / 60, 0, 1)[..., None]
    up = up + (up - cv2.GaussianBlur(up, (0, 0), 1.6)) * (1.1 * m)
    return np.clip(up, 0, 255).astype(np.uint8)

for n, t, (x0, y0, x1, y1), ext in V:
    c = cv2.imread(f"{B}/{n}.png")[y0:y1, x0:x1]
    w = x1 - x0; H = round(w * 16 / 9)
    c = extend_sky(c, H) if ext else c
    assert abs(c.shape[0] - H) <= 2, (n, c.shape, H)
    cv2.imwrite(f"{OUT}/{t}.png", finish(c)); print(t, w, H)
