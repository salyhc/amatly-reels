# r26: the Amatly screen in this film: Father Frost's own listing, eight reindeer, then sold. 886x1920
import sys; sys.path[:0]=['/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
F=lambda n,s:ImageFont.truetype(E.FD+n+'.otf',int(s)); XB,BD,SB,MD,RG='InterDisplay-ExtraBold','InterDisplay-Bold','InterDisplay-SemiBold','Inter-Medium','Inter-Regular'
BG=(23,26,34); TEAL=(3,113,138); GREY=(150,156,170); LINE=(48,52,63); TILE=(37,41,51); WHITE=(255,255,255); GOLD=(255,208,92)
A,H=886,1920; R='/home/claude/r26/'
_m=cv2.imread(R+'src/listing_2x.png'); MODEL=cv2.cvtColor(_m if _m is not None else np.full((2560,1440,3),(120,130,150),np.uint8),cv2.COLOR_BGR2RGB)          # 1440x2560: the eight reindeer
PH=(0,868,1440,816); SQ=(430,1010,640)                                                      # the part of the photo in the page, and the small square
def crop(x0,y0,w,h,W,HH): return Image.fromarray(cv2.resize(MODEL[y0:y0+h,x0:x0+w],(W,HH),interpolation=cv2.INTER_CUBIC if W>w else cv2.INTER_AREA))
def rmask(w,h,r): m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255); return m.resize((w,h),Image.LANCZOS)
_pg=Image.fromarray(cv2.cvtColor(cv2.imread('/home/claude/r8/src/page.png'),cv2.COLOR_BGR2RGB))
def base(tm='18:42'):
    im=Image.new('RGB',(A,H),BG); im.paste(_pg.crop((676,20,862,90)),(676,20)); d=ImageDraw.Draw(im); d.text((100,64),tm,font=F(SB,40),fill='white',anchor='ms'); return im,d
