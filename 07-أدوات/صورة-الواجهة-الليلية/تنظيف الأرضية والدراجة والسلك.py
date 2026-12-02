"""الصورة الثانية للواجهة الليلية (بعد تفريغ لوحة المجاور):
1- إخفاء الدراجة أمام المدخل: يُعاد رسم إطار الباب العمودي وسكة الزجاج السفلية وحافة الرصيف
   من الأعمدة/الصفوف المجاورة، ثم يُملأ الباقي بـ inpaint (Shift-map من opencv-contrib).
2- إخفاء السلك الصاعد إلى السطح على جدار المحل المجاور يميناً (والأسلاك البيضاء المتصلة به):
   قناع تلقائي للخطوط الرفيعة المختلفة عن الجدار، مع حماية خطوط إطار الجدار الأفقية والعمودية.
3- تعديل الأرضية الخارجية: إزالة الفاصل الداكن المائل والبقع وكتلة التراب قرب المولّدة،
   وتنعيم البلاطة الإسمنتية والأسفلت (يُحذف التفاوت المتوسط ويبقى الحبيب الدقيق).
يحتاج opencv-contrib-python-headless (cv2.xphoto).
الاستخدام: python3 "تنظيف الأرضية والدراجة والسلك.py" <الداخل> <الخارج>
"""
import sys, numpy as np, cv2

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
H, W = im.shape[:2]
f = im.astype(np.float32)
rng = np.random.default_rng(3)

def poly(pts, shape=(H, W)):
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.array(pts, np.int32)], 1)
    return m.astype(bool)

def mblur(img, mask, s):
    """gaussian blur that only averages pixels inside mask"""
    m = mask.astype(np.float32)
    num = cv2.GaussianBlur(img * m[..., None], (0, 0), s)
    den = cv2.GaussianBlur(m, (0, 0), s)[..., None]
    return num / np.maximum(den, 1e-4)


