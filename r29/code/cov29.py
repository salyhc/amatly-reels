# cover: "Baha düşdi!": the goose falls calmly with its armchair and its tea; everything important inside the 3:4 cut of the profile (y 240..1680)
import sys; sys.path[:0]=['/home/claude/r29']
import ed29 as D,cv2,numpy as np
im=cv2.cvtColor(cv2.imread('/home/claude/r29/src/u29_glide.jpg'),cv2.COLOR_BGR2RGB); W,H=1080,1920; S=im.shape[1]/1080.
z,dy=1.06,238; q=z/S; M=np.float64([[q,0,-(z-1)*540+.5*q-.5],[0,q,dy+.5*q-.5]]); fr=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if q<.9 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
fr=D.crisp(fr,.35,1.1); g=np.clip(1-np.arange(H)/760.,0,1)[:,None,None]; fr=(fr*(1-.26*g)).astype(np.uint8); fr=np.ascontiguousarray(fr)
D.E.draw(fr,D.tagspr('500','',0.),932,812,s=.84,rot=.36,ax=.5,ay=74/(D.TH+80.))
D.E.draw(fr,D.words('Baha düşdi!',158,D.YEL,edge=.105),540,392); D.brand(fr,540,1606,1.12)
cv2.imwrite('/home/claude/r29/cover29.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),[1,95]); q=cv2.cvtColor(fr[240:1680],cv2.COLOR_RGB2BGR); cv2.imwrite('/home/claude/r29/chk/cover.jpg',np.hstack([cv2.resize(cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),(540,960),interpolation=cv2.INTER_AREA),cv2.copyMakeBorder(cv2.resize(q,(540,720),interpolation=cv2.INTER_AREA),0,240,20,0,cv2.BORDER_CONSTANT),cv2.copyMakeBorder(cv2.resize(q,(180,240),interpolation=cv2.INTER_AREA),0,720,20,20,cv2.BORDER_CONSTANT)]),[1,92])
