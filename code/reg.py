# brings a painting exactly over the 3D layout (small stretch / shift of the drawing tool taken out)
import cv2,numpy as np
def edges(g):
    g=cv2.GaussianBlur(g.astype(np.float32),(0,0),1.2); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); m=np.sqrt(gx*gx+gy*gy); m=m/(cv2.GaussianBlur(m,(0,0),25)+4); return cv2.GaussianBlur(np.clip(m,0,3),(0,0),1.0)
def register(paint,layout,size=(2160,3840),warp=True,verbose=True):
    W,H=size; a=cv2.resize(paint,(W,H),interpolation=cv2.INTER_LANCZOS4); s=1/3; A=edges(cv2.cvtColor(cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)); L=edges(cv2.cvtColor(cv2.resize(layout,(int(W*s),int(H*s)),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY)); A,L=A[:L.shape[0],:L.shape[1]],L[:A.shape[0],:A.shape[1]]
    M=np.eye(2,3,dtype=np.float32); c0=float(np.corrcoef(A.ravel(),L.ravel())[0,1]); cc,M=cv2.findTransformECC(L,A,M,cv2.MOTION_AFFINE,(cv2.TERM_CRITERIA_EPS|cv2.TERM_CRITERIA_COUNT,300,1e-7),None,5); M2=M.copy(); M2[:,2]/=s
    if verbose: print('match before',round(c0,3),'after',round(float(cc),3),'move',np.round(M2,4).tolist())
    return cv2.warpAffine(a,M2,(W,H),flags=cv2.INTER_LANCZOS4|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT_101) if warp else M2
if __name__=='__main__':
    import sys; o=register(cv2.imread(sys.argv[1]),cv2.imread(sys.argv[2])); cv2.imwrite(sys.argv[3],o,[cv2.IMWRITE_JPEG_QUALITY,97])
