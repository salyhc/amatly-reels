# r28: the Amatly screens: the goose sells everything the young man wears; the last ad is made live: photo, price, sold. 886x1920
import sys; sys.path[:0]=['/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
F=lambda n,s:ImageFont.truetype(E.FD+n+'.otf',int(s)); XB,BD,SB,MD,RG='InterDisplay-ExtraBold','InterDisplay-Bold','InterDisplay-SemiBold','Inter-Medium','Inter-Regular'
BG=(23,26,34); TEAL=(3,113,138); GREY=(150,156,170); LINE=(48,52,63); TILE=(37,41,51); WHITE=(255,255,255); GOLD=(255,208,92); RED=(235,52,60)
A,H=886,1920; R='/home/claude/r28/'
@lru_cache(None)
def src(n): return cv2.cvtColor(cv2.imread(R+f'src/u_{n}.jpg'),cv2.COLOR_BGR2RGB)
def crop(n,x0,y0,w,h,W,HH): m=src(n)[int(y0):int(y0+h),int(x0):int(x0+w)]; return Image.fromarray(cv2.resize(m,(int(W),int(HH)),interpolation=cv2.INTER_AREA if W<w else cv2.INTER_CUBIC))
def rounded(im,r):
    k=3; m=Image.new('L',(im.width*k,im.height*k),0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width*k-1,im.height*k-1),r*k,fill=255); return m.resize(im.size,Image.LANCZOS)
_pg=Image.fromarray(cv2.cvtColor(cv2.imread('/home/claude/r8/src/page.png'),cv2.COLOR_BGR2RGB))
def base(tm): im=Image.new('RGB',(A,H),BG); im.paste(_pg.crop((676,20,862,90)),(676,20)); d=ImageDraw.Draw(im); d.text((100,64),tm,font=F(SB,40),fill='white',anchor='ms'); return im,d
ADS=[('Köwüş','80 TMT','Suwda barlandy',('ph_shoes',80,880,1300,1300)),
     ('Kurtka','150 TMT','Aşgabat',('ph_jacket',130,420,1380,1380)),
     ('Sagat','100 TMT','Aşgabat',('ph_watch',390,1010,900,900)),
     ('Äýnek','40 TMT','Aşgabat',('ph_glasses',60,760,1416,1416)),
     ('Rýukzak','60 TMT','Aşgabat',('ph_bag',290,560,1230,1230))]
Y0,RH=356,274
@lru_cache(None)
def shop():                       # the seller's page: the goose and its five ads
    im,d=base('18:20'); d.line((70,150,46,174),fill='white',width=7); d.line((46,174,70,198),fill='white',width=7); d.line((46,174,98,174),fill='white',width=7)
    q=168; a=avatar(q); k=Image.new('L',(q*3,q*3),0); ImageDraw.Draw(k).ellipse((0,0,q*3-1,q*3-1),fill=255); im.paste(a,(128,142),k.resize((q,q),Image.LANCZOS)); d.ellipse((126,140,126+q+3,140+q+3),outline=GOLD,width=5)
    d.text((326,222),'Gaz',font=F(XB,82),fill='white',anchor='ls'); d.text((328,286),'5 bildiriş',font=F(SB,48),fill=GREY,anchor='ls')
    for j,(t,p,s,c) in enumerate(ADS):
        y=Y0+j*RH; d.line((30,y-10,A-30,y-10),fill=LINE,width=2); g=crop(*c,RH-26,RH-26); im.paste(g,(30,y+2),rounded(g,26)); x=30+RH-26+34
        d.text((x,y+74),t,font=F(BD,68),fill='white',anchor='ls'); d.text((x,y+156),p,font=F(XB,72),fill=GOLD,anchor='ls'); d.text((x,y+220),s,font=F(BD if j==0 else RG,46 if j==0 else 42),fill=(120,216,236) if j==0 else GREY,anchor='ls')
    d.rounded_rectangle((A//2-150,1884,A//2+150,1894),5,fill='white'); return np.array(im)
def avatar(q): return crop('splash',AV[0],AV[1],AV[2],AV[2],q,q)
AV=(372,292,830)
@lru_cache(None)
def stamp(tx,size,ang,col=RED,ss=1.5):     # a rubber stamp, a little worn
    s=size*ss; f=F(XB,round(s)); w=int(f.getlength(tx)+1.1*s); h=int(1.5*s); pad=int(.5*s); im=Image.new('L',(w+2*pad,h+2*pad),0); d=ImageDraw.Draw(im); d.rounded_rectangle((pad,pad,pad+w,pad+h),int(.24*s),outline=255,width=int(.105*s)); d.text((pad+w/2,pad+h*.5+.36*s),tx,font=f,fill=255,anchor='ms'); a=np.array(im).astype(np.float32)
    n=np.random.default_rng(3).normal(size=(a.shape[0]//2+1,a.shape[1]//2+1)).astype(np.float32); n=cv2.resize(cv2.GaussianBlur(n,(0,0),1.6),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR); n/=n.std(); a*=np.clip(1.12-.34*np.clip(n-1.15,0,1.2),0,1)
    back=Image.new('L',im.size,0); ImageDraw.Draw(back).rounded_rectangle((pad-int(.10*s),pad-int(.10*s),pad+w+int(.10*s),pad+h+int(.10*s)),int(.30*s),fill=255); b=np.array(back).astype(np.float32)/255.
    al=np.clip(a/255.,0,1); wht=b*.90; A_=al+wht*(1-al); rgb=(np.float32(col)*al[...,None]+np.float32((255,250,246))*(wht*(1-al))[...,None])/np.maximum(A_,1e-4)[...,None]
    o=Image.fromarray(np.dstack([np.clip(rgb,0,255),A_*255]).astype(np.uint8),'RGBA').rotate(ang,Image.BICUBIC,expand=True); return E.Spr(np.array(o),ss)
def page(st):                     # st: age in frames of each of the five stamps (negative = not yet)
    im=np.zeros((H,1080,3),np.uint8); im[:,:A]=shop()                 # the sprites are made for a picture 1080 wide
    for j,a in enumerate(st):
        if a<0: continue
        k=E.spring(a/24.,5.2,.62); s=1.9-.9*min(1.08,k) if a<5 else 1.; x,y=(722,Y0+j*RH+72); E.draw(im,stamp('SATYLDY',53,(8,-7,6,-8,7)[j]),x,y,s=max(.97,s),op=min(1,(a+1)/2.))
    return np.ascontiguousarray(im[:,:A])
if __name__=='__main__':
    a=crop('splash',0,0,1536,2752,430,770); o=[page([-1]*5),page([9,5,2,0,-1]),page([30]*5)]; S=np.hstack([cv2.resize(x,(665,1440),interpolation=cv2.INTER_AREA) for x in o]); cv2.imwrite(R+'chk/shop.jpg',cv2.cvtColor(S,cv2.COLOR_RGB2BGR),[1,92]); a.save(R+'chk/splash_small.jpg')
