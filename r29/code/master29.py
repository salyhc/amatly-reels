import os
from music29 import *
import pyloudnorm as pl
run=lambda x,*f: pb.Pedalboard(list(f))(np.asarray(x,np.float32).T,SR).T
G.update(drum=.80,perc=1.15,bass=.80,mus=1.05,lead=1.05,fx=1.15,amb=1.5,radio=1.5,verb=.34,vox=1.75)
mix=sum(G[k]*v for k,v in stems.items())
mix=run(mix,pb.HighpassFilter(42),pb.LowShelfFilter(110,-1.5),pb.PeakFilter(1500,1.0,.7),pb.HighShelfFilter(5200,1.5),pb.Compressor(-14,1.7,14,130))
m=pl.Meter(SR); 
from scipy.ndimage import minimum_filter1d,uniform_filter1d
def lim(x,g,thr=10**(-2.0/20),look=.004):   # look-ahead limiter that also catches peaks between samples
    x=x*g; up=np.abs(resample_poly(x,4,1,axis=0)).max(1); n=len(x); pk=up[:n*4].reshape(n,4).max(1); w=int(look*SR)|1
    gr=np.minimum(1,thr/np.maximum(pk,1e-6)); gr=minimum_filter1d(gr,2*w+1); 
    rel=np.exp(-1/(.06*SR)); from scipy.signal import lfilter
    e=1-gr; o=np.empty(n); c=0.
    for i in range(n): c=e[i] if e[i]>c else c*rel; o[i]=c
    return x*(1-uniform_filter1d(o,w))[:,None]
lo,hi=.2,8.
for _ in range(11):
    g=math.sqrt(lo*hi); y=lim(mix,g); L_=m.integrated_loudness(y.astype(np.float64)); lo,hi=(g,hi) if L_<-14 else (lo,g)
y=lim(mix,g); f=int(.004*SR); y[-f:]*=np.linspace(1,0,f)[:,None]
up=resample_poly(y,4,1,axis=0); tp=20*np.log10(np.abs(up).max())
if tp>-1.: y*=10**((-1.0-tp)/20)
wavfile.write(os.environ.get('OUT','music.wav'),SR,(np.clip(y,-1,1)*32767).astype(np.int16)); print('LUFS %.2f  true peak %.2f dB  gain %.2f'%(m.integrated_loudness(y.astype(np.float64)),20*np.log10(np.abs(resample_poly(y,4,1,axis=0)).max()),g))
np.savez('/home/claude/r29/stems.npz',**{k:(G[k]*v).astype(np.float32) for k,v in stems.items() if k in ('fx','vox')},music=sum(G[k]*stems[k] for k in ('drum','perc','bass','mus','lead','verb')).astype(np.float32))
if __name__=='__main__':
    lv=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9)
    for a,b in zip([s[0] for s in SH],[s[0] for s in SH][1:]+['end']):
        i,j=int(T0[a]/24*SR),int(T0[b]/24*SR); mu=sum(G[k]*stems[k][i:j] for k in ('drum','perc','bass','mus','lead','verb')); print(a.ljust(3),'voice %6.1f'%lv(G['vox']*stems['vox'][i:j]),' music %6.1f'%lv(mu),' film %6.1f'%lv(G['amb']*stems['amb'][i:j]),' fx %6.1f'%lv(G['fx']*stems['fx'][i:j]),' total %6.1f'%lv(y[i:j]),' max %5.2f'%np.abs(y[i:j]).max())
