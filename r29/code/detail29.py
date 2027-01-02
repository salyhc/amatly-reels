# brings the real lines of the big drawing (1512x2688) back into every film frame: where the film still shows the same thing as the drawing, its fine detail is taken from there;
# where something has moved a little the detail moves along (optical flow); where the picture is new, the sharpened film frame stays.   detail29.py clip:from-to ...   |   test clip:frame ...
import sys,os,cv2,numpy as np,time
cv2.setNumThreads(1)
R='/home/claude/r29/'; W,H=1440,2560; w2,h2=720,1280
P={'spinA':'spin','teaB':'tea','roof2A':'roof2','railB':'rail','glideA':'glide','pile2A':'pile','hundredB':'hundred','runA':'run','arriveA':'arrive','signA':'sign','cryA':'cry','hugB':'hug','bossB':'boss','chaseA':'chase','chaseB':'chase','snapA':'snap','moversA':'movers','handA':'hand'}
BG={'spin':'play','boss':'play','chase':'play','snap':'play','movers':'play','hand':'play','tea':'roof','roof2':'roof','rail':'roof','pile':'autumn','hundred':'autumn','run':'autumn','arrive':'airport','sign':'airport','cry':'airport','hug':'airport'}
MOVE={'glideA','runA','arriveA','hugB'}          # here the camera moves
DIS=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); DIS.setFinestScale(1)
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
def small(x): return cv2.resize(x,(w2,h2),interpolation=cv2.INTER_AREA)
def still(c): return cv2.resize(cv2.imread(f'{R}src/u29_{P[c]}.jpg'),(W,H),interpolation=cv2.INTER_AREA)
def place(c):
    b=BG[P[c]]; import glob
    f=dict(play='Playground/Playground_day.jpg',roof='Roof terrace/Roof_terrace_day.jpg',autumn='Park alley/Park_alley_autumn.jpg',airport='Airport/Airport_sunset.jpg')[b]; g=[x for x in glob.glob('/mnt/user-data/uploads/**/'+os.path.basename(f),recursive=True)]; im=cv2.imread(g[0]) if g else cv2.imread(f'{R}ref/bg_{b}.jpg'); return cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA if im.shape[1]>W else cv2.INTER_CUBIC)
def affines(c,a,b):              # the path of the camera: measured on every 4th frame, then a smooth curve through it
    s=cv2.cvtColor(small(still(c)),cv2.COLOR_BGR2GRAY); det=cv2.SIFT_create(4000); k0,d0=det.detectAndCompute(s,None); v=cv2.VideoCapture(f'{R}clips/{c}.mp4'); T=[];Q=[];i=-1
    while 1:
        ok,f=v.read(); i+=1
        if not ok or i>b: break
        if i<a or (i-a)%3: continue
        k,d=det.detectAndCompute(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),None); m=[p for p,q in cv2.BFMatcher().knnMatch(d0,d,k=2) if p.distance<.75*q.distance]
        M,inl=cv2.estimateAffinePartial2D(np.float32([k0[p.queryIdx].pt for p in m]),np.float32([k[p.trainIdx].pt for p in m]),method=cv2.RANSAC,ransacReprojThreshold=1.5,maxIters=8000); cx=M@np.array([360,640,1.]); T.append(i); Q.append((np.hypot(M[0,0],M[1,0]),np.arctan2(M[1,0],M[0,0]),cx[0],cx[1]))
    T=np.array(T,float); Q=np.array(Q); deg=min(5,len(T)-1); x=(T-a)/max(1,b-a); pol=[np.polyfit(x,Q[:,j],deg) for j in range(4)]
    def at(i): u=(i-a)/max(1,b-a); s_,r,px,py=(np.polyval(p,u) for p in pol); C,S=s_*np.cos(r),s_*np.sin(r); return np.float64([[C,-S,px-C*360+S*640],[S,C,py-S*360-C*640]])
    return at
def up(m): return cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR)
def sim(v,s):                    # 1 = the same thing is to be seen (720x1280, float)
    vl,sl=G(v,9),G(s,9); a,b=v-vl,s-sl; d=np.abs(a-b).mean(2); con=G(np.abs(b).mean(2),5); lo=np.abs(vl-sl).max(2); e=G(d,2.6)/(1+.030*con)
    w=np.clip((11.5-e)/5.5,0,1)*np.clip((34-lo)/16,0,1)
    B,Gr,Rd=vl[...,0],vl[...,1],vl[...,2]; skin=((Rd-Gr>18)&(Rd-Gr<85)&(Gr-B>6)&(Gr-B<80)&(Rd>135)).astype(np.float32); skin=np.clip(G(skin,6)*2,0,1); miss=np.maximum(0,np.abs(b).mean(2)-2.2*G(np.abs(a).mean(2),1.2)-7); bad=np.clip(G(cv2.dilate(miss,np.ones((5,5),np.uint8)),1.5)/7.,0,1); return w*(1-skin*bad)
