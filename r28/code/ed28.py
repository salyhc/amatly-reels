# "Dostuň surata düşürende…": 24 frames a second, 12 frames a beat; every film frame comes sharpened at 1440x2560 (hi/)
import sys; sys.path[:0]=['/home/claude/r28','/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,math,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import ui28 as U
cv2.setNumThreads(1)
from tl28 import *
W,H=1080,1920; R='/home/claude/r28/'; N=END; t=T0
cl=lambda v,a=0.,b=1.:max(a,min(b,v)); seg=lambda i,a,b:cl((i-a)/float(b-a)); eo=lambda k,p=3.:1-(1-cl(k))**p; ei=lambda k,p=3.:cl(k)**p
def eio(k,p=2.): k=cl(k); return .5*(2*k)**p if k<.5 else 1-.5*(2-2*k)**p
def pop(i,t0,f=2.9,z=.55): return E.spring((i-t0)/24.,f,z)
XB='InterDisplay-ExtraBold'; BD='InterDisplay-Bold'; SB='InterDisplay-SemiBold'; WHITE=(255,255,255); YEL=(255,214,30); ORA=(255,140,26); BLUE=(150,232,255); GRN=(178,255,196); PCH=(255,206,160); GOLD=(255,184,74); INK=(10,10,12); F=lambda n,s:ImageFont.truetype(E.FD+n+'.otf',int(s))
def at(i):
    for s,l,_,_ in reversed(SH):
        if i>=T0[s]: return s,i-T0[s],l
def smooth(i,s): return sum(a*math.sin(i*w+p+s*1.7) for a,w,p in ((.55,.21,.3),(.30,.47,1.9),(.15,.93,4.1)))
def shake(i,a,s=0): return a*smooth(i,s),a*smooth(i,s+3)
def plus(*L): return tuple(sum(v) for v in zip(*L))
_cap={}
def raw(n,i):
    if n not in _cap:
        if len(_cap)>3: _cap.pop(next(iter(_cap)))
        c=cv2.VideoCapture(f'{R}clips/{n}.mp4'); o=[]
        while 1:
            ok,f=c.read()
            if not ok: break
            o.append(f)
        _cap[n]=o
    return _cap[n][min(i,len(_cap[n])-1)]
LAST={}; MISS=set()
def last(n):
    if n not in LAST: LAST[n]=int(cv2.VideoCapture(f'{R}clips/{n}.mp4').get(7))-1
    return LAST[n]
@lru_cache(10)
def FR(n,i):
    i=max(0,min(int(i),last(n))); p=f'{R}hi/{n}/{i:03d}.jpg'
    if os.path.exists(p): return cv2.cvtColor(cv2.imread(p),cv2.COLOR_BGR2RGB)
    MISS.add((n,i)); return cv2.resize(cv2.cvtColor(raw(n,i),cv2.COLOR_BGR2RGB),(1440,2560),interpolation=cv2.INTER_CUBIC)
def cam(z,fx,fy,ox=540.,oy=960.,sk=(0,0)):            # everything in 1080x1920: the point fx,fy of the picture sits at ox,oy; never past the edge
    tx=ox-fx*z+sk[0]; ty=oy-fy*z+sk[1]; return z,min(0,max(W-W*z,tx)),min(0,max(H-H*z,ty))
def camf(z,fx,fy,ox,oy,sk=(0,0)):                    # the same, but the sky may go on above the picture (mirrored)
    tx=ox-fx*z+sk[0]; return z,min(0,max(W-W*z,tx)),max(H-H*z,oy-fy*z+sk[1])
def warp(im,C):
    z,tx,ty=C; q=z*W/im.shape[1]
    if q<.92: s=.42*math.sqrt(max(0,1/q**2-1)); im=cv2.GaussianBlur(im,(0,0),s) if s>.12 else im
    return cv2.warpAffine(im,np.float64([[q,0,tx+.5*q-.5],[0,q,ty+.5*q-.5]]),(W,H),flags=cv2.INTER_CUBIC if q>.6 else cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT_101)
def flash(fr,op,c=(255,255,255)):
    if op>.004: fr[:]=cv2.addWeighted(fr,1-op,np.full_like(fr,c),op,0)
# ---------------------------------------------------------------- words with a black edge; {…} gets the second colour
def parts(x):
    o=[]
    for k,p in enumerate(x.replace('}','{').split('{')):
        if p: o.append((p,k%2==1))
    return o
plain=lambda x:x.replace('{','').replace('}','')
@lru_cache(None)
def words(tx,size,rgb=WHITE,edge=.115,emj=None,fn=XB,ss=1.5,acc=YEL):
    s=size*ss; f=F(fn,round(s)); L=tx.split('\n'); sw=int(round(edge*s)); ew=int(1.02*s) if emj else 0; ws=[f.getlength(plain(x)) for x in L]; ws[-1]+=ew+.18*s if emj else 0; w=max(ws); lh=1.16*s; pad=int(sw+.30*s); im=Image.new('RGBA',(int(w+2*pad),int(lh*len(L)+2*pad)),(0,0,0,0)); sh=Image.new('L',im.size,0); ds=ImageDraw.Draw(sh)
    P=[(pad+(w-ws[k])/2,pad+lh*k+.93*s) for k in range(len(L))]; C=rgb if isinstance(rgb[0],tuple) else (rgb,)*len(L)
    for x,p in zip(L,P): ds.text((p[0],p[1]+.045*s),plain(x),font=f,fill=255,anchor='ls',stroke_width=sw+int(.02*s),stroke_fill=255)
    a=cv2.GaussianBlur(np.array(sh).astype(np.float32),(0,0),.045*s)*.62; im=Image.fromarray(np.dstack([np.zeros(a.shape+(3,),np.uint8),np.clip(a,0,255).astype(np.uint8)]),'RGBA'); d=ImageDraw.Draw(im)
    for x,p in zip(L,P): d.text(p,plain(x),font=f,fill=INK+(255,),anchor='ls',stroke_width=sw,stroke_fill=INK+(255,))
    for x,p,c in zip(L,P,C):
        done=''
        for q,hot in parts(x): d.text((p[0]+f.getlength(done+q)-f.getlength(q),p[1]),q,font=f,fill=(acc if hot else c)+(255,),anchor='ls'); done+=q
    if emj: im.alpha_composite(U.emo(emj,ew),(int(P[-1][0]+f.getlength(plain(L[-1]))+.18*s),int(P[-1][1]-.36*s-ew/2)))
    return E.Spr(np.array(im),ss)
def say(fr,i,sp,x,y,a,b,s0=.80,fz=(3.4,.70),out=3):
    if a<=i<b: k=pop(i,a,*fz); E.draw(fr,sp,x,y,s=s0+(1-s0)*k,op=min(1,(i-a+1)/2.)*min(1,(b-i)/float(out)))
SUB=[]; DY={}
for j,(s,w,a,b,x) in enumerate(SAY):
    p=at_(s,a)-1; en=T0[s]+LN[s]; q=min(at_(s,b)+14,en) if at_(s,b)<=en-1 else at_(s,b)+8; nx=at_(SAY[j+1][0],SAY[j+1][2])-1 if j+1<len(SAY) else END; SUB.append((int(round(max(p,T0[s]))),int(round(min(q,nx,END))),w,x,DY.get(s,0)))
COL={'M':WHITE,'O':YEL,'B':BLUE}             # the young man white, the goose yellow, the buyer light blue
def subs(fr,i):
    for a,b,w,x,dy in SUB:
        if a<=i<b:
            L=x.split('\n'); m=max(len(q) for q in L); say(fr,i,words(x,int(112 if m<=9 else 106 if m<=12 else 100 if m<=15 else 90 if m<=18 else 82),COL[w]),540,(1452 if len(L)==1 else 1424)+dy,a,b)
# ================================================================ the shots
def film(sh,k,z,fx,fy,ox=540,oy=960,sk=(0,0)): c,a=CL[sh]; return warp(FR(c,a+k),cam(z,fx,fy,ox,oy,sk))
def kick_(k,t,a,d=9.): return a*math.exp(-(k-t)/d*2.2) if k>=t else 0.
def bang(k,i,L): a=sum(kick_(k,t,v) for t,v in L); return (a*math.sin(i*2.7+.4),a*math.sin(i*3.3+1.9))
P_=lambda k,n,p=1.3: eio(k/(n-1.),p)
# ---------------------------------------------------------------- the fountain
def sA1(k,n,i): return film('A1',k,1.03+.07*P_(k,n,1.1),600,980,565,960)
def sA2(k,n,i): return film('A2',k,1.16+.05*P_(k,n,1.1),575,930,555,930)
def sA3(k,n,i): return film('A3',k,1.27+.05*P_(k,n,1.4),520,960,520,900)
def sA4(k,n,i): return film('A4',k,1.04+.02*k/n,540,980,540,960,bang(k,i,((1,26),)))
def sB1(k,n,i): return film('B1',k,1.24+.06*P_(k,n),540,560,540,790)
def sB2(k,n,i): return film('B2',k,1.26+.05*P_(k,n),590,1230,545,1010,bang(k,i,((0,6),)))
def sB3(k,n,i): return film('B3',k,1.20+.10*P_(k,n),540,600,540,800)
# ---------------------------------------------------------------- the crossing: three angles, all cars white
def sC1(k,n,i): return film('C1',k,1.13+.03*k/n,545,720,545,880)
def sC2(k,n,i): return film('C2',k,1.20+.03*k/n,560,640,545,850)
def sC3(k,n,i): return film('C3',k,1.30+.05*k/n,520,1080,540,960,bang(k,i,((0,13),(6,9))))
def sC4(k,n,i): return film('C4',k,1.34+.05*k/n,640,560,570,800,plus(shake(i,3)))
def sC5(k,n,i): return film('C5',k,1.52+.04*k/n,430,500,500,800,bang(k,i,((2,12),)))
def sD1(k,n,i): return film('D1',k,1.14+.07*P_(k,n),480,1080,500,900,bang(k,i,((7,9),)))
def sD2(k,n,i): return film('D2',k,1.50+.06*P_(k,n),800,1000,620,800)
# ---------------------------------------------------------------- quick: bench and roof
def sE1(k,n,i): return film('E1',k,1.24+.06*k/n,640,1130,560,930)
def sE2(k,n,i): return film('E2',k,1.28+.06*k/n,600,950,550,880)
# ---------------------------------------------------------------- the rainbow
def sF1(k,n,i): return film('F1',k,1.02+.01*k/n,540,900,540,900)
def sF2(k,n,i): return film('F2',k,1.05+.17*P_(k,n,1.2),560,860,545,860)
def sG1(k,n,i): return film('G1',k,1.10+.05*P_(k,n),470,860,500,880,bang(k,i,((13,7),)))
def sG2(k,n,i): return film('G2',k,1.22+.05*P_(k,n),610,1180,555,980,bang(k,i,((15,7),)))
def sG3(k,n,i): return film('G3',k,1.56+.05*k/n,400,820,500,860,bang(k,i,((6,8),)))
def sH1(k,n,i): return film('H1',k,1.18+.06*P_(k,n),520,1120,530,880,bang(k,i,((2,8),)))
def sH2(k,n,i): return film('H2',k,1.50+.05*P_(k,n),790,1050,620,810)
def sH3(k,n,i): return film('H3',k,1.56+.10*P_(k,n),350,1080,470,810)
def sI1(k,n,i): return film('I1',k,1.14+.10*P_(k,n),500,1120,520,960)
def sI2(k,n,i): return film('I2',k,1.50+.05*k/n,420,1070,500,810,bang(k,i,((2,12),)))
# ---------------------------------------------------------------- the phone in his hand: the app stands where the film is green, turned with the hand
_gl={}
def rect(n,i):                   # centre, size and turn of the green glass in the 1440x2560 frame
    if (n,i) not in _gl:
        f=raw(n,i); a_=f.astype(np.int16); g=((a_[...,1]-np.maximum(a_[...,0],a_[...,2]))>70).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); c=max(cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); (x,y),(w,h),an=cv2.minAreaRect(cv2.convexHull(c))
        if w>h: w,h,an=h,w,an-90
        an=(an+90)%180-90
        _gl[(n,i)]=np.array((x*2,y*2,w*2,h*2,an))
    return _gl[(n,i)]
