# time slices: one row of the picture for every film frame under each other: straight vertical lines = calm, broken lines = flicker.  flick.py out.png clip:from-to:y:x0-x1 ...
import sys,cv2,numpy as np,os
R='/home/claude/r29/'; rows=[]
for a in sys.argv[2:]:
    c,r,y,x=a.split(':'); i0,i1=map(int,r.split('-')); y=int(y); x0,x1=map(int,x.split('-')); P=[]
    for d in ('hi','hd'):
        L=[cv2.imread(f'{R}{d}/{c}/{i:03d}.jpg') for i in range(i0,i1+1)]; L=[q for q in L if q is not None]; P.append(np.vstack([np.repeat(q[y:y+1,x0:x1],8,0) for q in L])); g=np.array([cv2.cvtColor(q[y-60:y+60,x0:x1],cv2.COLOR_BGR2GRAY).astype(np.float32) for q in L]); h=np.array([q-cv2.GaussianBlur(q,(0,0),3) for q in g]); print(a,d,'fine detail %.1f'%np.abs(h).mean(),'change per frame %.2f'%np.abs(np.diff(h,axis=0)).mean())
    m=min(len(p) for p in P); rows.append(np.hstack([P[0][:m],np.zeros((m,12,3),np.uint8),P[1][:m]]))
w=max(r.shape[1] for r in rows); cv2.imwrite(sys.argv[1],np.vstack([cv2.copyMakeBorder(r,0,10,0,w-r.shape[1],cv2.BORDER_CONSTANT) for r in rows]))
