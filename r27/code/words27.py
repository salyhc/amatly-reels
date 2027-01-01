import sys; sys.path[:0]=['/home/claude/r27','/home/claude/asr']; from env import env
from hear import au,hear
import numpy as np,soundfile as sf
from pitch import f0
W=dict(l.split(':') for l in '''flyA:1.2-3.0 3.45-4.95
alemB:.6-1.35 2.0-2.6 2.8-3.75
walkA:.65-1.5 2.2-2.85
walkB:.2-1.05 1.75-2.75
eveA:1.3-1.95 2.8-3.75
eveB:1.5-2.15 2.9-3.7
nightA:.1-1.1 2.0-3.1
nightB:.5-1.8 2.4-3.1
snowA:1.4-2.05 2.3-2.9
yardA:.0-.55 1.05-2.3 3.2-4.1 4.55-6.1
lampB:1.4-2.1 2.25-3.4 5.4-6.0
backA:1.45-2.9
backB:1.5-3.0
endA:.15-1.25 1.7-2.4 3.3-5.1
endB:.45-1.6 2.0-2.75 3.3-5.1'''.split('\n'))
for n in (sys.argv[1:] or W):
    d=env(n,48); y,r=sf.read(f'clips/{n}.wav')
    for w in W[n].split():
        a,b=map(float,w.split('-')); i,j=int(a*48),min(len(d),int(b*48)); s=d[i:j]; pk=np.sort(s)[-max(3,len(s)//12):].mean(); on=np.where(s>pk-17)[0]; f,m,q=f0(y[int(a*r):int(b*r)].mean(1),r); z=y[int(a*r):int(b*r)].mean(1)
        print(f'{n:8s} {a:.2f}-{b:.2f}  frames {(i+on[0])/2:5.1f} .. {(i+on[-1]+1)/2:5.1f}  {f:4.0f} Hz {q}  {20*np.log10(np.sqrt((z**2).mean())+1e-9):5.1f} dB',flush=True)
