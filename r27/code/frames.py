# first pictures for the film: crops of the 2K paintings, 1080x1920
import cv2
CR={'fly':(1.,.5,.5),'alem':(1.,.5,.5),'walk':(1.13,.50,.60),'eve':(1.,.5,.5),'night':(1.,.5,.5),'snow':(1.,.5,.5),'yard':(1.09,.55,.60),'lamp':(1.,.5,.5),'back':(1.10,.55,.42),'end':(1.,.5,.5),'hand':(1.50,.505,.50),'hand2':(1.68,.505,.50)}
for n,(z,cx,cy) in CR.items():
    a=cv2.imread(f'src/t_{n}.jpg'); H,W=a.shape[:2]; w,h=W/z,H/z; x=min(max(0,cx*W-w/2),W-w); y=min(max(0,cy*H-h/2),H-h)
    b=a[int(round(y)):int(round(y+h)),int(round(x)):int(round(x+w))]; cv2.imwrite(f'ref/f_{n}.jpg',cv2.resize(b,(1080,1920),interpolation=cv2.INTER_AREA if b.shape[1]>1080 else cv2.INTER_LANCZOS4),[1,95]); print(n,b.shape)
