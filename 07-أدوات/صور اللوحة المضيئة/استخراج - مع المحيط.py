# Wide stills of the lit board WITH its surroundings (Ihsan, 23 Dec 2026), 1080x1350 (4:5).
# Static shot: median of aligned frames. Moving shots: sharpest frame in a short window + light denoise.
# Then highlight roll-off (night), light local contrast, saturation and sharpening.
# Usage: python3 "استخراج - مع المحيط.py" <out dir>
import subprocess, sys, os, tempfile, glob
import numpy as np, cv2
CLIPS = "/home/user/sama-diyala/14-الفيديو/مقاطع/المكتب/"
VIEWS = [  # name, clip, start, frames, top y of the 4:5 crop, night, stack?
  ("1 - عند الغروب", "المكتب - اللوحة المضيئة عند الغروب ثم الواجهة.mov", 0.0, 4, 230, False, False),
  ("2 - ليلاً على الشارع", "المكتب - اللوحة المضيئة ليلاً ثم الواجهة.mov", 1.5, 9, 220, True, False),
  ("3 - ليلاً من الأمام", "المكتب - اللوحة المضيئة ليلاً (لقطة ثابتة).mov", 0.3, 24, 250, True, True),
  ("4 - ليلاً من الأسفل", "المكتب - اللوحة المضيئة ليلاً ثم الواجهة.mov", 0.05, 9, 330, True, False),
  ("5 - ليلاً مع المولّدة", "المكتب - الشارع ليلاً واللوحة المضيئة ثم الواجهة.mov", 4.85, 9, 250, True, False),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def frames(clip, t, n):
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", CLIPS + clip, "-frames:v", str(n), f"{d}/%03d.png"], check=True)
    return [cv2.imread(f) for f in sorted(glob.glob(d + "/*.png"))]

def sharpest(fs):
    return max(fs, key=lambda f: cv2.Laplacian(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.CV_64F).var())

def stack(fs):
    ref = fs[len(fs) // 2].astype(np.float32); g0 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY); al = []
    for f in fs:
        c = f.astype(np.float32); g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); W = np.eye(2, 3, dtype=np.float32)
        try:
            _, W = cv2.findTransformECC(g0, g, W, cv2.MOTION_EUCLIDEAN, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-6), None, 5)
            al.append(cv2.warpAffine(c, W, (c.shape[1], c.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT))
        except cv2.error: pass
    return np.median(np.stack(al), axis=0).astype(np.uint8)

def enhance(u, night):
    x = u / 255.0
    if night:
        k = 0.72
        x = np.where(x > k, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k) * 1.6)) / (1 - np.exp(-1.6)), x)
        x = np.clip(x, 0, 1) ** 1.04
    u = (x * 255).astype(np.uint8)
    lab = cv2.cvtColor(u, cv2.COLOR_BGR2LAB); L, A, B = cv2.split(lab)
    L = cv2.createCLAHE(clipLimit=1.4 if night else 1.2, tileGridSize=(8, 8)).apply(L)
    u = cv2.cvtColor(cv2.merge([L, A, B]), cv2.COLOR_LAB2BGR)
    hsv = cv2.cvtColor(u, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.08, 0, 255)
    u = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)
    b = cv2.GaussianBlur(u, (0, 0), 1.2)
    return cv2.addWeighted(u, 1.5, b, -0.5, 0)

for name, clip, t, n, y0, night, stk in VIEWS:
    fs = frames(clip, t, n)
    img = stack(fs) if stk else sharpest(fs)
    if not stk: img = cv2.fastNlMeansDenoisingColored(img, None, 5 if night else 3, 5 if night else 3, 7, 21)
    img = enhance(img[y0:y0 + 1350, :1080], night)
    cv2.imwrite(f"{out}/{name}.png", img); print(name, img.shape)
