# time passes: my own moving shot of the avenue (morning - sunset - night - snow) with the two tiny walkers on the pavement; film = 24 frames a second
import numpy as np,cv2,os,sys
Y='/home/claude/city/f_year/'; R='/home/claude/r27/'; W,H=1080,1920
curve=lambda s:0. if s<60 else 58.9*(1-np.cos((s-60)/330*1.9))*np.exp(-((s-60)/330/2.6)**4)
def at(s,o,y=0.):
    a=np.arctan(curve(s+.5)-curve(s-.5)); return np.array([curve(s)+o*np.cos(a),y,-s+o*np.sin(a)])
sm=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1.,max(0.,(x-a)/(b-a))))
def cam(t): u=t/8.; e=u*.9+.1*sm(0,1,u); return at(-6+15*e,29.5-2.2*e,40-2.4*e),at(300,-9+3*e,30-1.4*e)
def proj(t,P):
    p,l=cam(t); f=l-p; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.asarray(P)-p; x,y,z=d@r,d@u,d@f; F=1/np.tan(np.radians(62)/2); nx=F/(W/H)*x/z; ny=F*y/z+.26
    return (nx+1)/2*W,(1-ny)/2*H,F*H/2/z          # place in the picture, pixels for one metre
_sp=None
def sprites():                     # the walkers from behind, cut out of the green film: 96 pictures with see-through edges
    global _sp
    if _sp is None:
        c=cv2.VideoCapture(R+'clips/behindA.mp4'); _sp=[]
        while 1:
            ok,f=c.read()
            if not ok: break
            a=f.astype(np.float32); g=a[...,1]-np.maximum(a[...,0],a[...,2]); k=1-np.clip((g-25)/70.,0,1); a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+4); k=cv2.GaussianBlur(k,(0,0),.7)
            _sp.append(np.dstack([a[200:1130,20:700],k[200:1130,20:700]*255]))      # blue green red see-through; the feet stand at y about 905 of 930
    return _sp
_bg={}
def base(i):
    i=max(0,min(191,int(i)))
    if i not in _bg:
        if len(_bg)>12: _bg.pop(next(iter(_bg)))
        _bg[i]=cv2.imread(Y+f'{i:04d}.jpg').astype(np.float32)
    return _bg[i]
def fire(k):                       # the fireworks of the New Year scene, only their light: picture k of the film nightA
    if not hasattr(fire,'v'):
        c=cv2.VideoCapture(R+'clips/nightA.mp4'); fire.v=[]
        while 1:
            ok,f=c.read()
            if not ok: break
            fire.v.append(f[0:470])
    f=fire.v[int(k)%len(fire.v)].astype(np.float32); m=f.max(2,keepdims=True); f=np.clip(f-np.float32((74,50,34)),0,None)*1.35*np.clip((m-88)/50.,0,1); e=np.ones(470,np.float32); e[-130:]=np.linspace(1,0,130); return f*e[:,None,None]
TINT={'day':((1,1,1),0),'sun':((.86,.92,1.06),4),'night':((.80,.64,.56),6),'snow':((1.06,1.0,.96),8)}
def shot(name,k,n):                # picture k of n as 1920x1080, blue green red
    a,b,s0,s1,rate={'T1':(2,2+29,46,52,1.6),'T2':(36,84,66,72,2.6),'T3':(86,128,84,90,2.6),'T4':(134,178,102,108,2.6)}[name]; q=k/max(1,n-1.); t=a+(b-a)*q; st=(b-a)/max(1,n-1.)
    im=sum(base(t+d*st) for d in ((0,) if st<1.3 else (-.33,0,.33)))/(1 if st<1.3 else 3.); ph=min(3.,t/24.)
    T=t/24.; kk=sm(1.0,2.2,T)+sm(3.1,4.3,T)+sm(5.3,6.5,T); L=[TINT[x] for x in ('day','sun','night','snow')]; j=min(2,int(kk)); w=kk-j; col=np.float32(L[j][0])*(1-w)+np.float32(L[j+1][0])*w
    if name=='T3': f=cv2.resize(fire(8+k*2.4),(1080,705)); v=np.clip((kk-1.35)/.4,0,1)*(1 if kk<=2.05 else max(0,1-(kk-2.05)*4)); im[0:705]=im[0:705]+f*v
    s=s0+(s1-s0)*q; S=sprites(); sp=S[int(k*rate*1.0+{'T1':0,'T2':31,'T3':12,'T4':47}[name])%len(S)]; x,y,m=proj(T,at(s,26.1,.16)); _,y2,_=proj(T,at(s,26.1,3.5)); h=(y-y2)/(700/905.)/905.*930.*.98
    z=h/930.; w_=680*z; P=cv2.resize(sp,(max(2,int(round(w_))),max(2,int(round(h)))),interpolation=cv2.INTER_AREA); M=np.float32([[1,0,x-w_/2],[0,1,y-905*z]]); O=cv2.warpAffine(P,M,(W,H),flags=cv2.INTER_LINEAR)
    sh=np.zeros((H,W),np.float32); dx=(-1. if name!='T3' else .2); 
    for o in (-.52,.50): cv2.ellipse(sh,(int((x+o*w_*.52+dx*w_*.26)*8),int((y+1)*8)),(int(w_*.36*8),int(h*.045*8)),0,0,360,1.,-1,cv2.LINE_AA,3)
    sh=cv2.GaussianBlur(sh,(0,0),1.6)*(.42 if name!='T4' else .30); im=im*(1-sh[...,None]); al=O[...,3:]/255.; im=im*(1-al)+O[...,:3]*col*al
    return np.clip(im,0,255).astype(np.uint8),(x,y)
if __name__=='__main__' and len(sys.argv)<2:
    im=cv2.imread(Y+'0012.jpg'); t=12/24.
    for s in range(20,200,10):
        for o,c in ((24.6,(0,0,255)),(27.6,(0,0,255)),(26.1,(0,255,255))): x,y,m=proj(t,at(s,o,.15)); cv2.circle(im,(int(x),int(y)),4,c,-1); 
        if s%20==0: cv2.putText(im,f'{s} {m:.0f}px/m',(int(x)+14,int(y)),0,.55,(255,255,255),2)
    cv2.imwrite(R+'chk/y_geo.jpg',im[820:1900,250:950],[1,88])

if __name__=='__main__' and len(sys.argv)>1:
    o=[]
    for n,L in (('T1',(0,10,20,29)),('T2',(0,6,12,17)),('T3',(0,6,12,17)),('T4',(0,6,12,17))):
        for k in L: im,(x,y)=shot(n,k,30 if n=='T1' else 18); g=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA); c=im[int(y)-260:int(y)+80,int(x)-160:int(x)+160]; o.append(np.vstack([g,cv2.resize(c,(270,287),interpolation=cv2.INTER_AREA)]))
    cv2.imwrite(R+'chk/y_test.jpg',np.vstack([np.hstack(o[:8]),np.hstack(o[8:])]),[1,90])