def glass(n,i): L=[rect(n,j) for j in range(max(0,i-2),min(last(n),i+2)+1)]; return np.mean(L,0)
def phone(sh,k,pg,C):
    c,a=CL[sh]; fr=warp(FR(c,a+k),C); z=C[0]; q=z*W/1440.; x,y,w,h,an=glass(c,a+k); x,y,w,h=x*q+C[1],y*q+C[2],w*q+3,h*q+3; s=w/886.; hh=h/s; t_=math.radians(an); co,si=math.cos(t_)*s,math.sin(t_)*s; top=0.
    M=np.float32([[co,-si,x-co*443+si*(hh/2+top)],[si,co,y-si*443-co*(hh/2+top)]])
    a_=fr.astype(np.int16); g=a_[...,1]-np.maximum(a_[...,0],a_[...,2]); key=np.clip((g-40)/80.,0,1).astype(np.float32)
    P2=cv2.warpAffine(cv2.GaussianBlur(pg,(0,0),max(.01,.40/s-.3)) if s<.8 else pg,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    d=fr.copy(); d[...,1]=np.minimum(a_[...,1],np.maximum(a_[...,0],a_[...,2])+6).clip(0,255).astype(np.uint8)
    key=cv2.GaussianBlur(key,(0,0),.8)[...,None]; return np.ascontiguousarray((d*(1-key)+P2*key).astype(np.uint8))
def sJ(k,n,i):
    u=eio(seg(k,2,15),2.); z=1.20+(2.06-1.20)*u+.03*k/n; gx,gy=540,905; sk=(0,0)
    for s_ in STAMP:
        if i>=s_: b_=bang(i-s_,i,((0,11),)); sk=(sk[0]+b_[0],sk[1]+b_[1])
    tx=540-gx*z+sk[0]; ty=(905+(930-905)*u)-gy*z+sk[1]; return phone('J',k,U.page([i-s_ for s_ in STAMP]),(z,tx,ty))
# ---------------------------------------------------------------- the buyers come, and then ...
def sK1(k,n,i): return film('K1',k,1.0+.30*eio(seg(k,0,30),1.6)+.02*k/n,600,1230,560,960+60*eio(seg(k,0,30),1.6))
def sK2(k,n,i): return film('K2',k,1.62+.04*k/n,690,1120,540,840)
def sL1(k,n,i): return film('L1',k,1.06,500,1150,520,1000)
def sL2(k,n,i): return film('L2',k,1.14,490,1150,520,960)
def sL3(k,n,i): return film('L3',k,1.32,440,1080,520,900)
def sL4(k,n,i): return film('L4',k,1.52,390,1010,500,860)
def sM1(k,n,i): return film('M1',k,1.13+.06*P_(k,n),545,1130,545,900)
def sM2(k,n,i): return film('M2',k,1.46+.08*P_(k,n),380,1120,490,800)
def sM3(k,n,i): return film('M3',k,1.34+.10*P_(k,n),600,1150,560,850)
# ---------------------------------------------------------------- his photos: a print with a white edge jumps out of the flash
PH={'P1':('shoes',0,120,-2.6),'P2':('jacket',60,232,2.8),'P3':('watch',0,60,-3.0),'P4':('glasses',0,110,2.6),'P5':('bag',0,252,-2.6),'P6':('perfect',0,0,0.)}
PW,PHH=900,1480
@lru_cache(8)
def prt(sh,zz=1.):
    nm,x0,y0,_=PH[sh]; m=U.src(nm if nm=='perfect' else 'ph_'+nm); ss=1.25; b=26; iw,ih=PW-2*b,PHH-2*b; h=m.shape[0]-y0; w=h*iw/ih
    if w>m.shape[1]-2*x0*0: w=m.shape[1]; h=w*ih/iw
    if zz>1.001: w0,h0=w,h; w,h=w/zz,h/zz; y0=y0+(h0-h)*.86
    X0=int((m.shape[1]-w)/2+(x0 if (m.shape[1]-w)/2>=x0 else 0)); g=cv2.resize(m[int(y0):int(y0+h),X0:int(X0+w)],(int(iw*ss),int(ih*ss)),interpolation=cv2.INTER_AREA); pad=int(70*ss); im=np.zeros((int(PHH*ss)+2*pad,int(PW*ss)+2*pad,4),np.float32)
    a=np.zeros(im.shape[:2],np.float32); a[pad+int(14*ss):pad+int(14*ss)+int(PHH*ss),pad:pad+int(PW*ss)]=1; im[...,3]=cv2.GaussianBlur(a,(0,0),18*ss)*.60
    im[pad:pad+int(PHH*ss),pad:pad+int(PW*ss)]=(252,250,246,1.); im[pad+int(b*ss):pad+int(b*ss)+g.shape[0],pad+int(b*ss):pad+int(b*ss)+g.shape[1],:3]=g; return im,ss
@lru_cache(8)
def back_(sh): nm,x0,y0,_=PH[sh]; m=U.src(nm if nm=='perfect' else 'ph_'+nm); g=cv2.resize(m[120:120+int(m.shape[1]*16/9*.96)],(270,480),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(g,(0,0),9); g=cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32); return g
def paste(fr,sh,x,y,s,ang,zz=1.):
    im,ss=prt(sh,zz); q=s/ss; c,si=math.cos(math.radians(ang))*q,math.sin(math.radians(ang))*q; cx,cy=im.shape[1]/2.,im.shape[0]/2.; M=np.float32([[c,-si,x-c*cx+si*cy],[si,c,y-si*cx-c*cy]]); p=im.copy() if False else im; pm=np.dstack([p[...,:3]*p[...,3:],p[...,3]*255.]); o=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_AREA if q<.7 else cv2.INTER_LINEAR if q<1 else cv2.INTER_CUBIC); a=np.clip(o[...,3:]/255.,0,1); return np.clip(fr*(1-a)+o[...,:3],0,255)
