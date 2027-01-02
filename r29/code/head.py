# «"Gymmat" diýip gitseň…»: 24 frames a second, 12 frames a beat; every film frame comes sharpened at 1440x2560 (hi/)
import sys; sys.path[:0]=['/home/claude/r29','/home/claude/r14','/home/claude/r2']
import eng as E,numpy as np,cv2,math,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import ui29 as U
cv2.setNumThreads(1)
from tl29 import *
W,H=1080,1920; R='/home/claude/r29/'; N=END; t=T0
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
    i=max(0,min(int(i),last(n))); p=f'{R}hd/{n}/{i:03d}.jpg'
    if not os.path.exists(p): p=f'{R}hi/{n}/{i:03d}.jpg'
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
