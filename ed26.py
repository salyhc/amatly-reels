# "Sugunlar hany?!": 24 frames a second, 12 frames a beat; every film frame comes sharpened at 1440x2560 (hi/)
import sys; sys.path[:0]=['/home/claude/r26','/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,math,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import ui26 as U
cv2.setNumThreads(1)
from tl26 import *
W,H=1080,1920; R='/home/claude/r26/'; N=END; t=T0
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
SUB=[]; DY={'C2':112}
for j,(s,w,a,b,x) in enumerate(SAY):
    p=at_(s,a)-1; en=T0[s]+LN[s]; q=min(at_(s,b)+14,en) if at_(s,b)<=en-1 else at_(s,b)+8; nx=at_(SAY[j+1][0],SAY[j+1][2])-1 if j+1<len(SAY) else END; SUB.append((int(round(max(p,T0[s]))),int(round(min(q,nx,END))),w,x,DY.get(s,0)))
COL={'M':WHITE,'O':YEL,'E':PCH,'B':BLUE,'R':GRN,'A':WHITE}          # young man white, goose taxi yellow, mother peach, Father Frost light blue, reindeer light green, everybody white
def subs(fr,i):
    for a,b,w,x,dy in SUB:
        if a<=i<b:
            L=x.split('\n'); m=max(len(q) for q in L); big=1.; say(fr,i,words(x,int((112 if m<=8 else 104 if m<=12 else 98 if m<=15 else 88 if m<=18 else 80)*big),COL[w]),540,(1452 if len(L)==1 else 1424)+dy,a,b)
# ================================================================ the shots
def film(sh,k,z,fx,fy,ox=540,oy=960,sk=(0,0)): c,a=CL[sh]; return warp(FR(c,a+k),cam(z,fx,fy,ox,oy,sk))
def kick_(k,t,a,d=9.): return a*math.exp(-(k-t)/d*2.2) if k>=t else 0.
def bang(k,i,L): a=sum(kick_(k,t,v) for t,v in L); return (a*math.sin(i*2.7+.4),a*math.sin(i*3.3+1.9))
P_=lambda k,n,p=1.3: eio(k/(n-1.),p)
# ---------------------------------------------------------------- in the sky
def sA1(k,n,i): c,a=CL['A1']; return warp(FR(c,a+k),camf(1.40-.17*eo(seg(k,0,9),2.2)+.04*k/n,560,351,560,640,plus(shake(i,6),bang(k,i,((0,18),(9,8),(19,8))))))
def sA2(k,n,i): return film('A2',k,1.92+.08*k/n,660,400,560,760,plus(shake(i,6),bang(k,i,((0,10),(10,6),(20,6)))))
def sA3(k,n,i): return film('A3',k,1.92+.08*k/n,240,850,470,800,plus(shake(i,6),bang(k,i,((0,10),(12,7),(24,7)))))
def sB1(k,n,i): return film('B1',k,1.40+.06*P_(k,n),620,500,540,730,shake(i,4))
def sB2(k,n,i): return film('B2',k,1.86+.12*P_(k,n),800,500,560,760,shake(i,3))
def sB3(k,n,i): return film('B3',k,2.06-.10*eo(seg(k,0,5),2.),430,420,540,760,plus(shake(i,4),bang(k,i,((3,12),))))
def sC1(k,n,i): return film('C1',k,1.44+.04*P_(k,n),590,500,540,760,shake(i,3))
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
def phone(sh,k,pg,z,fx,fy,ox=540.,oy=960.,sk=(0,0),night=0.):
    c,a=CL[sh]; im=FR(c,a+k); C=cam(z,fx,fy,ox,oy,sk); fr=warp(im,C); q=z*W/1440.; x,y,w,h,an=glass(c,a+k); x,y,w,h=x*q+C[1],y*q+C[2],w*q+3,h*q+3; s=w/886.; hh=h/s; t_=math.radians(an); co,si=math.cos(t_)*s,math.sin(t_)*s; ph=pg.shape[0]; top=(ph-min(ph,hh))*.0
    M=np.float32([[co,-si,x-co*443+si*(hh/2+top)],[si,co,y-si*443-co*(hh/2+top)]])
    a_=fr.astype(np.int16); g=a_[...,1]-np.maximum(a_[...,0],a_[...,2]); key=np.clip((g-40)/80.,0,1).astype(np.float32)
    P2=cv2.warpAffine(cv2.GaussianBlur(pg,(0,0),max(.01,.40/s-.3)) if s<.8 else pg,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    d=fr.copy(); d[...,1]=np.minimum(a_[...,1],np.maximum(a_[...,0],a_[...,2])+6).clip(0,255).astype(np.uint8)
    if night>0: v=d.astype(np.float32); lum=v.mean(2,keepdims=True); v=(v*.80+lum*.20)*np.float32((.60,.68,.92)); d=np.clip(d*(1-night)+v*night,0,255).astype(np.uint8)
    key=cv2.GaussianBlur(key,(0,0),.8)[...,None]; return np.ascontiguousarray((d*(1-key)+P2*key).astype(np.uint8))
def sC2(k,n,i):
    u=eio(seg(k,0,14),1.8); q=k-(SOLD-T0['C2']); so=0. if q<0 else (1.9,1.35,1.0,.96)[q] if q<4 else 1.+.03*math.exp(-(q-4)/3.)*math.sin((q-4)*1.6)
    return phone('C2',k,U.page(0,sold=so),1.50+.30*u+.03*k/n,540,860,540,800+10*u,plus(shake(i,3),bang(k,i,((SOLD-T0['C2']+1,16),))),.25)
def sC3(k,n,i): return film('C3',k,1.90+.08*k/n,440,460,540,760,shake(i,3))
# ---------------------------------------------------------------- at mum's table
def sD1(k,n,i): return film('D1',k,1.02+.10*P_(k,n),540,800,540,800,bang(k,i,((0,8),)))
def sD2(k,n,i): return film('D2',k,1.46+.10*P_(k,n),440,900,530,800)
def sD3(k,n,i): return film('D3',k,1.50+.12*P_(k,n),740,900,570,800)
def sE1(k,n,i): return film('E1',k,1.20+.10*P_(k,n),540,860,540,830)
def sE2(k,n,i): return film('E2',k,1.32+.05*k/n,560,1010,540,900)
def sF1(k,n,i): return film('F1',k,1.10+.34*eio(seg(k,0,20),1.8),640,700,545,790,bang(k,i,((0,10),)))
def sF2(k,n,i): return film('F2',k,1.78+.08*P_(k,n),650,680,560,760)
def sF3(k,n,i): return film('F3',k,1.32+.06*P_(k,n),500,1000,540,790)
def sF4(k,n,i): return film('F4',k,1.86+.08*P_(k,n),430,1330,520,850)
def sG1(k,n,i): return film('G1',k,1.04+.03*k/n,540,960,540,960,bang(k,i,((0,8),)))
def sG2(k,n,i): return film('G2',k,1.16+.06*P_(k,n),430,860,520,840)
def sH1(k,n,i): return film('H1',k,1.22+.04*k/n,560,740,540,800)
def sH2(k,n,i): return film('H2',k,1.26+.03*k/n,560,740,540,800)
SEG7={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
@lru_cache(64)
def taxi(v):                     # the taximeter on the goose: it is waiting, and the price climbs
    ss=2; w,h=470*ss,196*ss; pad=34*ss; im=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((pad,pad+6*ss,pad+w,pad+h+6*ss),30*ss,fill=255)
    a=cv2.GaussianBlur(np.array(m).astype(np.float32),(0,0),11*ss)*.7; im=Image.fromarray(np.dstack([np.zeros(a.shape+(3,),np.uint8),a.astype(np.uint8)]),'RGBA'); d=ImageDraw.Draw(im); d.rounded_rectangle((pad,pad,pad+w,pad+h),30*ss,fill=(18,17,20,255),outline=(255,200,40,255),width=6*ss)
    d.text((pad+w/2,pad+50*ss),'GARAŞÝAN',font=F(BD,40*ss),fill=(255,214,30,255),anchor='ms')
    gl=Image.new('RGBA',im.size,(0,0,0,0)); g=ImageDraw.Draw(gl); H_,W_=100*ss,56*ss; t=11*ss; x=pad+42*ss; y=pad+72*ss
    for c in str(v):
        P={'a':((x+t,y),(x+W_-t,y)),'b':((x+W_,y+t),(x+W_,y+H_/2-t)),'c':((x+W_,y+H_/2+t),(x+W_,y+H_-t)),'d':((x+t,y+H_),(x+W_-t,y+H_)),'e':((x,y+H_/2+t),(x,y+H_-t)),'f':((x,y+t),(x,y+H_/2-t)),'g':((x+t,y+H_/2),(x+W_-t,y+H_/2))}
        for k,(p,q) in P.items():
            on=k in SEG7[c]; (g if on else d).line((p,q),fill=(255,74,40,255) if on else (58,28,26,255),width=t+4*ss if on else t)
        x+=W_+34*ss
    gb=Image.fromarray(cv2.GaussianBlur(np.array(gl),(0,0),7*ss)); im.alpha_composite(gb); im.alpha_composite(gl); d=ImageDraw.Draw(im); d.text((pad+w-34*ss,y+H_+6*ss),'TMT',font=F(BD,50*ss),fill=(255,214,30,255),anchor='rs'); return E.Spr(np.array(im),ss)
def meter(fr,i):
    k=i-METER
    if k<0: return
    q=pop(i,METER,2.6,.55); v=398+k//5 if k<30 else 404+(k-30)//3; j=2.2*(1 if (k%5==0 and k<30) or (k>=30 and (k-30)%3==0) else 0); E.draw(fr,taxi(v),742,424-j+26*(1-q),s=1.10*(.55+.45*q),op=min(1,(k+1)/2.))
def slide(p,q,u): x=int(round(886*u)); o=np.empty_like(p); o[:,:886-x]=p[:,x:]; o[:,886-x:]=q[:,:x]; return o
def brand(fr,x,y,s,o=1.):
    r=E.ring(84); dm=E.diamond(84); q=words('Amatly',84,WHITE); w=84+22+q.w-50; X=lambda v:x+(v-w/2)*s
    for dx,dy in ((-3,0),(3,0),(0,-3),(0,3),(0,6)):
        for sp in (E.ring(84,(0,0,0)),E.diamond(84,(0,0,0))): E.draw(fr,sp,X(42)+dx,y+dy,s=s,op=.5*o)
    E.draw(fr,r,X(42),y,s=s,op=o); E.draw(fr,dm,X(42),y,s=s,op=o); E.draw(fr,q,X(84+22-25)+q.w*s/2,y+4,s=s,op=o)
@lru_cache(None)
def note(x,y2):                  # a message from the app drops in from above
    ss=1.5; w,h=int(960*ss),int(196*ss); pad=int(40*ss); im=Image.new('RGBA',(w+2*pad,h+2*pad),(0,0,0,0)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,pad+w,pad+h),int(46*ss),fill=255); a=np.array(m).astype(np.float32); sd=cv2.GaussianBlur(np.roll(a,int(9*ss),0),(0,0),15*ss)*.55; al=a/255; Q=a*.985+sd*(1-al); o=np.zeros(a.shape+(4,),np.float32); o[...,:3]=np.where(Q[...,None]>0,np.float32((250,250,252))*(a*.985/np.maximum(Q,1e-3))[...,None],0); o[...,3]=Q; im=Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA')
    q=int(136*ss); ix,iy=pad+int(30*ss),pad+int(30*ss); k=Image.new('L',(q*2,q*2),0); ImageDraw.Draw(k).rounded_rectangle((0,0,q*2-1,q*2-1),int(54*ss),fill=255); im.paste(U.crop(U.SQ[0],U.SQ[1],U.SQ[2],U.SQ[2],q,q),(ix,iy),k.resize((q,q),Image.LANCZOS))
    tx=ix+q+int(30*ss); d=ImageDraw.Draw(im); d.text((tx,pad+66*ss),'Amatly · täze bildiriş',font=F(SB,36*ss),fill=(110,116,130,255),anchor='ls'); d.text((pad+w-34*ss,pad+64*ss),'häzir',font=F('Inter-Regular',32*ss),fill=(140,146,160,255),anchor='rs'); d.text((tx,pad+124*ss),x,font=F(BD,56*ss),fill=(14,16,22,255),anchor='ls'); d.text((tx,pad+172*ss),y2,font=F(BD,42*ss),fill=(3,113,138,255),anchor='ls'); return E.Spr(np.array(im),ss)
CONF=np.random.default_rng(7).random((60,6))
def confetti(fr,k):              # paper snow for the sale
    for j,(a,b,c,d,e,f) in enumerate(CONF):
        q=k-1-3*e
        if q<0: continue
        x=540+(a-.5)*1500*eo(q/16.,2.)*.8+30*math.sin(q*.3+f*9); y=330-(b*700)*eo(q/12.,2.)+ .95*q*q*(.7+.6*c); an=q*(14+22*d)+f*360; s=16+12*c; col=((255,214,30),(255,255,255),(3,160,190),(255,140,26),(235,64,84))[j%5]
        if -60<y<1980: p=cv2.boxPoints(((x,y),(s,s*.55*abs(math.cos(q*.35+f*6))+2),an)); cv2.fillPoly(fr,[np.round(p*8).astype(np.int32)],col,cv2.LINE_AA,3)
yv=np.arange(H,dtype=np.float32)[:,None]; BOT=np.clip((yv-1180)/420.,0,1); TOP=np.clip(1-yv/620.,0,1)
SHOT={s:globals()['s'+s] for s,_,_,_ in SH}
_x=np.arange(256.)/255; LUT=np.clip(255*(_x**.94)*1.02-1,0,255).round().astype(np.uint8)          # an evening picture must stay readable on a phone in daylight
HOOK=T0['B1']
def crisp(f,a=.42,s=1.0): return cv2.addWeighted(f,1+a,cv2.GaussianBlur(f,(0,0),s),-a,0)          # the last touch of sharpness, under the words
def frame(i):
    i%=N; sh,k,n=at(i); fr=SHOT[sh](k,n,i); fr=crisp(cv2.LUT(fr,LUT)); g=np.ones((H,1),np.float32); h=(1-seg(i,HOOK-5,HOOK)) if i<HOOK else 0.; e=eo(seg(i,CARD,CARD+8),2.4) if i>=CARD else 0.
    if h>0: g=g*(1-.34*TOP*h)
    if e>0: g=g*(1-.66*BOT*e)*(1-.30*TOP*e)
    if h>0 or e>0: fr=(fr*g[...,None]).astype(np.uint8)
    fr=np.ascontiguousarray(fr)
    if sh=='D1' and k<3: flash(fr,(.34,.18,.07)[k])
    if sh=='G1' and k<4: flash(fr,(.40,.24,.12,.05)[k],(255,240,200))
    if i<HOOK: E.draw(fr,words('31-nji dekabr',58,WHITE,fn=BD),540,238,op=h); E.draw(fr,words('Aýaz babanyň',88,WHITE),540,322,op=h); E.draw(fr,words('{sugunlary hany?}',88,WHITE,emj='1f98c'),540,424,op=h)
    subs(fr,i); meter(fr,i)
    if i>=CARD:
        q=pop(i,CARD,2.4,.62); E.draw(fr,words('Gerek zadyňy {Amatly-dan tap}',68,WHITE),540,250-60*(1-q),op=min(1,e*1.3))
        if i>=CARD+5: q2=pop(i,CARD+5,2.4,.62); brand(fr,540,1560+50*(1-q2),1.16,min(1,(i-CARD-4)/4.)); E.draw(fr,words('App Store-da mugt',60,WHITE,fn=BD),540,1676+50*(1-q2),op=min(1,(i-CARD-4)/4.))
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