def photo(sh,k,n,i):
    a=PH[sh][3]; u=pop(k,0,3.0,.62) if k>0 else .0; good=sh=='P6'; g=back_(sh)*(.62 if good else .46); s=(1.16-.16*u if not good else .94+.06*eo(k/10.,2.))*(1+.022*k/n); fr=paste(g,sh,540,892,s,a*(2.2-1.2*min(1.1,u)),1+.46*eio(seg(k,5,n-1),1.5) if good else 1.)
    return np.ascontiguousarray(fr.astype(np.uint8))
def star(fr,x,y,r,o):            # a small sparkle
    if r<2 or o<=.01: return
    R_=int(r*1.25)+3; yy,xx=np.mgrid[-R_:R_+1,-R_:R_+1].astype(np.float32); d=np.clip(1-(np.abs(xx)/r)**.5-(np.abs(yy)/r)**.5,0,1)*2.6+.9*np.exp(-(xx**2+yy**2)/(r*.20)**2)+.28*np.exp(-(xx**2+yy**2)/(r*.5)**2); d=np.clip(d,0,1)*o; x0,y0=int(x)-R_,int(y)-R_; a,b=max(0,-y0),max(0,-x0); e,f=min(2*R_+1,H-y0),min(2*R_+1,W-x0)
    if e<=a or f<=b: return
    v=fr[y0+a:y0+e,x0+b:x0+f].astype(np.float32); w=d[a:e,b:f][...,None]; fr[y0+a:y0+e,x0+b:x0+f]=np.clip(v*(1-w)+np.float32((255,250,226))*w,0,255).astype(np.uint8)
