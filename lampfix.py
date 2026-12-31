# the taxi lamp in the balcony takes has scribbled letters: paint them out and draw the checker strip that it has everywhere else
import cv2,numpy as np,os,shutil
R='/home/claude/r26/hi/'
X0,X1,Y0,Y1=250,700,550,950
def comp(im):
    h=cv2.cvtColor(im[Y0:Y1,X0:X1],cv2.COLOR_BGR2HSV); m=((h[...,0]>=14)&(h[...,0]<=33)&(h[...,1]>95)&(h[...,2]>140)).astype(np.uint8)*255
    m2=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k,lab,st,_=cv2.connectedComponentsWithStats(m2); i=max(range(1,k),key=lambda j:st[j][4]); return (lab==i).astype(np.uint8)*255,st[i]
def geo(im):
    c,st=comp(im); x,y,w,h=[int(v) for v in st[:4]]; xs=np.arange(x+int(.15*w),x+int(.88*w)); lo=np.array([np.nonzero(c[:,q])[0].max() for q in xs]); up=np.array([np.nonzero(c[:,q])[0].min() for q in xs]); s=np.polyfit(xs,lo,1); return np.array([x,y,w,h,s[0],s[1]],float)
def run(n,a,b):
    os.makedirs(R+'../hi0/'+n,exist_ok=True); G=[]
    for f in range(a,b+1):
        p=f'{R}{n}/{f:03d}.jpg'; q=f'{R}../hi0/{n}/{f:03d}.jpg'
        if not os.path.exists(q): shutil.copy(p,q)
        G.append(geo(cv2.imread(q)))
    G=np.array(G); P=np.pad(G,((2,2),(0,0)),'edge'); S=(P[:-4]+P[1:-3]+P[2:-2]+P[3:-1]+P[4:])/5.
    for f,g,s in zip(range(a,b+1),G,S):
        im=cv2.imread(f'{R}../hi0/{n}/{f:03d}.jpg'); c,_=comp(im); hull=np.zeros_like(c); cn,_=cv2.findContours(c,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(hull,cn,-1,255,-1)
        x,y,w,h=g[:4]; box=np.zeros_like(c); q=lambda u,v:(int(x+u*w),int(y+v*h))
        # where the letters are: the inner right part of the front
        poly=np.array([q(.22,.20),q(.84,.12),q(.90,.78),q(.24,.90)],np.int32); cv2.fillPoly(box,[poly],255); reg=im[Y0:Y1,X0:X1]; hs=cv2.cvtColor(reg,cv2.COLOR_BGR2HSV)
        inn=cv2.erode(hull,np.ones((7,7),np.uint8)); bad=((box>0)&(inn>0)&((hs[...,2]<205)|(hs[...,1]<100)|(hs[...,0]<17))).astype(np.uint8)*255; bad=cv2.dilate(bad,np.ones((5,5),np.uint8))&box
        reg=cv2.inpaint(reg,bad,5,cv2.INPAINT_TELEA); reg0=reg.copy()
        # checker strip, 2 rows of 7, follows the lower edge of the lamp
        x,y,w,h,k,d=s; K=8; cx=x+.56*w; W_,H_=.52*w,.30*h; base=k*cx+d-.30*h; big=np.zeros((reg.shape[0]*K,reg.shape[1]*K),np.uint8); n_=8; u=np.array([1,k])/np.hypot(1,k); v=np.array([-u[1]*.35+.10,1.]); v/=v[1]
        for r in range(2):
            for j in range(n_):
                if (r+j)%2: continue
                p0=np.array([cx,base])+u*(j/n_-.5)*W_-v*(1-r/2.)*H_*1.; pts=np.array([p0,p0+u*W_/n_,p0+u*W_/n_+v*H_/2,p0+v*H_/2])*K; cv2.fillPoly(big,[pts.astype(np.int32)],255)
        a_=cv2.resize(big,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_AREA).astype(float)/255*.93; a_=cv2.GaussianBlur(a_,(0,0),.6)[...,None]; reg=(reg*(1-a_)+np.array([28,24,34.])*a_).clip(0,255).astype(np.uint8)
        im[Y0:Y1,X0:X1]=reg; cv2.imwrite(f'{R}{n}/{f:03d}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,96])
for n,a,b in (('balconyA',2,34),('balconyA',50,88),('balconyB',86,124)): run(n,a,b)
