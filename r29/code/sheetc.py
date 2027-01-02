# sheetc.py out.jpg step width clip ...   contact sheet, one row per clip
import sys,cv2,numpy as np
out,st,w=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); rows=[]
for n in sys.argv[4:]:
    c=cv2.VideoCapture(f'/home/claude/r29/clips/{n}.mp4'); o=[]; i=0; nx=0
    while 1:
        ok,f=c.read()
        if not ok: break
        if i>=nx: q=cv2.resize(f,(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(q,f'{n} {i}' if not o else str(i),(3,14),0,.45,(0,0,255),1,cv2.LINE_AA); o.append(q); nx+=st
        i+=1
    rows.append(np.hstack(o))
W=max(r.shape[1] for r in rows); rows=[cv2.copyMakeBorder(r,0,0,0,W-r.shape[1],cv2.BORDER_CONSTANT) for r in rows]
cv2.imwrite(out,np.vstack(rows),[1,86]); print(out,np.vstack(rows).shape)
