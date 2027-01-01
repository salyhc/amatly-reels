# sheet.py NAME [step] : contact sheet of a clip with frame numbers
import cv2,sys,numpy as np
for a in sys.argv[1:]:
    n,_,r=a.partition(':'); st=int(r or 12); c=cv2.VideoCapture(f'/home/claude/r27/clips/{n}.mp4'); o=[]; i=0
    while 1:
        ok,f=c.read()
        if not ok: break
        if i%st==0: g=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); cv2.putText(g,str(i),(5,20),0,.6,(0,255,255),2); o.append(g)
        i+=1
    k=7; rows=[np.hstack(o[j:j+k]+[np.zeros_like(o[0])]*(k-len(o[j:j+k]))) for j in range(0,len(o),k)]; cv2.imwrite(f'/home/claude/r27/chk/s_{n}.jpg',np.vstack(rows),[1,86]); print(n,i,'frames')
