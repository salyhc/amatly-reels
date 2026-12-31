# word islands in every clip at 48 steps a second, given in film frames; and what the recogniser hears in each island
import sys; sys.path[:0]=['/home/claude/r26','/home/claude/asr']; from env import env
from hear import au,hear
import numpy as np
W=dict(l.split(':') for l in '''hailA:.1-1.2 1.1-3.0
dealA:.55-1.15 1.25-2.25 2.3-3.0 3.9-4.5 6.5-7.8
closeA:.6-1.55 1.55-2.3 2.65-4.3 5.1-6.2
payA:.1-1.4 1.2-3.0 3.0-4.9
doorA:.4-1.4 1.8-2.75 2.9-3.9
lastA:3.8-5.0 4.8-6.0 5.8-7.0 6.8-8.0'''.split('\n'))
for n in (sys.argv[1:] or W):
    d=env(n,48); x=au(f'/home/claude/r26/clips/{n}.mp4')
    for w in W[n].split():
        a,b=map(float,w.split('-')); i,j=int(a*48),min(len(d),int(b*48)); s=d[i:j]; pk=np.sort(s)[-max(3,len(s)//12):].mean(); on=np.where(s>pk-17)[0]
        print(f'{n:7s} {a:.2f}-{b:.2f}  frames {(i+on[0])/2:.1f} .. {(i+on[-1]+1)/2:.1f}  peak {pk:.0f}  {hear(x[int(max(0,a-.05)*16000):int((b+.05)*16000)])}')
