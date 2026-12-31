import sys; sys.path[:0]=['/home/claude/r12/ear','/home/claude/r26']; import numpy as np,soundfile as sf
from ear import name
from tl26 import *
z=np.load('/home/claude/r26/stems.npz'); fx=z['fx']; m,r=sf.read('/home/claude/r26/music26.wav'); SR=r
def say(t,a,b):
    x=fx[int(a/24*SR):int(b/24*SR)]; y=m[int(a/24*SR):int(b/24*SR)]
    print(f'{t:18s} fx {20*np.log10(np.abs(x).max()+1e-9):6.1f} dB',name(x/np.abs(x).max()*.5,SR) if np.abs(x).max()>1e-4 else '-', '| mix',name(y,SR),flush=True)
t=T0
for n,a,b in (('start',0,14),('stamp',SOLD-3,SOLD+20),('living room',t['D1']-2,t['D1']+20),('munch',t['E2']+10,t['E2']+30),('balcony door',t['F1']-2,t['F1']+20),('fireworks 1',t['G1']-1,t['G1']+24),('fireworks 2',t['G1']+28,t['G1']+52),('mum',t['G2']+4,t['G2']+30),('meter',METER-2,METER+24),('end',CARD+10,CARD+40)): say(n,a,b)
