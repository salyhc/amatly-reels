import sys; sys.path.insert(0,'/home/claude/asr')
from hear import au,hear
import numpy as np
def seg(x,thr=.012,gap=.28,mn=.18):
    w=320; r=np.sqrt(np.convolve(x**2,np.ones(w)/w,'same')[::160]); t=max(thr,.10*np.percentile(r,99)); on=r>t; o=[]; a=None; last=None
    for i,v in enumerate(on):
        if v:
            if a is None: a=i
            last=i
        elif a is not None and (i-last)*.01>gap:
            if (last-a)*.01>mn: o.append((a*.01,last*.01))
            a=None
    if a is not None and (last-a)*.01>mn: o.append((a*.01,last*.01))
    return o
for n in sys.argv[1:]:
    x=au(f'/home/claude/r29/clips/{n}.mp4'); print(f'{n}: ALL {hear(x)}')
    for a,b in seg(x): print(f'    {a:5.2f}-{b:5.2f} {hear(x[int(max(0,a-.08)*16000):int((b+.1)*16000)])}',flush=True)
