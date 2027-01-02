# what does a recogniser hear in a piece of a clip:  earc.py clip:from-to ...
import sys; sys.path[:0]=['/home/claude/r12/ear']
import numpy as np,soundfile as sf
import ear
for a in sys.argv[1:]:
    n,r=a.split(':'); x,y=map(float,r.split('-')); w,sr=sf.read(f'/home/claude/r29/clips/{n}.wav'); w=w[int(x/24*sr):int(y/24*sr)].mean(1); print(f'{a:16s} level {20*np.log10(np.sqrt((w**2).mean())+1e-9):6.1f}',' | '.join(f'{p} {v:.2f}' for p,v in ear.name(w,sr,6)))
