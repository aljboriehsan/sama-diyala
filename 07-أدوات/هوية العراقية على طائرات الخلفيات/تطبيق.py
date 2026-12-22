# Paints Iraqi Airways identity on the toy planes of generated blank backgrounds:
# white bird on the green tail, green "Iraqi Airways" above the windows, green cheatline below them.
# usage: python3 تطبيق.py <key> <in.png> <out.png>   (key: globe | runway)
import sys, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D=__file__.rsplit('/',1)[0]+'/'
BIRD=Image.open(D+'../../06-مصادر-الشعار/العراقية/طائر العراقية - أبيض.png').convert('RGBA')
FONT='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
GREEN=np.array([18,90,40],float)

P={
 # win0/win1: two points on the window line; text: (t along line 0..1, offset px above, cap px)
 # line: (t0,t1, offset px below); tail: (cx,cy,width,angle,bbox)
 'globe':dict(win0=(640,544),win1=(716,522),text=(0.36,8.5,6.0),line=[(0.12,1.30,6.5)],
              tail=(447,553,30,-8,(405,510,505,600))),
 'runway':dict(win0=(906.7,534),win1=(998,471.7),text=(0.47,9.0,7.6),line=[(0.38,1.05,8.0)],
              tail=(848,514,26,-12,(820,465,885,570))),
}

def fus_mask(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; mx=a.max(-1); mn=a.min(-1)
    return ((mx>150)&((mx-mn)<60)).astype(float)

def paint(a, alpha, color, shade=True):
    lum=a.mean(-1,keepdims=True)
    ref=np.percentile(lum[alpha>0.3],80) if (alpha>0.3).any() else 200
    c=color*(np.clip(lum/ref,0.55,1.15) if shade else 1)
    al=alpha[...,None]
    return a*(1-al)+c*al

def main(key,src,out):
    p=P[key]; im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float); H,W=a.shape[:2]
    (x0,y0),(x1,y1)=p['win0'],p['win1']; dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    up=(uy,-ux) if uy<0 else (-uy,ux)   # normal pointing up on screen
    if up[1]>0: up=(-up[0],-up[1])
    ang=math.degrees(math.atan2(-dy,dx))
    fm=fus_mask(a)
    fmi=Image.fromarray((fm*255).astype('uint8')).filter(ImageFilter.MinFilter(3))
    fm=np.asarray(fmi).astype(float)/255
    # cheatline
    lay=Image.new('L',(W,H),0); d=ImageDraw.Draw(lay)
    for t0,t1,off in p['line']:
        S=4; big=Image.new('L',(W*S,H*S),0); bd=ImageDraw.Draw(big)
        pa=(x0+ux*L*t0-up[0]*off, y0+uy*L*t0-up[1]*off); pb=(x0+ux*L*t1-up[0]*off, y0+uy*L*t1-up[1]*off)
        bd.line([(pa[0]*S,pa[1]*S),(pb[0]*S,pb[1]*S)],fill=255,width=int(2.4*S))
        lay=Image.fromarray(np.maximum(np.asarray(lay),np.asarray(big.resize((W,H),Image.LANCZOS))))
    al=np.asarray(lay).astype(float)/255*fm*0.95
    a=paint(a,al,GREEN)
    # text
    t,off,cap=p['text']; S=8
    f=ImageFont.truetype(FONT,int(cap*S/0.73)); txt='Iraqi Airways'
    bb=f.getbbox(txt); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    ti=Image.new('L',(tw+40*S//4,th+40*S//4),0); ImageDraw.Draw(ti).text((20*S//4-bb[0],20*S//4-bb[1]),txt,font=f,fill=255)
    ti=ti.transform(ti.size,Image.AFFINE,(1,0.18,-0.18*ti.height/2,0,1,0),Image.BICUBIC)
    ti=ti.resize((max(1,ti.width//S),max(1,ti.height//S)),Image.LANCZOS).rotate(ang,Image.BICUBIC,expand=True)
    cx=x0+ux*L*t+up[0]*off; cy=y0+uy*L*t+up[1]*off
    lay=Image.new('L',(W,H),0); lay.paste(ti,(round(cx-ti.width/2),round(cy-ti.height/2)))
    al=np.asarray(lay).astype(float)/255*fm
    a=paint(a,al,GREEN*0.85)
    # tail bird
    bx,by,bw,bang,(X0,Y0,X1,Y1)=p['tail']
    sub=a[Y0:Y1,X0:X1]; r,g,b=sub[...,0],sub[...,1],sub[...,2]
    tm=((g>r+12)&(g>b)).astype('uint8')*255
    tmi=Image.fromarray(tm).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.6))
    tmask=np.zeros((H,W)); tmask[Y0:Y1,X0:X1]=np.asarray(tmi)/255
    bi=BIRD.resize((bw,round(BIRD.height*bw/BIRD.width)),Image.LANCZOS).rotate(bang,Image.BICUBIC,expand=True)
    lay=Image.new('L',(W,H),0); lay.paste(bi.getchannel('A'),(round(bx-bi.width/2),round(by-bi.height/2)))
    al=np.asarray(lay).astype(float)/255*tmask*0.95
    lum=a.mean(-1,keepdims=True); wc=np.clip(150+lum*1.6,0,245)
    a=a*(1-al[...,None])+np.repeat(wc,3,-1)*al[...,None]
    Image.fromarray(np.clip(a,0,255).astype('uint8')).save(out)
main(*sys.argv[1:4])
