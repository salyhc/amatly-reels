# any picture x2 with the anime model in overlapping pieces; then mixed with the plain enlargement to keep paint texture
import sys,cv2,numpy as np
sys.path.insert(0,'/home/claude/r26/tools')
from fast import Fast
_u=None
def x2(im):
    global _u
    if _u is None: _u=Fast(2)
    H,W=im.shape[:2]; th,tw=1280,720; out=np.zeros((H*2,W*2,3),np.float32); wt=np.zeros((H*2,W*2,1),np.float32)
    ys=sorted({int(round(v)) for v in np.linspace(0,H-th,max(2,int(np.ceil((H-64)/(th-64)))))}); xs=sorted({int(round(v)) for v in np.linspace(0,W-tw,max(2,int(np.ceil((W-64)/(tw-64)))))})
    a=np.minimum(np.arange(tw*2)+1,np.arange(tw*2)[::-1]+1).clip(0,64)/64.; b=np.minimum(np.arange(th*2)+1,np.arange(th*2)[::-1]+1).clip(0,64)/64.; m=(b[:,None]*a[None,:])[...,None].astype(np.float32)
    for y in ys:
        for x in xs:
            g=_u(im[y:y+th,x:x+tw]).astype(np.float32); out[y*2:(y+th)*2,x*2:(x+tw)*2]+=g*m; wt[y*2:(y+th)*2,x*2:(x+tw)*2]+=m
    return np.clip(out/wt,0,255).astype(np.uint8)
if __name__=='__main__':
    import time; t=time.time(); im=cv2.imread(sys.argv[1]); g=x2(im); print(g.shape,round(time.time()-t,1),'s'); cv2.imwrite(sys.argv[2],g,[cv2.IMWRITE_JPEG_QUALITY,95])
