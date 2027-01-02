import soundfile as sf,numpy as np
from scipy.signal import butter,sosfiltfilt
def f0(y,r,lo=55,hi=420):
    y=sosfiltfilt(butter(3,[60,900],'bandpass',fs=r,output='sos'),y); n=int(.045*r); h=int(.01*r); O=[]; e=[]
    for i in range(0,len(y)-2*n,h):
        w=y[i:i+2*n]; w=w-w.mean(); p=(w**2).mean(); a=np.correlate(w,w,'full')[len(w)-1:]; a/=a[0]+1e-9; k0,k1=int(r/hi),min(len(a)-1,int(r/lo)); k=k0+np.argmax(a[k0:k1]); O.append((r/k,a[k])); e.append(p)
    e=np.array(e); O=np.array(O); m=(e>np.percentile(e,45))&(O[:,1]>.42); return np.median(O[m,0]) if m.sum()>4 else 0,int(m.sum()),np.percentile(O[m,0],[15,85]).round() if m.sum()>4 else 0
if __name__=='__main__':
    from tl29 import SAY,CL
    R={}
    for s,w,a,b,t in SAY:
        c=CL[s][0] or 'dealA'; x,r=sf.read(f'clips/{c}.wav'); y=x[int(a/24*r):int(b/24*r)].mean(1); v=f0(y,r); lv=20*np.log10(np.sqrt((y**2).mean())); print(f'{s:3s}{w} {v[0]:6.0f} Hz {str(v[2]):14s} n{v[1]:3d} level {lv:6.1f}  {t!r}')
