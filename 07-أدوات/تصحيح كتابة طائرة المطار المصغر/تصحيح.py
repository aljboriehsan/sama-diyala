# Fix "Iraqi Always" on the toy plane (ChatGPT image) -> "Iraqi Airways" in the same bold style, fitted to the old lettering.
# python3 تصحيح.py <in> <out>
import sys, os, numpy as np, cv2
from PIL import Image
R0=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../')
inp,out=sys.argv[1],sys.argv[2]
t=np.asarray(Image.open(inp).convert('RGB')).astype(np.uint8).copy()
x0,y0,x1,y1=760,572,890,648
reg=t[y0:y1,x0:x1].astype(np.float32); R,G,B=reg[...,0],reg[...,1],reg[...,2]
fus=cv2.morphologyEx((reg.mean(2)>165).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15),np.uint8))
gm=(((G-R)>22)&(reg.mean(2)<175)&(fus>0)).astype(np.uint8)
n,lab,st,cen=cv2.connectedComponentsWithStats(gm)
keep=np.zeros_like(gm)
for i in range(1,n):
    x,y,w,h,a=st[i]
    if a>=6 and x>2 and y>2 and x+w<reg.shape[1]-2 and y+h<reg.shape[0]-2 and 8<cen[i][1]<66: keep[lab==i]=1
tcol=reg[keep>0].mean(0)*0.8
ty,tx=np.nonzero(keep); tpts=np.stack([tx,ty],1).astype(np.float32)
# erase old lettering
soft=(((G-R)>10)&(reg.mean(2)<215)&(fus>0)).astype(np.uint8)
zone=cv2.dilate(keep,np.ones((3,3),np.uint8),iterations=3)
er=cv2.dilate(((soft&zone)|keep).astype(np.uint8),np.ones((3,3),np.uint8),iterations=1)
full=np.zeros(t.shape[:2],np.uint8); full[y0:y1,x0:x1]=er*255
t=cv2.inpaint(t,full,4,cv2.INPAINT_TELEA)
# new lettering: "Iraqi Airways" in a bold sans (same look as the generated one), fitted to the old text's axis, length and height
from PIL import ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',200)
im=Image.new('L',(2000,400),0); ImageDraw.Draw(im).text((40,60),'Iraqi Airways',font=F,fill=255)
sh=np.float32([[1,-0.10,30],[0,1,0]]); sg=cv2.warpAffine(np.asarray(im),sh,(2000,400)).astype(np.float32)/255
sy,sx=np.nonzero(sg>0.5); spts=np.stack([sx,sy],1).astype(np.float32)
def frame(p):
    m=p.mean(0); u,sv,vt=np.linalg.svd(p-m,full_matrices=False); d=vt[0]
    if d[0]<0: d=-d
    n=np.array([-d[1],d[0]]); pr=(p-m)@d; pp=(p-m)@n
    return m,d,n,pr.min(),pr.max(),np.percentile(pp,1),np.percentile(pp,99)
sm,sd,sn,sa0,sa1,sp0,sp1=frame(spts); tm,td,tn,ta0,ta1,tp0,tp1=frame(tpts)
# map source frame -> target frame
ks=(ta1-ta0)/(sa1-sa0); kn=(tp1-tp0)/(sp1-sp0)
A=np.stack([td*ks,tn*kn],1)@np.stack([sd,sn],0)        # 2x2
sc=sm+sd*(sa0+sa1)/2+sn*(sp0+sp1)/2; tc=tm+td*(ta0+ta1)/2+tn*(tp0+tp1)/2
up=4; M=np.zeros((2,3),np.float32); M[:,:2]=A*up; M[:,2]=(tc-A@sc)*up
a=cv2.warpAffine((sg*255).astype(np.uint8),M,(reg.shape[1]*up,reg.shape[0]*up),flags=cv2.INTER_AREA)
a=cv2.resize(a,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
a=np.clip(a*1.15,0,1)
k=ks; ang=0; tl=ta1-ta0; sl=sa1-sa0
r=t[y0:y1,x0:x1].astype(np.float32)
r=r*(1-a[...,None])+tcol*a[...,None]
t[y0:y1,x0:x1]=r.clip(0,255).astype(np.uint8)
Image.fromarray(t).save(out)
print('fit',round(ks,4),round(kn,4))
