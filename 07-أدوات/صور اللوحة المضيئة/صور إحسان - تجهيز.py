# Board photos Ihsan sent (23 Dec 2026): orient, hide the neighbour shop (blur), crop out the generators,
# light denoise. Writes 4:5 photo crops (then EDSR x2) and full "video bases" with the blur baked in.
# Usage: python3 "صور إحسان - تجهيز.py" <out dir>
import sys, os, numpy as np, cv2
from PIL import Image, ImageOps
SRC = "/home/user/sama-diyala/08-الصور/اللوحة المضيئة (أرسلها إحسان)/"
# name: (4:5 crop x0,y0,x1,y1 , blur zones for the neighbour "نجمة الساحل")
P = {
  "IMG_5994": ((0, 40, 1120, 1440), []),
  "IMG_5976": ((330, 0, 1246, 1145), []),
  "IMG_5991": ((350, 0, 1366, 1270), [(0, 1000, 352, 1420)]),
  "IMG_5989": ((110, 0, 1449, 1674), [(0, 1200, 112, 1900)]),
  "IMG_5981": ((0, 100, 1449, 1911), [(0, 1530, 240, 2130)]),
  "IMG_5982": ((0, 0, 1449, 1811), [(0, 1215, 345, 1840)]),
}
out = sys.argv[1]; os.makedirs(out + "/crops", exist_ok=True); os.makedirs(out + "/bases", exist_ok=True)

def hide(img, zones):
    for (x0, y0, x1, y1) in zones:
        m = np.zeros(img.shape[:2], np.float32); m[y0:y1, x0:x1] = 1
        m = cv2.GaussianBlur(m, (0, 0), 14)[..., None]
        b = cv2.GaussianBlur(img, (0, 0), 38).astype(np.float32)
        g = cv2.cvtColor(cv2.cvtColor(b.astype(np.uint8), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR).astype(np.float32)
        b = b * 0.45 + g * 0.55                      # drain the red so nothing reads
        img = (img * (1 - m) + b * m).astype(np.uint8)
    return img

for n, (c, zones) in P.items():
    im = np.array(ImageOps.exif_transpose(Image.open(SRC + n + ".jpg")).convert("RGB"))[..., ::-1].copy()
    im = cv2.fastNlMeansDenoisingColored(im, None, 3, 3, 7, 21)
    im = hide(im, zones)
    cv2.imwrite(f"{out}/bases/{n}.png", im)
    x0, y0, x1, y1 = c
    cv2.imwrite(f"{out}/crops/{n}.png", im[y0:y1, x0:x1]); print(n, x1 - x0, y1 - y0)
