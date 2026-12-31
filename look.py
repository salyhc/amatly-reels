# look.py OUT clip from to step [width] [cols]: frames of a clip with their numbers and a light grid (quarters across, sixths down)
import cv2,numpy as np,sys
o,n,a,b,s=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:6]); W=int(sys.argv[6]) if len(sys.argv)>6 else 230; c=int(sys.argv[7]) if len(sys.argv)>7 else 8; H=W*16//9
cap=cv2.VideoCapture(f'clips/{n}.mp4'); F=[]
while 1:
    ok,f=cap.read()
    if not ok: break
    F.append(f)
L=[]
for i in range(a,min(b,len(F)),s):
    f=cv2.resize(F[i],(W,H),interpolation=cv2.INTER_AREA)
    for k in range(1,6): cv2.line(f,(0,H*k//6),(5,H*k//6),(0,255,255),1); cv2.line(f,(W-5,H*k//6),(W,H*k//6),(0,255,255),1)
    for k in range(1,4): cv2.line(f,(W*k//4,0),(W*k//4,5),(0,255,255),1)
    cv2.putText(f,f'{i}',(6,18),0,.55,(0,0,0),3,cv2.LINE_AA); cv2.putText(f,f'{i}',(6,18),0,.55,(0,255,255),1,cv2.LINE_AA); L.append(f)
L+=[np.zeros_like(L[0])]*((-len(L))%c); cv2.imwrite(o,np.vstack([np.hstack(L[r:r+c]) for r in range(0,len(L),c)]),[1,86]); print(n,len(F),'frames')
