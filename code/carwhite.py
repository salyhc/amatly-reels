import cv2,numpy as np,sys
def run(n,scene,k=1.55,lo=.17,hi=.40):
    im=cv2.imread(f'keep/{n}.png').astype(np.float32)/255; H,W=im.shape[:2]; m=np.load(f'car_{scene}.npy').astype(np.uint8); m=cv2.dilate(m,np.ones((3,3),np.uint8)); m=cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST).astype(np.float32),(0,0),2.2)[...,None]
    l=im@np.array([.114,.587,.299],np.float32); s=np.clip((l-lo)/(hi-lo),0,1); s=(s*s*(3-2*s))[...,None]; red=np.clip((im[...,2]-im[...,1])/.12,0,1)[...,None]; t=np.clip(np.power(l,.62)*k*.72,0,1)[...,None]*np.array([1.03,1.0,.975],np.float32); w=m*s*(1-red)*.88; o=im*(1-w)+t*w; o=(np.clip(o,0,1)*255).astype(np.uint8); cv2.imwrite(f'out/{n}.png',o); cv2.imwrite(f'out/{n}.jpg',o,[cv2.IMWRITE_JPEG_QUALITY,95]); return o
if __name__=='__main__':
    o=run('08_From_the_air_night','flight'); b=cv2.imread('keep/08_From_the_air_night.png'); f=lambda x,y0,y1,x0,x1:cv2.resize(x[y0:y1,x0:x1],(800,600),interpolation=cv2.INTER_LANCZOS4); cv2.imwrite('c4.jpg',np.vstack([np.hstack([f(b,2800,3520,1100,2060),f(o,2800,3520,1100,2060)]),np.hstack([f(b,2260,2980,820,1780),f(o,2260,2980,820,1780)])]),[cv2.IMWRITE_JPEG_QUALITY,93])
