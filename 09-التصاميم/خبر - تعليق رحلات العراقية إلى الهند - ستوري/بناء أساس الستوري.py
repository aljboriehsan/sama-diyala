# 1080x1920 story base: real Iraqi Airways 777 photo scaled to width W at (X,Y); sky above/below filled by repeated mirroring.
from PIL import Image, ImageFilter
import os
D=os.path.dirname(os.path.abspath(__file__))
W,X,Y=1300,-120,330
im=Image.open(os.path.join(D,'../../08-الصور/طائرة العراقية (الأصل).jpg')).convert('RGB')
im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
H=1920; c=Image.new('RGB',(1080,H))
def strip(rows,flip=True):
    s=im.crop((0,0,W,rows)) if flip else im.crop((0,im.height-rows,W,im.height))
    return s.transpose(Image.FLIP_TOP_BOTTOM)
# above: mirror top band repeatedly
band=min(Y,150); y=Y; t=im.crop((0,0,W,band)); flip=True
while y>0:
    piece=(t.transpose(Image.FLIP_TOP_BOTTOM) if flip else t).filter(ImageFilter.GaussianBlur(4))
    y-=band; c.paste(piece,(X,y)); flip=not flip
c.paste(im,(X,Y))
b=Y+im.height; band=min(300,im.height//3); bt=im.crop((0,im.height-band,W,im.height)); y=b; flip=True
while y<H:
    piece=(bt.transpose(Image.FLIP_TOP_BOTTOM) if flip else bt).filter(ImageFilter.GaussianBlur(7))
    c.paste(piece,(X,y)); y+=band; flip=not flip
c.save(os.path.join(D,'أساس الستوري.jpg'),quality=94); print(im.size,b)
