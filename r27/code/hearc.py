import sys; sys.path.insert(0,'/home/claude/asr'); from hear import au,hear
import numpy as np
from scipy.signal import butter,sosfiltfilt
for n in sys.argv[1:]:
    x=au(f'/home/claude/r27/clips/{n}.wav'); y=sosfiltfilt(butter(4,[250,3800],'bandpass',fs=16000,output='sos'),x); h=160; r=np.array([np.sqrt((y[i*h:(i+1)*h]**2).mean())+1e-6 for i in range(len(y)//h)]); d=20*np.log10(r)+60; on=d>d.max()-20
    print(n,round(len(x)/16000,2),'all:',hear(x),flush=True); I=[]; i=0
    while i<len(on):
        if on[i]:
            j=i
            while j<len(on) and on[j:j+22].any(): j+=1
            if j-i>14: I.append((i,j))
            i=j
        else: i+=1
    for a,b in I: print('   %.2f-%.2f'%(a/100,b/100),hear(x[max(0,int((a/100-.08)*16000)):int((b/100+.1)*16000)]),flush=True)
