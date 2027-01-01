# r27: two Amatly screens: the goose sells a flat ("Merkeze 5 minut!"), the young man sells his shoes ("Bir gezek geýlen."). 886x1920
import sys; sys.path[:0]=['/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
F=lambda n,s:ImageFont.truetype(E.FD+n+'.otf',int(s)); XB,BD,SB,MD,RG='InterDisplay-ExtraBold','InterDisplay-Bold','InterDisplay-SemiBold','Inter-Medium','Inter-Regular'
BG=(23,26,34); TEAL=(3,113,138); GREY=(150,156,170); LINE=(48,52,63); TILE=(37,41,51); WHITE=(255,255,255); GOLD=(255,208,92); YEL=(255,214,30); INK=(20,22,28)
A,H=886,1920; R='/home/claude/r27/'
def photo(path,x0,y0,w,h,W,HH): m=cv2.cvtColor(cv2.imread(path),cv2.COLOR_BGR2RGB)[y0:y0+h,x0:x0+w]; return Image.fromarray(cv2.resize(m,(W,HH),interpolation=cv2.INTER_AREA if W<w else cv2.INTER_CUBIC))
_pg=Image.fromarray(cv2.cvtColor(cv2.imread('/home/claude/r8/src/page.png'),cv2.COLOR_BGR2RGB))
def base(tm): im=Image.new('RGB',(A,H),BG); im.paste(_pg.crop((676,20,862,90)),(676,20)); d=ImageDraw.Draw(im); d.text((100,64),tm,font=F(SB,40),fill='white',anchor='ms'); return im,d
def cross(d,x,y,r=17,w=5): d.line((x-r,y-r,x+r,y+r),fill='white',width=w); d.line((x-r,y+r,x+r,y-r),fill='white',width=w)
@lru_cache(None)
def sheet(kind):
    flat=kind=='flat'; im,d=base('12:55' if flat else '21:47'); ph=560 if flat else 690
    im.paste(photo('/home/claude/city/out/12_House_yard_day.png',0,120,2160,1365,A,560) if flat else photo(R+'src/t_shoes.jpg',0,700,1512,1178,A,690),(0,214)); cross(d,58,158); d.ellipse((690,136,726,172),outline='white',width=6); d.line((721,167,738,184),fill='white',width=6)
    for x in (796,818,840): d.ellipse((x-6,152,x+6,164),fill='white')
    y=214+ph; d.text((32,y+92),'3 otagly kwartira' if flat else 'Erkek köwşi',font=F(BD,84),fill='white',anchor='ls')
    d.text((32,y+182),'Bahasy gelşikli' if flat else '20 TMT',font=F(BD,64 if flat else 84),fill=GOLD,anchor='ls'); d.text((854,y+182),'1 minut öň',font=F(RG,40),fill=GREY,anchor='rs')
    d.rounded_rectangle((32,y+222,854,y+334),24,fill=TEAL); d.text((A//2,y+297),'Satyja ýaz',font=F(BD,58),fill='white',anchor='ms')
    z=y+334
    if flat:
        for x0,t in ((32,'Jaň etmek'),(452,'SMS')): d.rounded_rectangle((x0,z+24,x0+402,z+114),20,fill=TILE); d.text((x0+201,z+86),t,font=F(SB,42),fill='white',anchor='ms')
        z+=114
    d.text((32,z+84),'Düşündiriş',font=F(BD,50),fill=GREY,anchor='ls'); return im,z+84
TX={'flat':['Merkeze 5 minut!'],'shoes':['Bir gezek geýlen.','Täze ýaly.']}; FS={'flat':98,'shoes':98}
def page(kind,mark=0.):            # mark 0..1: a yellow marker runs under the big line, the letters become dark
    im,z=sheet(kind); im=im.copy(); d=ImageDraw.Draw(im); f=F(XB,FS[kind]); y=z+122
    for k,t in enumerate(TX[kind]):
        w=f.getlength(t); m=min(1.,max(0.,mark*len(TX[kind])-k)) if kind=='flat' else (min(1.,mark) if k==0 else 0.)
        d.text((32,y),t,font=f,fill=(255,236,190) if kind=='flat' or k==0 else (225,228,236),anchor='ls')
        if m>0:
            L=Image.new('RGB',im.size,BG); q=ImageDraw.Draw(L); q.rounded_rectangle((18,y-.86*FS[kind],46+w,y+.27*FS[kind]),22,fill=YEL); q.text((32,y),t,font=f,fill=INK,anchor='ls'); x1=int(18+(w+28)*m); b=(0,int(y-FS[kind]),x1,int(y+.36*FS[kind])); im.paste(L.crop(b),b[:2])
        y+=int(1.22*FS[kind])
    d.line((0,y-30,A,y-30),fill=LINE,width=2); d.text((32,y+52),'Aşgabat',font=F(RG,50),fill=GREY,anchor='ls'); d.rounded_rectangle((A//2-150,1884,A//2+150,1894),5,fill='white'); return np.ascontiguousarray(np.array(im))
if __name__=='__main__':
    o=[page('flat'),page('flat',.6),page('flat',1.),page('shoes'),page('shoes',1.)]; cv2.imwrite(R+'chk/screens.jpg',cv2.cvtColor(np.hstack([cv2.resize(x,(443,960),interpolation=cv2.INTER_AREA) for x in o]),cv2.COLOR_RGB2BGR),[1,90])
