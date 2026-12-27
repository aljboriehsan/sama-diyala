# Photo bases 2160x2700 for the destination savings cards (27 Dec 2026, Ihsan).
# Photo scaled to full width (or a given width, cropped from the centre + dx), moved by y (negative = crop top),
# sky extended above when y>0, bottom mirrored when the photo is short.
import sys, numpy as np
from PIL import Image, ImageFilter
SRC='../../08-الصور/وجهات/'
W,H=2160,2700
rng=np.random.default_rng(7)
def blur(a,r): return np.asarray(Image.fromarray(np.clip(a,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)

def build(src,out,y,sw=W,dx=0,mirror=True,deepen=.95):
    im=Image.open(SRC+src).convert('RGB')
    im=im.resize((sw,round(im.height*sw/im.width)),Image.LANCZOS)
    x0=(sw-W)//2+dx; a=np.asarray(im).astype(np.float32)[:,x0:x0+W]
    if y<0: a=a[-y:]; y=0
    c=np.zeros((H,W,3),np.float32); h=min(a.shape[0],H-y); c[y:y+h]=a[:h]
    if y>0:
        k=np.linspace(1,0,y)[:,None,None]
        edge=blur(a[:24],2).mean(axis=0)
        edge=np.asarray(Image.fromarray(np.clip(edge[None],0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30))).astype(np.float32)[0]
        smooth=edge[None]*(1-k**.8)+(edge.mean(axis=0)*deepen)[None,None]*(k**.8)
        if mirror:
            rep=np.flipud(a[:min(y,a.shape[0])])
            while rep.shape[0]<y: rep=np.concatenate([rep,np.flipud(rep)])[:y]
            mm=blur(rep,1.5)*(1-k)+blur(rep,28)*k; w=np.clip(1-k*1.15,0,1)
            fill=mm*w+smooth*(1-w)
        else: fill=smooth
        fill=fill+rng.normal(0,1.6,fill.shape); c[:y]=fill
        n=min(70,h); t=np.linspace(0,1,n)[:,None,None]; c[y:y+n]=c[y:y+n]*t+fill[-1][None]*(1-t)
    e=y+h
    if e<H: c[e:H]=np.flipud(a[a.shape[0]-(H-e):])
    Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(out,quality=94); print(out)

R='صور الريل (أرسلها إحسان)/'
J=dict(
 istanbul=lambda:build(R+'إسطنبول - برج غلطة من البحر.jpg','أساس - إسطنبول.jpg',60),
 saw=lambda:build('إسطنبول - البوسفور (الأصل).jpg','أساس - إسطنبول صبيحة.jpg',-480),
 ankara=lambda:build(R+'أنقرة - ضريح أتاتورك.jpg','أساس - أنقرة.jpg',-100),
 beirut=lambda:build('بيروت - صخرة الروشة (طبيعية بأفق مستوٍ).jpg','أساس - بيروت.jpg',500),
 amman=lambda:build(R+'عمّان - المدينة والعلم.jpg','أساس - عمّان.jpg',100),
 cairo=lambda:build('مصر - القاهرة والنيل عند الغروب (أرسلها إحسان).jpg','أساس - القاهرة.jpg',0),
 muscat=lambda:build('ويكيميديا (للريل)/مسقط - مظلة كورنيش مطرح.jpg','أساس - مسقط.jpg',1100,mirror=False,deepen=1.0),
)
for k in (sys.argv[1:] or J): J[k]()
