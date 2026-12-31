import cv2,sys,numpy as np
# python3 cuts.py film.mp4 out.jpg start f1,f2,... width cols
v,o,off,fs,w,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),[int(x) for x in sys.argv[4].split(',')],int(sys.argv[5]),int(sys.argv[6])
cap=cv2.VideoCapture(v); L=[]; want={f-off for f in fs}; got={}; i=0
while want:
    ok,im=cap.read()
    if not ok: break
    if i in want: got[i]=im; want.discard(i)
    i+=1
h=w*16//9
for f in fs:
    im=cv2.resize(got[f-off],(w,h),interpolation=cv2.INTER_AREA); cv2.putText(im,str(f),(6,h-10),cv2.FONT_HERSHEY_SIMPLEX,.6,(0,255,255),2); L.append(im)
while len(L)%c: L.append(np.zeros_like(L[0]))
cv2.imwrite(o,np.vstack([np.hstack(L[k:k+c]) for k in range(0,len(L),c)]),[cv2.IMWRITE_JPEG_QUALITY,88])
