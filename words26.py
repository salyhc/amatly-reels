import sys; sys.path[:0]=['/home/claude/r26','/home/claude/asr']; from env import env
from hear import au,hear
import numpy as np,soundfile as sf
from pitch import f0
W=dict(l.split(':') for l in '''softA:.3-3.9
softB:.3-3.9
homeA:.95-1.9 1.9-3.9 4.2-6.1
homeB:1.0-1.95 1.95-4.0 4.7-6.4
saladA:1.1-2.3
saladB:1.3-2.4
balconyA:.02-1.5 1.95-3.6 4.6-5.5 5.8-7.5
balconyB:.02-1.3 2.1-3.6 4.3-5.1 5.7-7.2
feastA:1.3-3.8 4.0-6.3
feastB:.1-2.5 3.0-5.2 5.25-6.9'''.split('\n'))
for n in (sys.argv[1:] or W):
    d=env(n,48); x=au(f'/home/claude/r26/clips/{n}.mp4'); y,r=sf.read(f'clips/{n}.wav')
    for w in W[n].split():
        a,b=map(float,w.split('-')); i,j=int(a*48),min(len(d),int(b*48)); s=d[i:j]; pk=np.sort(s)[-max(3,len(s)//12):].mean(); on=np.where(s>pk-17)[0]; f,m,q=f0(y[int(a*r):int(b*r)].mean(1),r); z=y[int(a*r):int(b*r)].mean(1)
        print(f'{n:8s} {a:.2f}-{b:.2f}  frames {(i+on[0])/2:5.1f} .. {(i+on[-1]+1)/2:5.1f}  {f:4.0f} Hz {q}  {20*np.log10(np.sqrt((z**2).mean())+1e-9):5.1f} dB  {hear(x[int(max(0,a-.05)*16000):int((b+.05)*16000)])}',flush=True)
