# dense.py out.jpg cols width  clip:a-b/st ...
import sys,cv2,numpy as np
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); o=[]
for a in sys.argv[4:]:
    n,r=a.split(':'); r,st=(r.split('/')+['1'])[:2]; x,y=map(int,r.split('-')); c=cv2.VideoCapture(f'/home/claude/r28/clips/{n}.mp4'); i=0
    while 1:
        ok,f=c.read()
        if not ok or i>y: break
        if i>=x and (i-x)%int(st)==0: q=cv2.resize(f,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{n} {i}',(3,14),0,.42,(0,0,255),1,cv2.LINE_AA); o.append(q)
        i+=1
while len(o)%cols: o.append(np.zeros_like(o[0]))
S=np.vstack([np.hstack(o[k:k+cols]) for k in range(0,len(o),cols)]); cv2.imwrite(out,S,[1,86]); print(S.shape)
