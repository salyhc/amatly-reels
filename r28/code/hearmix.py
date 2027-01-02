import sys; sys.path[:0]=['/home/claude/r28','/home/claude/asr']
from hear import au,hear
import numpy as np,soundfile as sf
from scipy.signal import resample_poly
from tl28 import *
from pitch import f0
Z=np.load('/home/claude/r28/stems.npz'); v=Z['vox'].mean(1).astype(np.float64); x,r=sf.read('/home/claude/r28/music28.wav'); m=x.mean(1)
a16=lambda y:resample_poly(y,1,3).astype(np.float32)
sel=sys.argv[1:]
for s,w,a,b,t in SAY+[(f'w{j}','O',q[0],q[1],q[3]) for j,q in enumerate(SLO)]:
    if sel and s not in sel: continue
    i,j=(at_(s,a)-3)/24,(at_(s,b)+4)/24; q=lambda y:y[int(max(0,i)*48000):int(j*48000)]; f=f0(q(v),48000)
    print(f'{s:3s}{w} {f[0]:4.0f} Hz | mix: {hear(a16(q(m)))} | voice: {hear(a16(q(v)))} | {t.replace(chr(10)," ")}',flush=True)
