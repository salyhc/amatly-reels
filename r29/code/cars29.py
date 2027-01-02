# every car on the avenue must be white: finds blue and red cars on the road in the flight shot and takes their colour away.  cars29.py from-to [test]
import sys,os,cv2,numpy as np,shutil
R='/home/claude/r29/hi/glideA/'; O='/home/claude/r29/hi/glideA_o/'; os.makedirs(O,exist_ok=True)
def fix(f,i=0):
    hs=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); H,S,V=(hs[...,k].astype(np.int16) for k in range(3)); b,g,r=(f[...,k].astype(np.int16) for k in range(3)); h,w=S.shape
    road=((S<34)&(V>84)&(V<138))|((H>98)&(H<116)&(S>52)&(S<96)&(V>52)&(V<92)); road[:1560]=False; road=cv2.morphologyEx(road.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); road=cv2.morphologyEx(road,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61)))
    n,l,st,_=cv2.connectedComponentsWithStats(road); keep=np.zeros_like(road)
    for k in range(1,n):
        if st[k,4]>9000: keep[l==k]=1
    for y in range(1590,h):                     # everything between the two edges of the avenue belongs to the road
        q=np.flatnonzero(keep[y,330:1130]);
        if len(q)>60: keep[y,330+q[0]:330+q[-1]]=1
    blue=(H>92)&(H<122)&(keep>0)&(((b-r>23)&(V>98))|((b-r>31)&(V>58))); red=(r-b>20)&(r-g>20)&((H<8)|(H>170))&(S>34)&(S<152)&(V>78)&(keep>0)
    out=np.zeros(S.shape,np.uint8); c=0
    for m,lo in ((blue,150),(red,110)):
        m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m)
        for k in range(1,n):
            x,y,ww,hh,a=st[k]
            if lo<a<3400 and 11<=ww<100 and 9<=hh<95 and a/(ww*hh)>.30: out[l==k]=1; c+=1
    box=np.zeros(S.shape,bool)
    if 42<=i<=90: box[1870:2020,530:690]=True
    if i<48: box[1596:1700,735:835]=True
    m=(box&(r-b>15)&(r-g>9)&((H<14)|(H>168))&(S>30)&(S<170)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m)
    for k in range(1,n):
        x,y,ww,hh,a=st[k]
        if 50<a<1400 and ww<60 and hh<48: out[l==k]=1; c+=1
    if not c: return f,0,out
    d=cv2.dilate(out,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); a=cv2.GaussianBlur(d.astype(np.float32),(0,0),1.4)[...,None]; L=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY).astype(np.float32); T=np.clip((L-66)/46.,0,1); q=L*(1-T)+np.clip(L*.60+120,0,244)*T; q=np.dstack([q*.985,q*.995,q]); return np.clip(f*(1-a)+q*a,0,255).astype(np.uint8),c,out
if __name__=='__main__':
    a,b=map(int,sys.argv[1].split('-')); T=len(sys.argv)>2; rows=[]
    for i in range(a,b+1,10 if T else 1):
        p=f'{R}{i:03d}.jpg'; o=f'{O}{i:03d}.jpg'
        if not os.path.exists(o): shutil.copy(p,o)
        f=cv2.imread(o); g,c,m=fix(f,i)
        if T: rows.append(np.hstack([cv2.resize(x[1560:2560,250:1250],(640,640),interpolation=cv2.INTER_AREA) for x in (f,g,np.dstack([m*255]*3))])); print(i,c)
        else: cv2.imwrite(p,g,[cv2.IMWRITE_JPEG_QUALITY,96]); print(i,c,end=' ',flush=True)
    if T: cv2.imwrite('/home/claude/r29/chk/cars3.jpg',np.vstack(rows),[1,88])
