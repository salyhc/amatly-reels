import sys; sys.path[:0]=['/home/claude/r26','/home/claude/asr']; from hear import au,hear
from tl26 import SAY,at_
import numpy as np
f=sys.argv[1]; x=au(f)
for s,w,a,b,t in SAY:
    p,q=at_(s,a)/24-.18,at_(s,b)/24+.22; y=x[int(max(0,p)*16000):int(q*16000)]; print(f'{s:3s}{w} {p:5.2f}-{q:5.2f}  {t.replace(chr(10)," "):32s} -> {hear(y)}')
