# Clear stills of the lit street board from Ihsan's clips (23 Dec 2026).
# For each view: N consecutive frames -> align on the crop (ECC homography) -> median stack (removes night noise)
# -> highlight roll-off + local contrast + light saturation -> PNG (then EDSR x2 and a final light sharpen).
# Usage: python3 استخراج.py <out dir>
import subprocess, sys, os, tempfile, glob
import numpy as np, cv2
CLIPS = "/home/user/sama-diyala/14-الفيديو/مقاطع/المكتب/"
VIEWS = [  # name, clip, start time, frames, crop (x0,y0,x1,y1) in the 1080x1920 rotated frame, night?
  ("1 - عند الغروب", "المكتب - اللوحة المضيئة عند الغروب ثم الواجهة.mov", 0.05, 5, (20, 300, 1080, 1110), False),
  ("2 - عند الغروب على الشارع", "المكتب - اللوحة المضيئة عند الغروب ثم الواجهة.mov", 0.0, 4, (0, 230, 1080, 1580), False),
  ("3 - ليلاً من الأمام", "المكتب - اللوحة المضيئة ليلاً (لقطة ثابتة).mov", 0.3, 24, (150, 340, 800, 860), True),
  ("4 - ليلاً من الأسفل", "المكتب - اللوحة المضيئة ليلاً ثم الواجهة.mov", 0.1, 7, (0, 470, 640, 1130), True),
  ("5 - ليلاً من الجانب", "المكتب - اللوحة المضيئة ليلاً والسير إلى الواجهة.mov", 4.1, 7, (470, 300, 1040, 1030), True),
]
out = sys.argv[1]; os.makedirs(out, exist_ok=True)

def frames(clip, t, n):
    d = tempfile.mkdtemp()
    subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", CLIPS + clip, "-frames:v", str(n), f"{d}/%03d.png"], check=True)
    return [cv2.imread(f) for f in sorted(glob.glob(d + "/*.png"))]

def stack(fs, box):
    x0, y0, x1, y1 = box
    crops = [f[y0:y1, x0:x1].astype(np.float32) for f in fs]
    ref = crops[len(crops) // 2]; g0 = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    al = []
    for c in crops:
        g = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY); W = np.eye(3, dtype=np.float32)
        try:
            _, W = cv2.findTransformECC(g0, g, W, cv2.MOTION_HOMOGRAPHY, (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6), None, 5)
            al.append(cv2.warpPerspective(c, W, (c.shape[1], c.shape[0]), flags=cv2.INTER_CUBIC + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT))
        except cv2.error:
            pass
    return np.median(np.stack(al), axis=0)

def enhance(img, night):
    x = img / 255.0
    if night:  # roll off the near-clipped lit face so the print detail shows
        k = 0.72; hi = x > k
        x = np.where(hi, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k) * 1.6)) / (1 - np.exp(-1.6)), x)
        x = np.clip(x, 0, 1) ** 1.06
    u = (x * 255).astype(np.uint8)
    lab = cv2.cvtColor(u, cv2.COLOR_BGR2LAB); L, A, B = cv2.split(lab)
    L = cv2.createCLAHE(clipLimit=1.6 if night else 1.3, tileGridSize=(6, 6)).apply(L)
    lab = cv2.merge([L, A, B]); u = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
    hsv = cv2.cvtColor(u, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] = np.clip(hsv[..., 1] * 1.10, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)

# side view: keep only the board (and its pole); the rest of the night background is darkened,
# which hides another shop's red "R" sign above it and the stacking smear of our facade lettering
KEEP = {"5 - ليلاً من الجانب": [[(45, 0), (135, 15), (528, 282), (528, 712), (100, 605), (40, 615)],
                                   [(335, 640), (405, 640), (405, 730), (335, 730)]]}

def keep_only(img, polys):
    m = np.zeros(img.shape[:2], np.uint8)
    for p in polys: cv2.fillPoly(m, [np.array(p, np.int32)], 255)
    m = cv2.GaussianBlur(m, (0, 0), 3).astype(np.float32)[..., None] / 255
    dark = cv2.GaussianBlur(img, (0, 0), 25).astype(np.float32) * 0.12
    return (img * m + dark * (1 - m)).astype(np.uint8)

for name, clip, t, n, box, night in VIEWS:
    img = enhance(stack(frames(clip, t, n), box), night)
    if name in KEEP: img = keep_only(img, KEEP[name])
    cv2.imwrite(f"{out}/{name} (قبل التكبير).png", img); print(name, img.shape)
