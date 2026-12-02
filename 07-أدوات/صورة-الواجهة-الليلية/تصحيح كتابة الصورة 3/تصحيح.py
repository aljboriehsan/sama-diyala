"""يصحح ثلاث كتابات خاطئة في صورة الواجهة 3 (المحسّنة بالذكاء الاصطناعي):
1- تحت شعار العراقية على اللافتة: "الخطوط الجوية الحواقية" ← "الخطوط الجوية العراقية"، و"Iraqi Aiways" ← "Iraqi Airways".
2- جدار المكتب الداخلي: "Iraqi Aiways" ← "Iraqi Airways" (وإطار الباب يبقى أمام الكتابة).
3- لوحة الرقم اليسرى: "للجوزات السياحة" ← "للحجوزات السياحية".
الطريقة: يُمسح حبر السطر بـ inpaint، ويُرسم السطر الصحيح بخط تجوال (نص.js) بلون الحبر المقاس، بارتفاع الحبر الأصلي ومركزه.
الاستخدام: python3 تصحيح.py <الداخل> <الخارج>
"""
import sys, os, subprocess, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
tmp = os.path.join(HERE, '_tmp'); os.makedirs(tmp, exist_ok=True)

def render(txt, weight, rgb, d='rtl'):
    pth = os.path.join(tmp, f'{abs(hash(txt))}.png')
    subprocess.run(['node', os.path.join(HERE, 'نص.js'), txt, str(weight), 'rgb(%d,%d,%d)' % rgb, pth, d], check=True)
    a = cv2.imread(pth, cv2.IMREAD_UNCHANGED)
    al = a[..., 3]
    ys, xs = np.nonzero(al > 20)
    return a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]

def ink_mask(reg, kind):
    f = reg.astype(int)
    if kind == 'green':
        return (f[..., 1] - np.maximum(f[..., 0], f[..., 2])) > 30
    return f.sum(2) < 470            # dark ink (with antialiased dots)

def fix(box, kind, txt, weight, d='rtl', protect=None, wscale=1.0, hpad=0, maxw=1.04, bold=0, flat=False, erase_extra=0):
    global im
    x0, y0, x1, y1 = box
    reg = im[y0:y1, x0:x1]
    m = ink_mask(reg, kind)
    if protect is not None:
        m &= ~protect[y0:y1, x0:x1]
    ys, xs = np.nonzero(m)
    bx0, by0, bx1, by1 = xs.min(), ys.min(), xs.max(), ys.max()
    col = tuple(int(c) for c in np.median(reg[m][:, ::-1], 0))          # RGB
    if kind == 'dark':
        col = tuple(min(c, 30) for c in col)
    hole = cv2.dilate(m.astype(np.uint8), np.ones((9, 9) if flat else (7, 7), np.uint8))
    big = np.zeros(im.shape[:2], np.uint8); big[y0:y1, x0:x1] = hole
    if erase_extra:   # stray dots just below the box (e.g. the ج dot), erased but not used for sizing
        ex = im[y1:y1 + erase_extra, x0:x1]
        em = ink_mask(ex, kind)
        big[y1:y1 + erase_extra, x0:x1] |= cv2.dilate(em.astype(np.uint8), np.ones((7, 7), np.uint8))
    if protect is not None:
        big &= (~protect).astype(np.uint8)
    if flat:
        # plate/sign background is plain white: fill from nearby bright pixels only (not the shadow/outline)
        f = im.astype(np.float32)
        bright = f.sum(2) > 600
        known = (~big.astype(bool)) & bright
        k = known.astype(np.float32)
        num = cv2.GaussianBlur(f * k[..., None], (0, 0), 5); den = cv2.GaussianBlur(k, (0, 0), 5)[..., None]
        fill = num / np.maximum(den, 1e-4)
        hb = big.astype(bool)
        f[hb] = fill[hb]
        im = f.clip(0, 255).astype(np.uint8)
    else:
        im = cv2.inpaint(im, big, 5, cv2.INPAINT_TELEA)
    # new text, same ink height & centre
    t = render(txt, weight, col, d)
    th = by1 - by0 + 1 + hpad
    tw = int(round(t.shape[1] * th / t.shape[0] * wscale))
    tw = min(tw, int(round((bx1 - bx0 + 1) * maxw)))
    t = cv2.resize(t, (tw, th), interpolation=cv2.INTER_AREA)
    cx = x0 + (bx0 + bx1) / 2; cy = y0 + (by0 + by1) / 2
    px, py = int(round(cx - tw / 2)), int(round(cy - th / 2))
    al = t[..., 3].astype(np.float32) / 255
    if bold:
        al = np.maximum(al, cv2.dilate(al, np.ones((2, 2), np.uint8)) * bold)
    a = cv2.GaussianBlur(al, (0, 0), 0.45)[..., None]
    rgb = t[..., :3].astype(np.float32)
    dst = im[py:py + th, px:px + tw].astype(np.float32)
    comp = rgb * a + dst * (1 - a)
    if protect is not None:
        pr = protect[py:py + th, px:px + tw][..., None]
        comp = np.where(pr, dst, comp)
    im[py:py + th, px:px + tw] = comp.clip(0, 255).astype(np.uint8)
    print(txt, 'ink box', (x0 + bx0, y0 + by0, x0 + bx1, y0 + by1), '->', (px, py, px + tw, py + th), 'colour', col)

# 1) sign under the Iraqi Airways bird
fix((140, 445, 292, 462), 'green', 'الخطوط الجوية العراقية', 800, bold=.85, flat=True)
fix((150, 466, 285, 490), 'green', 'Iraqi Airways', 800, 'ltr', maxw=1.06, bold=.6, flat=True)
# 3) left number plate (title row only)
fix((175, 601, 330, 619), 'dark', 'للحجوزات السياحية', 800, maxw=1.0, bold=.5, flat=True, erase_extra=5)
# 2) interior wall, keep the door mullion in front
f = im.astype(int)
dark = (f.sum(2) < 200)
prot = np.zeros(im.shape[:2], bool)
prot[880:925, 553:583] = dark[880:925, 553:583] | True     # whole mullion strip
fix((530, 890, 705, 918), 'green', 'Iraqi Airways', 800, 'ltr', protect=prot, maxw=1.03, bold=.6)
cv2.imwrite(out, im, [cv2.IMWRITE_JPEG_QUALITY, 96])
