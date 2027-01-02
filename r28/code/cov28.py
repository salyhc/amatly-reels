# cover: "Gowy düşdüň!": his legs stick out of the fountain, the goose is satisfied; everything important inside the 3:4 cut of the profile (y 240..1680)
import sys; sys.path[:0]=['/home/claude/r28']
import ed28 as D,cv2,numpy as np
im=cv2.cvtColor(cv2.imread('/home/claude/r28/src/u_legs.jpg'),cv2.COLOR_BGR2RGB); W,H=1080,1920; S=im.shape[1]/1080.; Hs=im.shape[0]/S
z=1.27; w,h=1080/z,1920/z; cx,cy=592,1130; x0=min(1080-w,max(0,cx-w/2)); y0=min(Hs-h,max(0,cy-h*.53)); fr=cv2.resize(im[int(y0*S):int((y0+h)*S),int(x0*S):int((x0+w)*S)],(W,H),interpolation=cv2.INTER_AREA)

def eye(fr,cx,cy,r,S=8):         # the small goose has an empty eye in this picture: the same sleepy eye as everywhere else
    R=int(r*3); x0,y0=int(cx)-R,int(cy)-R; n=2*R*S; a=cv2.resize(fr[y0:y0+2*R,x0:x0+2*R],(n,n),interpolation=cv2.INTER_CUBIC); X=lambda x,y:(int((x-x0)*S),int((y-y0)*S)); skin=tuple(int(v) for v in fr[int(cy+r*2.0),int(cx)]); q=int(r*S)
    cv2.circle(a,X(cx,cy),int(q*1.30),skin,-1,cv2.LINE_AA); e=a.copy(); cv2.ellipse(e,X(cx,cy),(int(q*1.06),int(q*.96)),0,0,360,(250,250,248),-1,cv2.LINE_AA); cv2.circle(e,X(cx-r*.22,cy+r*.12),int(q*.66),(22,20,22),-1,cv2.LINE_AA); cv2.circle(e,X(cx-r*.44,cy-r*.02),int(q*.17),(255,255,255),-1,cv2.LINE_AA)
    lid=X(cx,cy-r*.20)[1]; m=np.zeros(a.shape[:2],np.uint8); cv2.ellipse(m,X(cx,cy),(int(q*1.06),int(q*.96)),0,0,360,255,-1,cv2.LINE_AA); m[:lid]=0; w=(m/255.)[...,None]; a=(a*(1-w)+e*w).astype(np.uint8)
    cv2.line(a,X(cx-r*1.18,cy-r*.16),X(cx+r*1.18,cy-r*.26),(30,27,28),int(q*.24),cv2.LINE_AA); cv2.ellipse(a,X(cx,cy),(int(q*1.06),int(q*.96)),0,8,172,(60,54,52),max(1,int(q*.10)),cv2.LINE_AA); cv2.ellipse(a,X(cx,cy-r*.15),(int(q*1.15),int(q*1.05)),0,205,335,(120,112,108),max(1,int(q*.10)),cv2.LINE_AA)
    fr[y0:y0+2*R,x0:x0+2*R]=cv2.resize(a,(2*R,2*R),interpolation=cv2.INTER_AREA)
eye(fr,864.5,967.3,10.5)
a_=fr[974:1008,490:528]; q_=a_.astype(np.int16); k_=((q_[...,1]-np.maximum(q_[...,0],q_[...,2]))>8).astype(np.uint8); fr[974:1008,490:528]=cv2.inpaint(a_.copy(),cv2.dilate(k_,np.ones((5,5),np.uint8)),3,cv2.INPAINT_TELEA)          # a tiny green fleck next to the laces
fr=D.crisp(fr,.35,1.1); g=np.clip(1-np.arange(H)/820.,0,1)[:,None,None]; fr=(fr*(1-.34*g)).astype(np.uint8); fr=np.ascontiguousarray(fr)
D.E.draw(fr,D.words('Gowy düşdüň!',150,D.YEL,edge=.105),540,372); D.brand(fr,540,1600,1.1)
cv2.imwrite('/home/claude/r28/cover28.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),[1,95]); q=cv2.cvtColor(fr[240:1680],cv2.COLOR_RGB2BGR); cv2.imwrite('/home/claude/r28/chk/cover.jpg',np.hstack([cv2.resize(cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),(540,960),interpolation=cv2.INTER_AREA),cv2.copyMakeBorder(cv2.resize(q,(540,720),interpolation=cv2.INTER_AREA),0,240,20,0,cv2.BORDER_CONSTANT),cv2.copyMakeBorder(cv2.resize(q,(180,240),interpolation=cv2.INTER_AREA),0,720,20,20,cv2.BORDER_CONSTANT)]),[1,92])
