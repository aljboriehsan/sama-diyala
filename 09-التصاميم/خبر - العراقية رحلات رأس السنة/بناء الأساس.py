# 1080x1350 base: real Iraqi Airways 777 photo scaled to width W, sky extended above/below by mirrored rows.
from PIL import Image, ImageFilter
import os
D=os.path.dirname(os.path.abspath(__file__))
W,X,Y=1180,-70,30
im=Image.open(os.path.join(D,'../../08-الصور/طائرة العراقية (الأصل).jpg')).convert('RGB')
im=im.resize((W,round(im.height*W/im.width)),Image.LANCZOS)
c=Image.new('RGB',(1080,1350))
c.paste(im,(X,Y))
top=im.crop((0,0,im.width,Y)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3)); c.paste(top,(X,0))
b=Y+im.height; h=1350-b
if h>0:
    bot=im.crop((0,im.height-h,im.width,im.height)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(6)); c.paste(bot,(X,b))
c.save(os.path.join(D,'أساس.jpg'),quality=94); print(im.size,b)
