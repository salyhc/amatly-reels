# ================================================================== one room, tails run on into the next round
ir=np.random.default_rng(5).normal(size=(int(1.7*SR),2))*np.exp(-tt(1.7)*4.0)[:,None]; ir=np.stack([filt(ir[:,c],[180,5600],'band') for c in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); n=len(wet); W_=filt(wet,140,'high'); verb=np.stack([fftconvolve(W_[:,c],ir[:,c])[:n] for c in (0,1)],1)
L0=int(round(LOOP*SR))
def loop(b): o=b[:L0].copy(); t_=b[L0:L0+min(L0,max(0,len(b)-L0))]; o[:len(t_)]+=t_; return o
stems={k:loop(np.asarray(v)) for k,v in dict(drum=drum,perc=perc,bass=bass,mus=mus,lead=lead,fx=fx,amb=nat,radio=radio,verb=verb,vox=vox).items()}; G=dict.fromkeys(stems,1.)
from scipy.ndimage import uniform_filter1d,maximum_filter1d
e=np.sqrt(np.maximum(0,uniform_filter1d((stems['vox'].mean(1)**2).astype(np.float64),int(.03*SR)))); e=np.clip(e/10**(-27/20),0,1); e=maximum_filter1d(e,int(.16*SR)); e=uniform_filter1d(e,int(.07*SR)); DUCK=1-.70*e
for k in ('drum','perc','bass','mus','lead','verb'): stems[k]=stems[k]*DUCK[:,None]
stems['radio']=stems['radio']*(1-.35*e)[:,None]; stems['fx']=stems['fx']*(1-.44*e)[:,None]; stems['amb']=stems['amb']*(1-.40*e)[:,None]
