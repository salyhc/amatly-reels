# clean checkers on the taxi lamp of the night flight (frames 1440x2560): the smeared marks are painted out, a 2 x 7 checker strip takes their place and turns with the lamp
import cv2,numpy as np,os,shutil,sys
R='/home/claude/r27/'; N='backB'; BOX=(150,520,760,940)
def find(im):
    x0,y0,x1,y1=BOX; reg=im[y0:y1,x0:x1]; h=cv2.cvtColor(reg,cv2.COLOR_BGR2HSV); yel=((h[...,0]>=16)&(h[...,0]<=33)&(h[...,1]>120)&(h[...,2]>130)).astype(np.uint8)*255
    yel=cv2.morphologyEx(yel,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m2=cv2.morphologyEx(yel,cv2.MORPH_CLOSE,np.ones((35,35),np.uint8)); k,lab,st,_=cv2.connectedComponentsWithStats(m2); i=max(range(1,k),key=lambda j:st[j][4]); cn,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.convexHull(max(cn,key=cv2.contourArea)); hull=np.zeros_like(yel); cv2.drawContours(hull,[c],-1,255,-1)
    inn=cv2.erode(hull,np.ones((15,15),np.uint8)); dark=((h[...,2]<125)&(inn>0)).astype(np.uint8)*255; k,lab,st,_=cv2.connectedComponentsWithStats(dark); keep=np.zeros_like(dark)
    for j in range(1,k):
        if 14<st[j][4]<2600: keep[lab==j]=255
    return reg,hull,inn,keep
def run(a,b,show=None):
    os.makedirs(R+'hi0/'+N,exist_ok=True); G=[]; L=list(range(a,b+1))
    for f in L:
        p=f'{R}hi/{N}/{f:03d}.jpg'; q=f'{R}hi0/{N}/{f:03d}.jpg'
        if not os.path.exists(q): shutil.copy(p,q)
        reg,hull,inn,keep=find(cv2.imread(q)); ys,xs=np.nonzero(keep); P=np.stack([xs,ys],1).astype(np.float32); (cx,cy),(w,h),an=cv2.minAreaRect(P)
        if w<h: w,h,an=h,w,an-90
        an=(an+90)%180-90; G.append((cx,cy,w,h,an))
    G=np.array(G); S=G.copy()
    for j in range(len(G)): i0,i1=max(0,j-2),min(len(G),j+3); S[j,2:4]=np.median(G[max(0,j-6):j+7,2:4],0); S[j,4]=np.median(G[i0:i1,4]); S[j,:2]=.5*G[j,:2]+.5*np.median(G[i0:i1,:2],0) if np.abs(G[j,:2]-np.median(G[i0:i1,:2],0)).max()<4 else G[j,:2]
    for f,g in zip(L,S):
        im=cv2.imread(f'{R}hi0/{N}/{f:03d}.jpg'); reg,hull,inn,keep=find(im); reg=cv2.inpaint(reg,cv2.dilate(keep,np.ones((9,9),np.uint8)),7,cv2.INPAINT_TELEA); K=8; big=np.zeros((reg.shape[0]*K,reg.shape[1]*K),np.uint8); cx,cy,w,h,an=g; w*=.98; h*=.94; t=np.radians(an); u=np.array([np.cos(t),np.sin(t)]); v=np.array([-np.sin(t),np.cos(t)]); n=7
        for r in range(2):
            for j in range(n):
                if (r+j)%2: continue
                p=np.array([cx,cy])+u*(j/n-.5)*w+v*(r/2-.5)*h; cv2.fillPoly(big,[(np.array([p,p+u*w/n,p+u*w/n+v*h/2,p+v*h/2])*K).astype(np.int32)],255)
        al=cv2.GaussianBlur(cv2.resize(big,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_AREA).astype(float)/255,(0,0),.8)[...,None]*.92; x0,y0,x1,y1=BOX; im[y0:y1,x0:x1]=(reg*(1-al)+np.array([26,24,34.])*al).clip(0,255).astype(np.uint8); cv2.imwrite(f'{R}hi/{N}/{f:03d}.jpg',im,[1,96])
if __name__=='__main__': run(int(sys.argv[1]),int(sys.argv[2]))
