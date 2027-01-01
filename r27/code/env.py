import sys; sys.path.insert(0,'/home/claude/asr'); from hear import au
import numpy as np
from scipy.signal import butter,sosfiltfilt
def env(n,q=48):
    x=au(f'/home/claude/r27/clips/{n}.mp4'); y=sosfiltfilt(butter(4,[180,5200],'bandpass',fs=16000,output='sos'),x); h=16000//q
    r=np.array([np.sqrt((y[i*h:(i+1)*h]**2).mean())+1e-6 for i in range(len(y)//h)]); return 20*np.log10(r)+60
if __name__=='__main__':
    for n in sys.argv[1:]:
        d=env(n,24); print(n,len(d))
        for s in range(0,len(d),24): print(f'  {s:3d}',' '.join(f'{int(round(v)):3d}' for v in d[s:s+24]))
