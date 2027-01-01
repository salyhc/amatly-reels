# cover: the two snowmen; everything important inside the 3:4 cut of the profile (y 240..1680)
import sys; sys.path[:0]=['/home/claude/r27']
import ed27 as D,cv2,numpy as np
im=cv2.cvtColor(cv2.imread('/home/claude/r27/src/t_snow.jpg'),cv2.COLOR_BGR2RGB); W,H=1080,1920
z=1.09; w,h=1512/z,2688/z; x0=(1512-w)*.42; y0=0; b=im[int(y0):int(y0+h),int(x0):int(x0+w)]; fr=cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA)
fr=D.crisp(fr,.35,1.1); g=np.clip(1-np.arange(H)/760.,0,1)[:,None,None]; fr=(fr*(1-.42*g)).astype(np.uint8); fr=np.ascontiguousarray(fr)
D.E.draw(fr,D.words('Merkeze',146,D.WHITE),540,322); D.E.draw(fr,D.words('5 minut?!',200,D.YEL,edge=.105),540,486)
D.brand(fr,540,1600,1.15)
cv2.imwrite('/home/claude/r27/cover27.jpg',cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),[1,95]); q=cv2.cvtColor(fr[240:1680],cv2.COLOR_RGB2BGR); cv2.imwrite('/home/claude/r27/chk/cover.jpg',np.hstack([cv2.resize(cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),(540,960),interpolation=cv2.INTER_AREA),cv2.copyMakeBorder(cv2.resize(q,(540,720),interpolation=cv2.INTER_AREA),0,240,20,0,cv2.BORDER_CONSTANT),cv2.copyMakeBorder(cv2.resize(q,(180,240),interpolation=cv2.INTER_AREA),0,720,20,20,cv2.BORDER_CONSTANT)]),[1,92])
