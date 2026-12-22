# Bases 2160x2700 from the generated images (cover). The window one is scaled down and shifted
# so the header fits above the window; its plain mint background is extended from a blurred copy.
import os
from PIL import Image, ImageFilter, ImageDraw
D=os.path.dirname(os.path.abspath(__file__)); SRC=os.path.join(D,'../../08-الصور/صور ChatGPT للمكاتب/')
W,H=2160,2700
def cover(name,out):
    f=SRC+name+('.png' if 'مصححة' in name else ' (مولّدة، أرسلها إحسان).png')
    im=Image.open(f).convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; im.crop((x,y,x+W,y+H)).save(os.path.join(D,'عناصر',out),quality=94)
for n,o in [('ألعاب نارية والطائرة','1.jpg'),('التذكرة البيضاء','2.jpg'),('المطار المصغر 2 - بطائرة العراقية (مصححة الكتابة)','4.jpg'),('الطائرة في السماء الزرقاء','5.jpg')]: cover(n,o)
LIB=os.path.join(D,'../../08-الصور/خلفيات فارغة/')
def cover_lib(name,out):
    im=Image.open(LIB+name).convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-W)//2; y=(im.height-H)//2; im.crop((x,y,x+W,y+H)).save(os.path.join(D,'عناصر',out),quality=94)
cover_lib('07ب - كرة ثلج بمطار مصغر بطائرة العراقية (مولّدة، الهوية مضافة).png','6.jpg')
cover_lib('08ب - تذكرة مدرج بطائرة العراقية (مولّدة، الهوية مضافة).png','7.jpg')
# window: scale 0.82 of full width, left 80, top 190 (in 1080 units)
im=Image.open(SRC+'النافذة والطائرة (مولّدة، أرسلها إحسان).png').convert('RGB')
import numpy as np
a=np.asarray(im).astype(np.float32)
edge=np.concatenate([a[:,:30],a[:,-30:]],1).mean(1)          # per-row colour of the side margins
edge=np.array([np.convolve(edge[:,c],np.ones(61)/61,mode='same') for c in range(3)]).T
edge[:30]=edge[30]; edge[-30:]=edge[-31]
rows=np.interp(np.linspace(0,1,H),np.linspace(0,1,len(edge)),np.arange(len(edge)))
col=np.stack([np.interp(rows,np.arange(len(edge)),edge[:,c]) for c in range(3)],1)
can=Image.fromarray(np.repeat(col[:,None,:],W,1).clip(0,255).astype(np.uint8))
sw=round(W*0.82); sh=round(im.height*sw/im.width); fg=im.resize((sw,sh),Image.LANCZOS)
mask=Image.new('L',(sw,sh),0); ImageDraw.Draw(mask).rectangle((90,90,sw-90,sh-90),fill=255); mask=mask.filter(ImageFilter.GaussianBlur(45))
can.paste(fg,(160,380),mask); can.save(os.path.join(D,'عناصر','3.jpg'),quality=94)
print('ok')
