# clean checkers on the taxi lamp of the night flight (frames 1440x2560): smeared marks out, a 2 x 7 checker strip in, it turns with the lamp
import cv2,numpy as np,os,shutil,sys
R='/home/claude/r27/'; N='backB'; BOX=(150,520,760,940)
def hull_(reg):
    h=cv2.cvtColor(reg,cv2.COLOR_BGR2HSV); yel=((h[...,0]>=16)&(h[...,0]<=33)&(h[...,1]>120)&(h[...,2]>130)).astype(np.uint8)*255
    yel=cv2.morphologyEx(yel,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); m2=cv2.morphologyEx(yel,cv2.MORPH_CLOSE,np.ones((35,35),np.uint8)); k,lab,st,_=cv2.connectedComponentsWithStats(m2); i=max(range(1,k),key=lambda j:st[j][4]); cn,_=cv2.findContours((lab==i).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=cv2.convexHull(max(cn,key=cv2.contourArea)); return h,yel,c
def rect(c):
    (cx,cy),(w,h),an=cv2.minAreaRect(c)
    if w<h: w,h,an=h,w,an-90
    return [cx,cy,w,h,(an+90)%180-90]
# how the lamp is turned: centre of the strip along and across, its length and height, as parts of the yellow shape; by film picture
KEY=[(20,-31,0,3,58,23),(21,-30,0,3,58,23),(24,-24,0,3,64,23),(26,-4,1,0,80,23),(28,18,-3,-13,82,23),(30,29,-11,-14,66,25),(34,35,-11,-14,63,25),(38,36,-12,-14,63,25),(42,34,-10,-13,64,25),(46,35,-10,-12,63,25),(50,34,-11,-12,63,25),(54,35,-12,-12,62,25),(56,27,-9,-10,68,25),(58,6,-2,-8,82,24),(60,-7,1,0,68,23),(64,-26,2,3,62,22),(74,-31,0,4,58,22),(78,-31,0,4,58,22)]      # picture; centre of the marks seen from the centre of the yellow shape; turn; length; height (pixels at 1440x2560)
def key(f): x=[k[0] for k in KEY]; return [float(np.interp(f,x,[k[j] for k in KEY])) for j in range(1,6)]
def run(a,b):
    os.makedirs(R+'hi0/'+N,exist_ok=True); G=[]; L=list(range(a,b+1)); x0,y0,x1,y1=BOX
    for f in L:
        p=f'{R}hi/{N}/{f:03d}.jpg'; q=f'{R}hi0/{N}/{f:03d}.jpg'
        if not os.path.exists(q): shutil.copy(p,q)
        G.append(rect(hull_(cv2.imread(q)[y0:y1,x0:x1])[2]))
    G=np.array(G); S=G.copy()
    for j in range(len(G)): q=G[max(0,j-2):j+3]; S[j,2:]=np.median(q[:,2:],0); S[j,:2]=.6*G[j,:2]+.4*np.median(q[:,:2],0) if np.abs(G[j,:2]-np.median(q[:,:2],0)).max()<4 else G[j,:2]
    for f,g in zip(L,S):
        im=cv2.imread(f'{R}hi0/{N}/{f:03d}.jpg'); reg=im[y0:y1,x0:x1]; h,yel,c=hull_(reg); cx,cy=g[:2]; dx,dy,an,Lw,Lh=key(f); rt=29<=f<=57
        if rt: dx-=2.5; Lw-=6
        t=np.radians(an); u=np.array([np.cos(t),np.sin(t)]); v=np.array([-np.sin(t),np.cos(t)]); C=np.array([cx+dx,cy+dy]); q_=lambda l,r_,o,d:np.array([C+u*(-(Lw/2+l))-v*(Lh/2+o),C+u*(Lw/2+r_)-v*(Lh/2+o),C+u*(Lw/2+r_)+v*(Lh/2+d),C+u*(-(Lw/2+l))+v*(Lh/2+d)]).astype(np.int32)
        zone=np.zeros_like(yel); cv2.fillPoly(zone,[q_(8,11 if rt else 8,8,4)],255); blue=((h[...,0]>95)&(h[...,0]<130)&(h[...,1]>70)).astype(np.uint8)*255; white=((h[...,1]<45)&(h[...,2]>190)).astype(np.uint8)*255; white=cv2.morphologyEx(white,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); zone&=~cv2.dilate(cv2.morphologyEx(blue,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))|white,np.ones((13,13),np.uint8))
        good=((h[...,0]>=14)&(h[...,0]<=35)&(h[...,1]>95)&(h[...,2]>185)).astype(np.float32); good=cv2.erode(good,np.ones((3,3),np.uint8)); rf=reg.astype(np.float32); m=cv2.GaussianBlur(good,(0,0),7)+1e-4; fill=cv2.GaussianBlur(rf*good[...,None],(0,0),7)/m[...,None]; bad=((zone>0)&((h[...,2]<185)|(h[...,1]<95)|(h[...,0]<14))).astype(np.uint8); bad=cv2.dilate(bad,np.ones((5,5),np.uint8))&(zone>0); w_=cv2.GaussianBlur(bad.astype(np.float32),(0,0),1.)[...,None]; w_=np.maximum(w_,bad[...,None].astype(np.float32)); reg=(rf*(1-w_)+fill*w_).clip(0,255).astype(np.uint8)
        K=8; big=np.zeros((reg.shape[0]*K,reg.shape[1]*K),np.uint8); n=7
        for r in range(2):
            for j in range(n):
                if (r+j)%2: continue
                p=C+u*(j/n-.5)*Lw+v*(r/2-.5)*Lh; cv2.fillPoly(big,[(np.array([p,p+u*Lw/n,p+u*Lw/n+v*Lh/2,p+v*Lh/2])*K).astype(np.int32)],255)
        al=cv2.GaussianBlur(cv2.resize(big,(reg.shape[1],reg.shape[0]),interpolation=cv2.INTER_AREA).astype(float)/255,(0,0),.8)[...,None]*.92; im[y0:y1,x0:x1]=(reg*(1-al)+np.array([26,24,34.])*al).clip(0,255).astype(np.uint8); cv2.imwrite(f'{R}hi/{N}/{f:03d}.jpg',im,[1,96])
    return S
if __name__=='__main__':
    S=run(int(sys.argv[1]),int(sys.argv[2])); o=[]
    for i in (21,24,26,28,30,34,38,42,46,50,54,56,58,60,64,74):
        g=S[i-int(sys.argv[1])]; x,y=int(g[0])+BOX[0],int(g[1])+BOX[1]; z=lambda d:cv2.resize(cv2.imread(f'{R}{d}/{N}/{i:03d}.jpg')[y-70:y+70,x-110:x+110],(330,210),interpolation=cv2.INTER_CUBIC); q=np.vstack([z('hi0'),z('hi')]); cv2.putText(q,str(i),(4,20),0,.6,(255,255,255),2); o.append(q)
    cv2.imwrite(R+'chk/lampfix.jpg',np.vstack([np.hstack(o[:8]),np.hstack(o[8:])]),[1,92])