def cross(d,x,y,r=17,w=5): d.line((x-r,y-r,x+r,y+r),fill='white',width=w); d.line((x-r,y+r,x+r,y-r),fill='white',width=w)
def chev(d,x,y,c=GREY): d.line([(x-9,y-16),(x+9,y),(x-9,y+16)],fill=c,width=5,joint='curve')
def emo(code,px): return Image.open(f'{E.D}/pk/em/package/assets/{code}.webp').convert('RGBA').resize((px,px),Image.LANCZOS)
@lru_cache(64)
def stamp(q,w=640):              # "Satyldy" across the photo, a rubber stamp in the green of the app; q: size while it lands
    ss=2; f=F(XB,128*ss); t='SATYLDY'; tw=int(f.getlength(t)); W_,H_=tw+90*ss,190*ss; im=Image.new('RGBA',(W_+80,H_+80),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((40,40,40+W_,40+H_),34*ss,fill=(226,38,54,255),outline=(255,255,255,255),width=9*ss); d.text((40+W_/2,40+H_/2+46*ss),t,font=f,fill=(255,255,255,255),anchor='ms')
    k=w*q/W_; im=im.resize((max(1,int(im.width*k)),max(1,int(im.height*k))),Image.LANCZOS).rotate(9,Image.BICUBIC,expand=True); return im
@lru_cache(64)
def page(press=0,price='400 TMT',tm='22:10',sold=0.):               # his listing: photo, name, price; then the stamp
    im,d=base(tm); im.paste(crop(*PH,A,502),(0,214)); cross(d,58,158); d.ellipse((690,136,726,172),outline='white',width=6); d.line((721,167,738,184),fill='white',width=6)
    for x in (796,818,840): d.ellipse((x-6,152,x+6,164),fill='white')
    d.text((32,806),'Sugun, 8 sany',font=F(BD,84),fill='white',anchor='ls'); d.text((32,904),price,font=F(BD,92),fill=GOLD,anchor='ls'); d.text((854,904),'1 sagat öň',font=F(RG,40),fill=GREY,anchor='rs')
    d.rounded_rectangle((32,944,854,1064),24,fill=TEAL); d.text((A//2,1023),'Satyja ýaz',font=F(BD,58),fill='white',anchor='ms')
    d.rounded_rectangle((32,1090,854,1200),24,fill=TILE); d.text((66,1163),'Alýan!',font=F(MD,52),fill='white',anchor='ls'); d.rounded_rectangle((736,1106,838,1184),39,fill='white'); d.polygon([(764,1144),(812,1124),(792,1170),(784,1150)],fill=BG)
    for x0,t in ((32,'Jaň etmek'),(452,'SMS')): d.rounded_rectangle((x0,1224,x0+402,1320),20,fill=TILE); d.text((x0+201,1288),t,font=F(SB,42),fill='white',anchor='ms')
    d.text((32,1430),'Düşündiriş',font=F(BD,54),fill='white',anchor='ls'); d.text((32,1522),'Uçýar. Köp iýýär.',font=F(BD,84),fill=(255,236,190),anchor='ls'); d.line((0,1600,A,1600),fill=LINE,width=2); d.text((32,1690),'Aşgabat',font=F(RG,50),fill=GREY,anchor='ls'); d.rounded_rectangle((A//2-150,1884,A//2+150,1894),5,fill='white')
    if sold>.02: q=stamp(round(sold,2)); im.paste(q,(A//2-q.width//2,480-q.height//2),q)
    return np.ascontiguousarray(np.array(im))
@lru_cache(None)
def chat0():
    im,d=base(); d.line([(66,138),(46,158),(66,178)],fill='white',width=6,joint='curve'); q=88
    a=Image.new('RGB',(q,q),(247,214,226)); r=emo('1f339',74); a.paste(r,(7,8),r); im.paste(a,(100,114),rmask(q,q,q//2)); d.text((208,154),'Bägül',font=F(SB,46),fill='white',anchor='ls'); d.text((208,194),'onlaýn',font=F(RG,31),fill=GREY,anchor='ls')
    for y in (140,158,176): d.ellipse((828,y-5,838,y+5),fill='white')
    d.line((0,222,A,222),fill=LINE,width=2); im.paste(crop(SQ[0],SQ[1],SQ[2],SQ[2],150,150),(32,244),rmask(150,150,18)); d.text((210,312),'Çäýnek',font=F(SB,50),fill='white',anchor='ls'); d.text((210,372),'150 TMT',font=F(SB,44),fill=GOLD,anchor='ls'); chev(d,838,319,'white'); d.line((0,416,A,416),fill=LINE,width=2)
    d.rounded_rectangle((26,1740,A-26,1846),53,fill=TILE); d.text((70,1806),'Habar…',font=F(RG,44),fill=(140,146,160),anchor='ls'); d.rounded_rectangle((A//2-150,1884,A//2+150,1894),5,fill='white'); return np.ascontiguousarray(np.array(im))
MSG=[('Alýan!',True,None,150),('Geliň,\ngaraşýan',False,'1f339',138)]          # text, mine, face, size
YB=[446,706]
@lru_cache(None)
def bub(j):
    x,me,e,s=MSG[j]; f=F(BD,s); L=x.split('\n'); lh=int(s*1.17); ek=int(s*1.08) if e else -18; w=int(max(f.getlength(q)+(ek+18 if k==len(L)-1 else 0) for k,q in enumerate(L))+80); h=int(lh*len(L)+42); col=(10,118,142,255) if me else (52,57,70,255); im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),50,fill=col)
    for q,t in enumerate(L): d.text((40,20+lh*q+.90*s),t,font=f,fill=(255,255,255,255),anchor='ls')
    if e: im.alpha_composite(emo(e,ek),(int(40+f.getlength(L[-1])+18),int(20+lh*(len(L)-1)+.90*s-.36*s-ek/2)))
    return im
def chat(ps):                    # ps: how far each message has popped up, 0..1.1
    im=Image.fromarray(chat0().copy())
    for j,p in enumerate(ps):
        if p<=.02: continue
        b=bub(j); q=b if .995<p<1.005 else b.resize((max(1,int(b.width*p)),max(1,int(b.height*p))),Image.LANCZOS); im.paste(q,(A-34-q.width if MSG[j][1] else 34,int(YB[j]+b.height*(1-p))),q)
    return np.array(im)
if __name__=='__main__':
    o=[page(),page(sold=1.),page(sold=1.6)]; cv2.imwrite(R+'big/screens.jpg',cv2.cvtColor(np.hstack([cv2.resize(x,(443,960),interpolation=cv2.INTER_AREA) for x in o]),cv2.COLOR_RGB2BGR),[1,90])