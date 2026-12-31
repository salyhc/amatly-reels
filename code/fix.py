import cv2,numpy as np
# boulevard: houses brighter and a little warmer, exactly inside the house mask of the 3D model
n='14_Boulevard_day'; im=cv2.imread(f'out/{n}.png').astype(np.float32)/255; m=cv2.resize(cv2.imread('mask_day.png',0),(2160,3840),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255; m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
b=np.power(im,.76)*np.array([.955,1.0,1.03],np.float32); b=(b-.5)*1.06+.52; im=im*(1-m)+np.clip(b,0,1)*m; cv2.imwrite(f'out/{n}.png',(np.clip(im,0,1)*255).astype(np.uint8))
# footpath: the one dark car far away becomes white (a copy of its white neighbour)
n='05_Footpath_day'; im=cv2.imread(f'out/{n}.png').astype(np.float32); x0,y0,x1,y1=1026,2299,1074,2336; src=im[y0:y1,x0:x1]; k=1.10; s=cv2.resize(src,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); h,w=s.shape[:2]; X,Y=946,2336-h+2
yy,xx=np.mgrid[0:h,0:w]; a=np.clip(np.minimum.reduce([xx,w-1-xx,(yy)*1.,(h-1-yy)*1.])/4.,0,1)[...,None]; im[Y:Y+h,X:X+w]=im[Y:Y+h,X:X+w]*(1-a)+s*a; cv2.imwrite(f'out/{n}.png',np.clip(im,0,255).astype(np.uint8))
# yard: small sign on the front of the car away
for n in ('12_House_yard_day','13_House_yard_evening'):
    im=cv2.imread(f'out/{n}.png').astype(np.float32); cx,cy=(1450,2971) if n[:2]=='12' else (1451,2971); r=12; d=24
    P=im[cy-r+1:cy+r+1,cx-r+d:cx+r+d].copy(); yy,xx=np.mgrid[-r:r,-r:r]; a=np.clip((r-np.maximum(abs(xx),abs(yy)*1.0))/4.,0,1)[...,None]; im[cy-r:cy+r,cx-r:cx+r]=im[cy-r:cy+r,cx-r:cx+r]*(1-a)+P*a; cv2.imwrite(f'out/{n}.png',np.clip(im,0,255).astype(np.uint8))
for n in ('14_Boulevard_day','05_Footpath_day','12_House_yard_day','13_House_yard_evening'): cv2.imwrite(f'out/{n}.jpg',cv2.imread(f'out/{n}.png'),[cv2.IMWRITE_JPEG_QUALITY,95])
A=cv2.imread('out/05_Footpath_day.png')[2250:2370,900:1140]; Bq=cv2.imread('out/12_House_yard_day.png')[2900:3020,1380:1620]; C=cv2.imread('out/13_House_yard_evening.png')[2900:3020,1380:1620]
cv2.imwrite('c4.jpg',np.vstack([cv2.resize(q,(1200,600),interpolation=cv2.INTER_LANCZOS4) for q in (A,Bq,C)]),[cv2.IMWRITE_JPEG_QUALITY,93]); cv2.imwrite('c5.jpg',cv2.resize(cv2.imread('out/14_Boulevard_day.png'),(810,1440),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,93])
