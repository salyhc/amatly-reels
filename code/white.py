# marble whiter, only on houses: found with the 3D model (higher than 2.5 m, no green)
import cv2,numpy as np,json
W,H=2160,3840
def mask(scene,layout,ymin=2.5):
    d=np.load(f'dep_{scene}.npy'); J=json.load(open(f'dep_{scene}.json')); P=np.array(J['P']).reshape(4,4).T; M=np.array(J['M']).reshape(4,4).T; h,w=d.shape; U,V=np.meshgrid((np.arange(w)+.5)/w*2-1,1-(np.arange(h)+.5)/h*2); y=((U+P[0,2])*d/P[0,0])*M[1,0]+((V+P[1,2])*d/P[1,1])*M[1,1]-d*M[1,2]+M[1,3]
    L=cv2.resize(cv2.imread(layout),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; b,g,r=L[...,0],L[...,1],L[...,2]; green=(g>r*1.02)&(g>b*1.05); sat=(L.max(2)-L.min(2))/(L.max(2)+.02); far=d<2600
    m=((d>0)&(y>ymin)&(~green)&far).astype(np.float32); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); return cv2.GaussianBlur(cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR),(0,0),1.8)[...,None]
def whiten(im,m,amount=.55,lift=1.04):
    f=im.astype(np.float32)/255; l=f@np.array([.114,.587,.299],np.float32); hi=np.clip((l-.28)/.35,0,1)[...,None]; warm=np.clip((f[...,2]-f[...,0])/.10,0,1)[...,None]; t=l[...,None]*np.array([1.012,1.0,.996],np.float32); g=f+(t-f)*amount*warm; g=g*(1+(lift-1)*hi); return (np.clip(f*(1-m*hi)+g*(m*hi),0,1)*255).astype(np.uint8)
