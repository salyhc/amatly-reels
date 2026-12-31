import sys; sys.path[:0]=['/home/claude/r12/ear']; import numpy as np,soundfile as sf
from ear import name
for n,a,b in (('saladB',53,100),('saladB',68,98),('saladA',55,110),('homeA',0,26),('homeA',88,104),('balconyA',28,51),('balconyA',80,114),('balconyB',84,107),('balconyB',118,142),('lastB',30,78),('lastB',78,119),('handA',14,56),('flyA',56,79),('talkA',52,82),('talkB',30,69),('feastA',0,36),('feastA',88,101),('softA',0,48),('softA',86,96)):
    x,r=sf.read(f'clips/{n}.wav'); x=x[int(a/24*r):int(b/24*r)]; p=np.abs(x).max(); print(f'{n:9s}{a:4d}-{b:4d} rms {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f} peak {20*np.log10(p+1e-9):6.1f}',name(x/p*.5,r),flush=True)