def exemplar_inpaint(img, hole, half=6, src_mask=None, data_w=1.0):
    """Criminisi-style exemplar inpainting. img uint8 BGR, hole bool. Patches are searched with
    masked SSD (cv2.matchTemplate) among fully-known source patches."""
    img = img.copy(); hole = hole.copy()
    h, w = hole.shape
    ps = 2 * half + 1
    known_src = ~hole if src_mask is None else (~hole & src_mask)
    valid = cv2.erode(known_src.astype(np.uint8), np.ones((ps, ps), np.uint8), borderType=cv2.BORDER_CONSTANT, borderValue=0).astype(bool)
    C = (~hole).astype(np.float32)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    gx = cv2.Sobel(gray, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(gray, cv2.CV_32F, 0, 1, ksize=3)
    big = 1e12
    while hole.any():
        hu = hole.astype(np.uint8)
        front = (cv2.dilate(hu, np.ones((3, 3), np.uint8)) - hu).astype(bool)
        front = cv2.dilate(hu, np.ones((3, 3), np.uint8)).astype(bool) & hole
        fy, fx = np.nonzero(front)
        conf = cv2.boxFilter(C, -1, (ps, ps), normalize=True)[fy, fx]
        # data term: isophote strength from known neighbourhood
        kn = (~hole).astype(np.float32)
        gxs = cv2.boxFilter(np.abs(gx) * kn, -1, (ps, ps))[fy, fx]
        gys = cv2.boxFilter(np.abs(gy) * kn, -1, (ps, ps))[fy, fx]
        data = (np.hypot(gxs, gys) / 255.0) * data_w + 0.05
        k = int(np.argmax(conf * data))
        py, px = int(fy[k]), int(fx[k])
        y0, y1 = max(py - half, 0), min(py + half + 1, h)
        x0, x1 = max(px - half, 0), min(px + half + 1, w)
        tpl = img[y0:y1, x0:x1]
        tm = (~hole[y0:y1, x0:x1]).astype(np.uint8)
        tm3 = np.repeat(tm[..., None], 3, 2)
        res = cv2.matchTemplate(img, tpl, cv2.TM_SQDIFF, mask=tm3)
        th, tw = tpl.shape[:2]
        vmask = valid[(y0 - py + half) + half - half:, :] if False else None
        # candidate top-left (cy,cx) valid if patch centred at (cy+py-y0, cx+px-x0) is fully known
        cy0, cx0 = py - y0, px - x0
        vv = valid[cy0:cy0 + res.shape[0], cx0:cx0 + res.shape[1]]
        res = np.where(vv, res, big)
        # mild preference for nearby sources
        yy, xx = np.mgrid[0:res.shape[0], 0:res.shape[1]]
        res = res + ((yy - y0) ** 2 + (xx - x0) ** 2) * 0.02 * tm.sum()
        my, mx = np.unravel_index(int(np.argmin(res)), res.shape)
        srcp = img[my:my + th, mx:mx + tw]
        hm = hole[y0:y1, x0:x1]
        img[y0:y1, x0:x1][hm] = srcp[hm]
        C[y0:y1, x0:x1][hm] = conf[k]
        g2 = cv2.cvtColor(srcp, cv2.COLOR_BGR2GRAY).astype(np.float32)
        hole[y0:y1, x0:x1][hm] = False
    return img

# ---------------- 1) motorcycle ----------------
bike = poly([(530, 1395), (548, 1350), (577, 1350), (600, 1428), (648, 1433), (664, 1452), (650, 1470), (646, 1500),
             (650, 1530), (657, 1600), (642, 1660), (538, 1660), (533, 1600), (538, 1520), (538, 1450)])
# door mullion x 578-606 down to the rail
mul = f[1336:1349, 578:607].mean(0)
f[1349:1519, 578:607] = mul[None] + rng.normal(0, 1.2, (170, 29, 1))
# glass bottom rail y 1519-1539 and the porch base y 1597-1617: copy row profile from the right side
for y0, y1 in ((1517, 1541), (1596, 1618)):
    prof = np.median(f[y0:y1, 662:700], 1)
    f[y0:y1, 528:670] = prof[:, None] + rng.normal(0, 1.0, (y1 - y0, 142, 1))
keep = np.zeros((H, W), bool)
keep[1349:1519, 578:607] = True; keep[1517:1541, 528:670] = True; keep[1596:1618, 528:670] = True
bm = bike & ~keep
im = f.clip(0, 255).astype(np.uint8)
# glass (above the rail): smooth Telea fill, then a soft blur inside the hole (the interior is out of focus)
f = im.astype(np.float32)
zone_glass = bm.copy(); zone_glass[1517:, :] = False
zone_floor = bm.copy(); zone_floor[:1541, :] = False; zone_floor[1596:, :] = False
zone_ground = bm.copy(); zone_ground[:1618, :] = False
g0 = cv2.inpaint(im, zone_glass.astype(np.uint8), 5, cv2.INPAINT_NS).astype(np.float32)
gb = cv2.GaussianBlur(g0, (0, 0), 1.6) * .6 + g0 * .4
dist = cv2.distanceTransform(zone_glass.astype(np.uint8), cv2.DIST_L2, 3)
mz = np.clip(dist / 4.0, 0, 1)[..., None]
f = g0 * (1 - mz) + (gb + rng.normal(0, 1.4, (H, W, 1))) * mz
# glossy floor between rail and porch edge: per-row linear interpolation between the hole's edges
ys, xs = np.nonzero(zone_floor)
for y in np.unique(ys):
    row = np.nonzero(zone_floor[y])[0]
    l, r = row.min() - 1, row.max() + 1
    L = f[y, l - 3:l + 1].mean(0); R = f[y, r:r + 4].mean(0)
    t = (np.arange(l + 1, r) - l) / (r - l)
    f[y, l + 1:r] = L[None] * (1 - t[:, None]) + R[None] * t[:, None]
fl = cv2.GaussianBlur(f, (0, 0), 1.5)
mz = zone_floor.astype(np.float32)[..., None]
f = f * (1 - mz) + (fl + rng.normal(0, 1.2, (H, W, 1))) * mz
im = f.clip(0, 255).astype(np.uint8)
# concrete in front of the porch: smooth fill + the apron's grain (the ground pass below evens it out)
gz = cv2.inpaint(im, zone_ground.astype(np.uint8), 7, cv2.INPAINT_TELEA).astype(np.float32)
gz = cv2.GaussianBlur(gz, (0, 0), 2) + rng.normal(0, 2.2, (H, W, 1))
mz = cv2.GaussianBlur(zone_ground.astype(np.float32), (0, 0), 2)[..., None]
im = (im.astype(np.float32) * (1 - mz) + gz * mz).clip(0, 255).astype(np.uint8)
f = im.astype(np.float32)

# ---------------- 2) cable rising to the roof (right neighbour wall) ----------------
rx0, ry0, rx1, ry1 = 1158, 782, W, 1128
reg = f[ry0:ry1, rx0:rx1]
lum = reg.mean(2)
med = cv2.medianBlur(lum.clip(0, 255).astype(np.uint8), 21).astype(np.float32)
d = lum - med
line = (np.abs(d) > 9)
# protect the wall frame (long horizontal / vertical structures)
lu8 = line.astype(np.uint8)
hor = cv2.morphologyEx(lu8, cv2.MORPH_OPEN, np.ones((1, 41), np.uint8))
ver = cv2.morphologyEx(lu8, cv2.MORPH_OPEN, np.ones((41, 1), np.uint8))
frame = cv2.dilate(hor | ver, np.ones((3, 3), np.uint8)).astype(bool)
yy, xx = np.mgrid[ry0:ry1, rx0:rx1]
excl = ((xx < 1248) & (yy > 1098)) | ((xx > 1292) & (xx < 1330) & (yy > 1084))   # awning tip, pole top
cab = line & ~frame & ~excl
cab = cv2.morphologyEx(cab.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(cab)
keepc = np.zeros_like(cab)
for i in range(1, n):
    if st[i, cv2.CC_STAT_AREA] >= 40:
        keepc[lab == i] = 1
cab = cv2.dilate(keepc, np.ones((5, 5), np.uint8))
pad = 10
big = f[ry0 - pad:ry1, rx0 - pad:rx1].clip(0, 255).astype(np.uint8)
mk = np.zeros(big.shape[:2], np.uint8); mk[pad:, pad:] = cab
big = cv2.inpaint(big, mk, 7, cv2.INPAINT_TELEA)
f[ry0 - pad:ry1, rx0 - pad:rx1] = big.astype(np.float32)
CAB_MASK = (rx0, ry0, cab)

# ---------------- 3) outside ground ----------------
apron = poly([(300, 1656), (500, 1648), (520, 1619), (1236, 1624), (1246, 1695), (1350, 1706), (W, 1720),
              (W, 1838), (1000, 1826), (240, 1808), (100, 1786), (190, 1700), (248, 1652)])
asph = poly([(0, 1655), (240, 1655), (100, 1786), (240, 1814), (W, 1846), (W, H), (0, H)])
lump = poly([(1225, 1760), (1255, 1745), (1275, 1720), (1320, 1712), (1352, 1724), (1420, 1743), (W, 1750), (W, 1767), (1300, 1770)])
lum = f.mean(2)
# dark joint & stains on the apron
base = mblur(f, apron, 40).mean(2)
dark = apron & (lum < base - 13)
dark = cv2.morphologyEx(dark.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
dark = cv2.dilate(dark, np.ones((7, 7), np.uint8)).astype(bool) & apron
hole = (dark | lump).astype(np.uint8)
g = cv2.inpaint(f.clip(0, 255).astype(np.uint8), hole, 9, cv2.INPAINT_TELEA).astype(np.float32)
# re-texture the filled area with the apron's own fine grain
grain_src = f - cv2.GaussianBlur(f, (0, 0), 2)
fine = rng.normal(0, 1, (H, W)).astype(np.float32)
fine = cv2.GaussianBlur(fine, (0, 0), .7)[..., None] * float(np.std(grain_src[apron & ~hole.astype(bool)])) * .9
hb = cv2.GaussianBlur(hole.astype(np.float32), (0, 0), 2)[..., None]
g = g * (1 - hb) + (cv2.GaussianBlur(g, (0, 0), 3) + fine) * hb

def flatten(img, mask, s_mid, s_low, k):
    """reduce medium-scale blotches (stains, patches) by k, keep fine grain and overall light"""
    mid = mblur(img, mask, s_mid); low = mblur(img, mask, s_low)
    return img - k * (mid - low)

for mask, sm, sl, k in ((apron, 10, 60, .65), (asph, 8, 45, .6)):
    nf = flatten(g, mask, sm, sl, k)
    a = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.6)[..., None]
    g = nf * a + g * (1 - a)

cv2.imwrite(out, g.clip(0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 95])
print('saved', out)