STARS=[(150,330,62,2),(930,300,74,5),(880,1420,60,8),(190,1380,70,11),(560,210,54,14),(1000,860,58,17),(96,820,56,20)]
def sP1(k,n,i): return photo('P1',k,n,i)
def sP2(k,n,i): return photo('P2',k,n,i)
def sP3(k,n,i): return photo('P3',k,n,i)
def sP4(k,n,i): return photo('P4',k,n,i)
def sP5(k,n,i): return photo('P5',k,n,i)
def sP6(k,n,i):
    fr=photo('P6',k,n,i)
    for x,y,r,t0_ in STARS:
        q=(k-t0_)/15.
        if 0<q<1: star(fr,x,y,r*math.sin(math.pi*q),math.sin(math.pi*q))
    return fr
# ---------------------------------------------------------------- three new messages on the goose's phone
@lru_cache(None)
def pill():
    ss=1.5; w,h=int(800*ss),int(150*ss); pad=int(40*ss); im=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,pad+w,pad+h),int(44*ss),fill=255); a=np.array(m).astype(np.float32); sd=cv2.GaussianBlur(np.roll(a,int(9*ss),0),(0,0),15*ss)*.55; al=a/255; Q=a*.985+sd*(1-al); o=np.zeros(a.shape+(4,),np.float32); o[...,:3]=np.where(Q[...,None]>0,np.float32((250,250,252))*(a*.985/np.maximum(Q,1e-3))[...,None],0); o[...,3]=Q; im=Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
    q=int(106*ss); x,y=pad+int(22*ss),pad+int(22*ss); ic=np.zeros((1920,1080,3),np.uint8); ic[:]=U.BG; E.draw(ic,E.ring(84),540,960,s=q/84.*.62,op=1.); E.draw(ic,E.diamond(84),540,960,s=q/84.*.62,op=1.); g=Image.fromarray(ic[960-q//2:960-q//2+q,540-q//2:540-q//2+q]); k=Image.new('L',(q*2,q*2),0); ImageDraw.Draw(k).rounded_rectangle((0,0,q*2-1,q*2-1),int(44*ss),fill=255); im.paste(g,(x,y),k.resize((q,q),Image.LANCZOS))
    d=ImageDraw.Draw(im); tx=x+q+int(28*ss); d.text((tx,pad+57*ss),'Amatly',font=F(SB,38*ss),fill=(110,116,130,255),anchor='ls'); d.text((tx,pad+119*ss),'Täze habar',font=F(XB,58*ss),fill=(14,16,22,255),anchor='ls'); d.ellipse((pad+w-92*ss,pad+47*ss,pad+w-36*ss,pad+103*ss),fill=(235,52,60,255)); return E.Spr(np.array(im),ss)
def pills(fr,i):
    for j,t_ in enumerate(DINGS):
        if i>=t_: u=pop(i,t_,3.2,.66); up=sum(pop(i,q,3.2,.75) for q in DINGS[j+1:] if i>=q); E.draw(fr,pill(),540,262-130*(1-u)+160*up,s=(.90+.10*u),op=min(1,(i-t_+1)/2.))
# ---------------------------------------------------------------- the last ad: made before our eyes, in three words
def card_():
    w,h=900,1000; return w,h
TOE=np.array([(1000,1465),(1030,1430),(1078,1408),(1145,1442),(1165,1510),(1186,1580),(1178,1625),(1110,1658),(1050,1634),(1006,1545)],np.int32); TB=(1080.,1446.)
@lru_cache(None)
def toew():                      # where the toe is (1) and how the sock around it gives way
    x0,y0,x1,y1=900,1360,1290,1740; m=np.zeros((y1-y0,x1-x0),np.uint8); cv2.fillPoly(m,[TOE-np.array([x0,y0])],255); d=cv2.distanceTransform(255-m,cv2.DIST_L2,5); w=np.clip(1-d/48.,0,1); w=w*w*(3-2*w); yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); return (x0,y0,x1,y1),w.astype(np.float32),xx,yy
def toe(ang):                    # the big toe moves: turned around its base
    im=U.src('ph_socks')
    if abs(ang)<.05: return im
    (x0,y0,x1,y1),w,xx,yy=toew(); t=-np.radians(ang)*w; c,s_=np.cos(t),np.sin(t); dx,dy=xx-TB[0],yy-TB[1]; o=im.copy(); o[y0:y1,x0:x1]=cv2.remap(im,(TB[0]+c*dx-s_*dy).astype(np.float32),(TB[1]+s_*dx+c*dy).astype(np.float32),cv2.INTER_CUBIC); return o
@lru_cache(64)
def sockpic(w,h,ang=0.): m=toe(ang)[640:int(640+1496*h/w),20:20+1496]; return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
WIG=(CARD+10,CARD+34)            # the toe says hello at the very end
def wiggle(i): k=i-WIG[0]; return round(7.5*math.sin(2*math.pi*k/8.)*min(1,k/3.)*min(1,(WIG[1]-i)/5.),1) if WIG[0]<=i<WIG[1] else 0.
@lru_cache(None)
def nback0(): f=warp(FR('headB',149),cam(1.44,600,1150,560,850)); g=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(g,(0,0),5); return (cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.40).clip(0,255).astype(np.uint8)
def nback(k,n): return warp(nback0(),cam(1.02+.20*k/n,540,900,540,900))
CX,CY,CW,CH,PHO=540,930,900,960,720
@lru_cache(64)
def cardim(ph,ang=0.):               # the ad: photo (yes/no), price (yes/no)
    k=2; im=Image.new('RGB',(CW,CH),U.TILE); d=ImageDraw.Draw(im)
    if ph: im.paste(Image.fromarray(sockpic(CW,PHO,ang)),(0,0))
    else:
        d.rectangle((0,0,CW,PHO),fill=(52,57,70)); cx,cy=CW//2,PHO//2; d.rounded_rectangle((cx-120,cy-76,cx+120,cy+92),30,outline=(150,156,170),width=14); d.ellipse((cx-52,cy-44,cx+52,cy+60),outline=(150,156,170),width=14); d.rounded_rectangle((cx-52,cy-108,cx+52,cy-70),14,fill=(150,156,170))
    d.text((44,PHO+150),'Jorap' if ph else '…',font=F(XB,104),fill='white',anchor='ls')
    m=Image.new('L',(CW*k,CH*k),0); ImageDraw.Draw(m).rounded_rectangle((0,0,CW*k-1,CH*k-1),52*k,fill=255); m=m.resize((CW,CH),Image.LANCZOS); o=Image.fromarray(np.dstack([np.array(im),np.array(m)]),'RGBA'); return E.Spr(np.array(o),1.)
def sN(k,n,i):
    fr=np.ascontiguousarray(nback(k,n)); u=pop(i,T0['N']-3,3.0,.66); s=.90+.10*u; sk=(0,0)
    for t_,a_ in ((SUR,10),(HIT,24)):
        if i>=t_: b_=bang(i-t_,i,((0,a_),)); sk=(sk[0]+b_[0],sk[1]+b_[1])
    x,y=CX+sk[0],CY+sk[1]; E.draw(fr,cardim(i>=SUR,wiggle(i)),x,y,s=s)
    if i>=BAH: q=pop(i,BAH,3.0,.52); E.draw(fr,words('5 TMT',112,U.GOLD,edge=.02),x+238,y+CH/2-CH+PHO+118,s=.55+.45*q,op=min(1,(i-BAH+1)/2.))
    if i>=HIT-4: a_=i-HIT+4; z=2.1-1.1*min(1.,a_/4.); E.draw(fr,U.stamp('SATYLDY',132,-9),x,y-CH/2+PHO*.36,s=z,op=min(1,(a_+1)/3.))
    if SUR<=i<SUR+5: fl=(.95,.55,.28,.12,.05)[i-SUR]; flash(fr,fl)
    return fr
"""slogan: three words on one line, each comes when it is said"""
SW=[(SUR,'Surat,'),(BAH,'baha,'),(BOL,'boldy!')]
def slogan(fr,i):
    f=F(XB,104*1.5); ws=[f.getlength(t)/1.5 for _,t in SW]; gap=30; tot=sum(ws)+2*gap; x=540-tot/2
    for (t_,tx),w in zip(SW,ws):
        if i>=t_: q=pop(i,t_,3.4,.6); E.draw(fr,words(tx,104,YEL),x+w/2,322,s=.72+.28*q,op=min(1,(i-t_+1)/2.))
        x+=w+gap
def brand(fr,x,y,s,o=1.):
    r=E.ring(84); dm=E.diamond(84); q=words('Amatly',84,WHITE); w=84+22+q.w-50; X=lambda v:x+(v-w/2)*s
    for dx,dy in ((-3,0),(3,0),(0,-3),(0,3),(0,6)):
        for sp in (E.ring(84,(0,0,0)),E.diamond(84,(0,0,0))): E.draw(fr,sp,X(42)+dx,y+dy,s=s,op=.5*o)
    E.draw(fr,r,X(42),y,s=s,op=o); E.draw(fr,dm,X(42),y,s=s,op=o); E.draw(fr,q,X(84+22-25)+q.w*s/2,y+4,s=s,op=o)
yv=np.arange(H,dtype=np.float32)[:,None]; BOT=np.clip((yv-1180)/420.,0,1); TOP=np.clip(1-yv/620.,0,1)
SHOT={s:globals()['s'+s] for s,_,_,_ in SH}
_x=np.arange(256.)/255; LUT=np.clip(255*(_x**.95)*1.015-1,0,255).round().astype(np.uint8)
def crisp(f,a=.42,s=1.0): return cv2.addWeighted(f,1+a,cv2.GaussianBlur(f,(0,0),s),-a,0)          # the last touch of sharpness, under the words
CLICK=[T0[p] for p in ('P1','P2','P3','P4','P5','P6')]           # the photos: a white flash, and the print is there
FL=(1.,.62,.34,.16,.07)
PRE={'B2':20,'G1':13,'G2':15,'G3':6}                              # flashes of the phone inside a shot
def frame(i):
    i%=N; sh,k,n=at(i); fr=SHOT[sh](k,n,i); fr=crisp(cv2.LUT(fr,LUT)) if sh!='N' else fr; h=(1-seg(i,HOOK-5,HOOK)) if i<HOOK else 0.
    if h>0: fr=(fr*(1-.30*TOP*h)[...,None]).astype(np.uint8)
    fr=np.ascontiguousarray(fr)
    for c_ in CLICK:
        if 0<=i-c_<5: flash(fr,FL[i-c_])
    if sh in PRE and 0<=k-PRE[sh]<3: flash(fr,(.50,.24,.10)[k-PRE[sh]])
    if i<HOOK: q=pop(i+6,0,3.,.7); E.draw(fr,words('Dostuň surata\n{düşürende…}',112,WHITE),540,318,s=.92+.08*q,op=h)
    if sh=='I1': pills(fr,i)
    subs(fr,i)
    if sh=='N':
        slogan(fr,i)
        if i>=CARD: q2=pop(i,CARD,2.4,.62); brand(fr,540,1512+50*(1-q2),1.16,min(1,(i-CARD+1)/4.)); E.draw(fr,words('App Store-da mugt',60,WHITE,fn=BD),540,1624+50*(1-q2),op=min(1,(i-CARD+1)/4.))
    return fr
if __name__=='__main__':
    o,S=sys.argv[1],[]
    for v in sys.argv[2].split(','):
        if v in T0 and v!='end': S+= [T0[v]+int(LN[v]*q) for q in (.05,.35,.7,.97)]
        elif '-' in v: r,st=(v.split('/')+['1'])[:2]; a,b=map(int,r.split('-')); S+=list(range(a,b,int(st)))
        else: S.append(int(v))
    w=int(sys.argv[3]) if len(sys.argv)>3 else 240; c=int(sys.argv[4]) if len(sys.argv)>4 else 6; h=w*16//9; Q=[]
    for i in S: f=cv2.resize(frame(i),(w,h),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{i} {at(i)[0]} {at(i)[1]}',(4,14),0,.42,(255,255,0),1,cv2.LINE_AA); Q.append(f)
    r=(len(Q)+c-1)//c; C=np.zeros((r*(h+3),c*(w+3),3),np.uint8)
    for j,f in enumerate(Q): C[j//c*(h+3):j//c*(h+3)+h,j%c*(w+3):j%c*(w+3)+w]=f
    Image.fromarray(C).save(o,quality=88); print(C.shape,len(MISS),'not sharpened yet')
