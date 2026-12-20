# Builds the 2160x2700 photo bases (2x of the 1080x1350 post): photo scaled to full width,
# pushed down so the landmark starts under the price area, and the sky extended upward.
import numpy as np
from PIL import Image, ImageFilter
SRC='../../08-الصور/وجهات/'
W=2160
rng=np.random.default_rng(7)

def blur(arr, r):
    return np.asarray(Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)

def build(src, shift, out, mirror, deepen, H=2700):
    im=Image.open(SRC+src).convert('RGB')
    im=im.resize((W, round(im.height*W/im.width)), Image.LANCZOS)
    a=np.asarray(im).astype(np.float32)
    canvas=np.zeros((H,W,3),np.float32)
    h=min(a.shape[0], H-shift)
    canvas[shift:shift+h]=a[:h]
    k=np.linspace(1,0,shift)[:,None,None]                 # 1 at the very top, 0 at the seam
    # per-column colour of the photo's top edge, smoothed sideways → continuous at the seam
    edge=blur(a[:24],2).mean(axis=0)                       # (W,3)
    edge=np.asarray(Image.fromarray(np.clip(edge[None],0,255).astype(np.uint8)).resize((W,1)).filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[0]
    flat=edge.mean(axis=0)*deepen
    smooth=edge[None]*(1-k**.8)+flat[None,None]*(k**.8)    # column colour fading to a flat deeper tone
    if mirror:
        m=np.flipud(a[:shift])
        near=blur(m,1.5); far=blur(m,28)
        mm=near*(1-k)+far*k
        w=np.clip(1-k*1.15,0,1)                            # real texture near the seam, smooth higher up
        fill=mm*w+smooth*(1-w)
    else:
        fill=smooth
    fill=fill+rng.normal(0,1.6,fill.shape)                 # match the photo grain
    canvas[:shift]=fill
    end=shift+h
    if end<H:                                              # photo too short: mirror its bottom rows downward
        canvas[end:H]=np.flipud(a[a.shape[0]-(H-end):])
    n=70                                                   # cross-fade the first photo rows into the fill's last row
    t=np.linspace(0,1,n)[:,None,None]
    canvas[shift:shift+n]=canvas[shift:shift+n]*t+fill[-1][None]*(1-t)
    Image.fromarray(np.clip(canvas,0,255).astype(np.uint8)).save(out, quality=94)
    print(out)

build('بكين - سور الصين العظيم (أرسلها إحسان).jpg', 330, 'أساس - بكين.jpg', mirror=False, deepen=0.97)
build('غوانزو - برج كانتون (أرسلها إحسان).jpg', 760, 'أساس - غوانزو.jpg', mirror=True, deepen=0.80)

# stories (1080x1920 → 2160x3840)
build('بكين - سور الصين العظيم (أرسلها إحسان).jpg', 780, 'أساس - بكين - ستوري.jpg', mirror=False, deepen=0.97, H=3840)
build('غوانزو - برج كانتون (أرسلها إحسان).jpg', 1200, 'أساس - غوانزو - ستوري.jpg', mirror=True, deepen=0.80, H=3840)
