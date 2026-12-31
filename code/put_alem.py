# the exact Alem centre from the 3D model, in the colours of the painting around it
import cv2,numpy as np
from scipy.ndimage import distance_transform_edt as edt
W,H=2160,3840
def poly(x): return np.stack([np.ones_like(x[...,0]),x[...,0],x[...,1],x[...,2]],-1)
def fit(src,dst,keep): X=poly(src[keep].astype(np.float32)/255); Y=dst[keep].astype(np.float32)/255; A=X.T@X+np.eye(X.shape[1])*len(X)*2e-4; return np.linalg.solve(A,X.T@Y)
def use(src,C): return np.clip(poly(src.astype(np.float32)/255)@C,0,1)*255
def run(paint,layout,out,circle,lift=1.0,white=(236,246,252)):
    P=cv2.imread(paint); L=cv2.imread(layout); a=np.load('alm_flight.npy'); d=np.load('dep_flight.npy'); m=cv2.resize(((a>0)&(np.abs(a-d)<.6)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); m=(m>.5)
    cx,cy,r=circle; yy,xx=np.mgrid[0:H,0:W]; spill=((xx-cx)**2+(yy-cy)**2<r*r); R=(m|spill); box=(slice(1000,1960),slice(0,860)); near=np.zeros((H,W),bool); near[box]=True; keep=near&(~cv2.dilate(R.astype(np.uint8),np.ones((25,25),np.uint8)).astype(bool)); 
    Lb=cv2.GaussianBlur(L,(0,0),3); Pb=cv2.GaussianBlur(P,(0,0),3); idx=np.flatnonzero(keep.ravel())[::7]; k=np.zeros(H*W,bool); k[idx]=True; C=fit(Lb,Pb,k.reshape(H,W)); T=use(L,C)
    # the marble of the building as bright as the marble of the painting
    B=L.astype(np.float32)/255; lum=B.max(2,keepdims=True); hi=np.percentile(B[m].max(1),92); w=np.array(white,np.float32)/255; ref=np.percentile(B[m][B[m].max(1)>hi*.97],50,axis=0); gain=w/ref; sat=(B.max(2)-B.min(2))/(B.max(2)+1e-3); mar=np.clip((.24-sat)/.10,0,1)[...,None]; G=B*(gain*mar+(1-mar)*lift); G=np.clip(G,0,1); T2=np.where(m[...,None],G*255,T); f=np.clip(edt(R)/3.0,0,1)[...,None]; f=np.where(R[...,None],f,0); o=P*(1-f)+T2*f; o=np.clip(o,0,255).astype(np.uint8); cv2.imwrite(out,o); return o
if __name__=='__main__':
    o=run('raw/flight2_day_r.jpg','L_flight_ink.jpg','raw/flight2_day_c.png',(373,1388,172),1.06); cv2.imwrite('c6.jpg',np.hstack([o[1080:1880,0:900]]),[cv2.IMWRITE_JPEG_QUALITY,93])
