# r29: the Amatly page of the armchair, like the real page of the app: photo, title, price, button, text. 886x1920
import sys; sys.path[:0]=['/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from ui28 import stamp,base,rounded,BG,TEAL,GREY,LINE,TILE,GOLD,RED,XB,BD,SB,MD,RG,F
A,H=886,1920; R='/home/claude/r29/'
def cross(d,x,y,r=17,w=5): d.line((x-r,y-r,x+r,y+r),fill='white',width=w); d.line((x-r,y+r,x+r,y-r),fill='white',width=w)
PH=800; PY=214
@lru_cache(None)
def sheet():
    im,d=base('12:40'); m=cv2.cvtColor(cv2.imread(R+'src/u29_ph.jpg'),cv2.COLOR_BGR2RGB); w=1440; h=int(w*PH/A); x0,y0=72,1120; im.paste(Image.fromarray(cv2.resize(m[y0:y0+h,x0:x0+w],(A,PH),interpolation=cv2.INTER_AREA)),(0,PY))
    cross(d,58,158); d.ellipse((690,136,726,172),outline='white',width=6); d.line((721,167,738,184),fill='white',width=6)
    for x in (796,818,840): d.ellipse((x-6,152,x+6,164),fill='white')
    y=PY+PH; d.text((32,y+112),'Kreslo',font=F(XB,112),fill='white',anchor='ls'); d.text((32,y+232),'1000 TMT',font=F(XB,104),fill=GOLD,anchor='ls'); d.text((854,y+232),'1 minut öň',font=F(RG,40),fill=GREY,anchor='rs')
    d.rounded_rectangle((32,y+272,854,y+390),24,fill=TEAL); d.text((A//2,y+351),'Satyja ýaz',font=F(BD,58),fill='white',anchor='ms')
    d.text((32,y+474),'Düşündiriş',font=F(BD,50),fill=GREY,anchor='ls'); d.text((32,y+580),'Az ulanylan.',font=F(XB,92),fill='white',anchor='ls'); d.text((32,y+690),'Köp gezen.',font=F(XB,92),fill='white',anchor='ls')
    d.line((0,y+740,A,y+740),fill=LINE,width=2); d.text((32,y+808),'Aşgabat',font=F(RG,50),fill=GREY,anchor='ls'); d.rounded_rectangle((A//2-150,1884,A//2+150,1894),5,fill='white'); return np.array(im)
def page(a=-1):                    # a: age of the stamp in frames, negative = not yet
    im=np.zeros((H,1080,3),np.uint8); im[:,:A]=sheet()
    if a>=0: k=E.spring(a/24.,5.2,.62); s=2.1-1.1*min(1.06,k) if a<6 else 1.; E.draw(im,stamp('SATYLDY',118,-11),A/2,PY+PH*.50,s=max(.97,s),op=min(1,(a+1)/2.))
    return np.ascontiguousarray(im[:,:A])
if __name__=='__main__':
    o=[page(-1),page(1),page(20)]; cv2.imwrite(R+'chk/screens.jpg',cv2.cvtColor(np.hstack([cv2.resize(x,(443,960),interpolation=cv2.INTER_AREA) for x in o]),cv2.COLOR_RGB2BGR),[1,90])