def one(v,hi,S,M=None,BGP=None,top=0):
    if M is not None:
        A=np.float64(M).copy(); A[:,2]*=2; S=cv2.warpAffine(S,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); BGP=cv2.warpAffine(BGP,A,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    s=small(S); vf=G(v,.7).astype(np.float32); sf=G(s,1.0).astype(np.float32); w0=sim(vf,sf)
    w0=np.minimum(w0,G(cv2.erode(w0,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),2.2)*1.15).clip(0,1)
    fl=DIS.calc(cv2.cvtColor(v,cv2.COLOR_BGR2GRAY),cv2.cvtColor(s,cv2.COLOR_BGR2GRAY),None); fl=G(fl,2.5); yy,xx=np.mgrid[0:h2,0:w2].astype(np.float32); s1=cv2.remap(sf,xx+fl[...,0],yy+fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); w1=sim(vf,s1)
    gx=cv2.Sobel(fl[...,0],cv2.CV_32F,1,0)+0; gy=cv2.Sobel(fl[...,1],cv2.CV_32F,0,1); cx=cv2.Sobel(fl[...,0],cv2.CV_32F,0,1); cy=cv2.Sobel(fl[...,1],cv2.CV_32F,1,0); rough=G(np.abs(gx)+np.abs(gy)+np.abs(cx)+np.abs(cy),2.)/8.; w1=w1*np.clip((.34-rough)/.16,0,1); w1=np.minimum(w1,G(cv2.erode(w1,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))),2.6)*1.15).clip(0,1)
    wb=sim(vf,G(small(BGP),1.0).astype(np.float32)); wb=np.minimum(wb,G(cv2.erode(wb,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))),2.2)*1.15).clip(0,1)
    if top: r=np.clip((np.arange(h2)-top)/14.,0,1)[:,None].astype(np.float32); w0=w0*r; w1=w1*r; wb=wb*r
    return S,fl,w0,w1,wb,BGP
def compose(hi,S,fl,w0,w1,wb,BGP):
    Y,X=np.mgrid[0:H,0:W].astype(np.float32); F_=cv2.resize(fl,(W,H),interpolation=cv2.INTER_LINEAR)*2; S1=cv2.remap(S,X+F_[...,0],Y+F_[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    q=lambda x:up(G(cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA).astype(np.float32),2.6)); hl=q(hi); a=up(w0)[...,None]; c=up(wb)[...,None]*(1-a); b=up(w1)[...,None]*(1-a-c).clip(0,1); h=hi.astype(np.float32); o=h*(1-a-b-c)+(BGP.astype(np.float32)+hl-q(BGP))*c+(S.astype(np.float32)+hl-q(S))*a+(S1.astype(np.float32)+hl-q(S1))*b; return np.clip(o,0,255).astype(np.uint8)
def frames(c,a,b):
    v=cv2.VideoCapture(f'{R}clips/{c}.mp4'); i=-1
    while 1:
        ok,f=v.read(); i+=1
        if not ok or i>b: return
        if i>=a: yield i,f
def hif(c,i): p=f'{R}hi/{c}/{i:03d}.jpg'; return cv2.imread(p) if os.path.exists(p) and os.path.getsize(p)>1000 else None
TOP={'airport':630}                # above the roof of the airport the outlines of the painting are dotted: the film is smoother there
def run(c,a,b):
    S=still(c); B_=place(c); top=TOP.get(BG[P[c]],0); at=affines(c,a,b) if c in MOVE else None; os.makedirs(f'{R}hd/{c}',exist_ok=True); L=[]; t0=time.time(); n=0; cov=0.
    def put(k):                  # the masks are calmed over time
        j=[L[max(0,min(len(L)-1,k+d))] for d in (-2,-1,0,1,2)]; w=[np.minimum(j[2][m],np.mean([x[m] for x in j],0)*1.15).clip(0,1) for m in (3,4,5)]; i,h_,(S_,fl,BP)=j[2][:3]; o=compose(h_,S_,fl,w[0],w[1],w[2],BP); q=f'{R}hd/{c}/{i:03d}'; cv2.imwrite(q+'.part.jpg',o,[1,97]); os.replace(q+'.part.jpg',q+'.jpg'); return float((1-(1-w[0])*(1-w[1])*(1-w[2])).mean())
    for i,f in frames(c,a,b):
        h_=hif(c,i)
        if h_ is None: print('no frame',c,i); continue
        S_,fl,w0,w1,wb,BP=one(f,h_,S,at(i) if at else None,B_,top); L.append([i,h_,(S_ if at else S,fl,BP if at else B_),w0,w1,wb]); n+=1
        if len(L)>=3: cov+=put(len(L)-3)
        if len(L)>6: L[len(L)-7][1]=None; L[len(L)-7][2]=None
    for k in range(max(0,len(L)-2),len(L)): cov+=put(k)
    print(f'{c}:{a}-{b}',n,'frames',round(time.time()-t0),'s  detail from the drawings on',round(100*cov/max(1,n)),'% of the picture',flush=True)
if __name__=='__main__':
    if sys.argv[1]=='test':
        for a in sys.argv[2:]:
            c,i=a.split(':'); i=int(i); f=dict(frames(c,i,i))[i]; h_=hif(c,i); S=still(c); M=affines(c,max(0,i-12),i+12)(i) if c in MOVE else None
            S_,fl,w0,w1,wb,BP=one(f,h_,S,M,place(c),TOP.get(BG[P[c]],0)); o=compose(h_,S_,fl,w0,w1,wb,BP); print(a,'still',round(float(w0.mean()),2),'moved',round(float(w1.mean()),2),'place',round(float(wb.mean()),2),'all',round(float((1-(1-w0)*(1-w1)*(1-wb)).mean()),2)); cv2.imwrite(f'{R}chk/t_{c}_{i}_a.png',h_); cv2.imwrite(f'{R}chk/t_{c}_{i}_b.png',o)
    else:
        for a in sys.argv[1:]: c,r=a.split(':'); x,y=map(int,r.split('-')); run(c,x,y)
