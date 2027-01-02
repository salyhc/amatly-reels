# "Taksi": dutar, jaw harp, big drums, sleigh bells, strings. 24 frames a second, 144 beats a minute.
import sys; sys.path[:0]=['/home/claude/r29','/home/claude/r12/ear','/home/claude/r9']
exec(open('/home/claude/r9/music10.py').read().split('# ==================================================================')[0])
import json,glob,soundfile as sf
_m=open('/home/claude/r12/music13.py').read(); exec(_m[_m.index("SD='/home/claude"):_m.index("from snore import")])
from tl29 import *
from scipy.signal import butter,sosfiltfilt,resample_poly
F=lambda i:i/24.; LOOP=END/24.; B=60/120.; sw=B*.60; S=B/4; vox,nat,radio=zeros(),zeros(),zeros(); t0=T0
_w={}
def src(k):
    if k not in _w: x,r=sf.read(f'/home/claude/r29/clips/{k}.wav',always_2d=True); assert r==SR; _w[k]=np.stack([filt(x[:,c],80,'high') for c in (0,1)],1)
    return _w[k]
def cut(k,a,b,fi=.012,fo=.03):   # a piece of a clip's own sound, clip frames a..b
    x=src(k)[int(a/24*SR):int(b/24*SR)].copy(); i,j=max(1,int(fi*SR)),max(1,int(fo*SR)); e=np.ones(len(x)); e[:i]*=np.linspace(0,1,i); e[-j:]*=np.linspace(1,0,j); return x*e[:,None]
def line(sh,who,a,b,w,semi=0.,db=-16.5,fi=.02,fo=.05,air=1.5):       # a spoken line: clip frames a..b, the words are in w; every line equally loud, the goose always equally deep
    k=SRC.get(sh,CL[sh][0] or 'meter'); x=cut(k,a,b,fi,fo)
    if abs(semi)>.05: x=pb.Pedalboard([pb.PitchShift(semitones=semi)])(x.astype(np.float32).T,SR).T
    s=x[int((w[0]-a)/24*SR):int((w[1]-a)/24*SR)]; g=10**(db/20)/np.sqrt((s.mean(1)**2).mean())
    fx_=[pb.LowShelfFilter(150,2.5),pb.PeakFilter(420,-1.5,.9),pb.PeakFilter(2600,3.0,.8),pb.HighShelfFilter(7000,air)] if who=='G' else [pb.PeakFilter(260,-1.5,.9),pb.PeakFilter(3000,2.6,.8),pb.HighShelfFilter(7500,air)]
    y=pb.Pedalboard(fx_+[pb.Compressor(db+3,2.8,4,90)])((x*g).astype(np.float32).T,SR).T; add(vox,np.tanh(y*.9)/.9,F(at_(sh,a)),1.)
def own(sh,a,b,g,fi=.03,fo=.05,lp=None):
    x=cut(CL[sh][0],a,b,fi,fo); x=np.stack([filt(x[:,c],lp) for c in (0,1)],1) if lp else x; add(nat,x,F(at_(sh,a)),g)
def street(sh,a,b,g):              # the quiet evening street, from another scene
    x=cut('two',59,85,.10,.10); q=t0[sh]+a
    while q<t0[sh]+b: n=min(26,t0[sh]+b-q); add(nat,cut('two',59,59+n,.10,.10) if n>5 else 0*x[:10],F(q),g*1.2); q+=23
def heart(t,g=1.): add(drum,kick(.22,44,92,26,15),t,.55*g); add(drum,kick(.20,42,80,26,18),t+.17,.34*g)
def stop(i,f=.012):              # the band stops dead
    c,f=int(F(i)*SR),int(f*SR)
    for q in (drum,perc,bass,mus,lead): q[c-f:c]*=np.linspace(1,0,f)[:,None]; q[c:]=0
def taiko(ev,g): I(drum,116,[(t,n,v,.5) for t,n,v in ev],g,.16)
def harp(i,m=33,g=.5,d=1.0): y=gopuz(m,d); add(lead,y,F(i),.62*g,.12); add(wet,y,F(i),.30*g)          # gopuz, the Turkmen jaw harp
def trem(ns,a,b,v0,v1,g,rev=.4,step=5):   # low strings that swell
    n=max(1,int(round((b-a)/step))); 
    for m in ns: I(lead,44,[(F(a+k*step),m,v0+(v1-v0)*k/max(1,n-1),step/24.*1.25) for k in range(n)],g,rev)
def tick(i,g=1.,pan=.3): add(perc,click(1650,300,.035,.45),F(i),.42*g,pan); add(wet,click(1650,300,.035,.45),F(i),.10*g)
CHD=[((57,60,64,69),45),((55,59,62,67),43),((53,57,60,65),41),((52,56,59,64),40)]
HM=[(57,57,60,64,69,67,64,60),(59,59,62,67,71,69,67,62),(57,57,60,65,69,67,65,60),(56,56,59,64,68,71,68,64)]
def hunt(i,bar,n=8,g=1.,full=True):
    (c,r),L=CHD[bar%4],HM[bar%4]
    for k in range(n):
        m=L[k]
        for j,(v,up) in enumerate(((.96 if k%4 in (0,3) else .76,False),(.55,True))): dutar(F(i)+k*B/2+j*B/4,(m,r+12),v,.30,.56*g,.82,.10 if j else -.10,.14,up)
        I(lead,45,[(F(i)+k*B/2,m,.62,.12)],.42*g,.15); I(bass,44,[(F(i)+k*B/2,r,.80 if k%4 in (0,3) else .60,.17)],.70*g,.08); I(bass,33,[(F(i)+k*B/2,r,.80 if k%4 in (0,3) else .56,.17)],.62*g)
    taiko([(F(i)+k*S,q,v) for k,q,v in ((0,38,1.),(3,45,.72),(6,45,.82),(8,38,.92),(11,45,.72),(14,45,.86),(15,48,.55)) if k<n*2],1.1*g); dk(54,[(F(i)+k*2*S,(.52,.30)[k%2]) for k in range(n)],.28*g,.1); dk(70,[(F(i)+k*S,(.40,.20,.30,.20)[k%4]) for k in range(n*2)],.20*g)
    if full:
        for k in (0,3,6): I(lead,61,[(F(i)+k*S*2,m+(12 if m<55 else 0),.80 if k==0 else .66,.16) for m in c],.34*g,.3)
    I(lead,48,[(F(i),m+12,.46,n*B/2*.98) for m in c[1:]],.36*g,.35)
def epic(i,c,r,top,n=40):
    I(lead,52,[(F(i),m,.86,F(n)*.98) for m in c],.72,.5); I(lead,48,[(F(i),m+12,.74,F(n)*.98) for m in c],.60,.4); I(bass,44,[(F(i),r,.9,F(n)*.98),(F(i),r-12 if r>40 else r,.8,F(n)*.98)],.95,.2); I(lead,60,[(F(i),m,.72,F(n)*.95) for m in (c[0],c[-1])],.45,.4)
    for k,(o,m,v) in enumerate(top): I(lead,61,[(F(i+o),m,v,.38)],.36,.35); [dutar(F(i+o)+j*.052,(m,m-12),v*(.95 if j%2==0 else .62),.35,.46,.85,.05*(-1)**j,.30,bool(j%2)) for j in range(5)]
    taiko([(F(i)+k*B/2,q,v) for k,q,v in ((0,33,1.),(3,38,.62),(4,33,.86),(6,38,.55),(7,38,.72)) if k*5<n],1.15)
MEL=[(E4,D4s),(E4,C4),(B3,A3),(G3s,B3),(A3,C4),(E4,None),(F4,E4),(D4,F4),(E4,D4s),(E4,C4),(B3,G3s),(A3,None),(A3,None)]
E7b=(E2,(B3,D4,G4s))
def groove(i,n,ch,g=1.,hats=True):
    oom(F(i),n,ch,g)
    for k in range(n):
        dk(42,[(F(i)+k*B+(sw if j else 0),(.28,.42)[j]) for j in (0,1)],.22*g) if hats else None
        if k%2: dk(37,[(F(i)+k*B,.5)],.32*g,.15)
def tune(i,L,g=.9): mel([(F(i)+k*B+(sw if j else 0),m,(.84,.62)[j],(.14,.09)[j]) for k,p in enumerate(L) for j,m in enumerate(p) if m],g)
def ding(t,g=1.): recv(t,69,1.15*g); sfx(t,'notification-message-in-clear',.60*g)

# ================================================================== sounds that this film needs
_fl={}
def _flap(kind,j):                    # a big wing pushes the air: a soft low whoosh with rattling feathers (tuned until a sound recogniser calls it a whoosh and a flap, not a shot)
    if (kind,j) not in _fl:
        d,a_,b_,up,ru=((.28,130,600,.60,.8),(.28,400,600,.35,.0),(.20,220,900,.60,.8))[kind]; r=np.random.default_rng(100*kind+j); k_=r.uniform(.88,1.14); x=swish(d*r.uniform(.92,1.1),a_*k_,b_*k_,1.2,.6,up); t=np.arange(len(x))/SR; n=filt(r.normal(size=len(x)),[1200,5200],'band'); n/=n.std(); env=np.convolve(np.abs(x),np.ones(576)/576,'same'); env/=env.max()+1e-9; g_=np.clip(.5+.5*np.sin(2*np.pi*34*t+r.uniform(0,6)),0,1)**1.5
        y=x/np.abs(x).max()+ru*n*.16*env*g_; _fl[(kind,j)]=(y/np.abs(y).max(),d*up)
    return _fl[(kind,j)]
_fj=[0]
def flap(t,g=1.,pan=0.,deep=1.,kind=0): _fj[0]=(_fj[0]*5+3)%11; y,c_=_flap(kind,_fj[0]); add(fx,y,t-c_,.86*g,pan); add(wet,y,t-c_,.06*g)
def wings(a,b,n,g,g2=None,pan=.7,seed=1):    # many wings, film frames a..b, n beats a second
    r=np.random.default_rng(seed); t=F(a); g2=g if g2 is None else g2
    while t<F(b): k=(t-F(a))/(F(b)-F(a)+1e-6); flap(t,(g+(g2-g)*k)*r.uniform(.55,1.),r.uniform(-pan,pan),1.,int(r.choice([0,0,2]))); t+=r.exponential(1./n)*.6+.4/n
def pump(a,b,step,g,pan=0.):          # the slow heavy beat of the flock together
    i=a
    while i<b: flap(F(i),g,pan); flap(F(i)+.045,g*.7,-pan-.2); flap(F(i)+.09,g*.5,pan+.3); i+=step
def wind(a,b,g,lo=220,hi=900,fi=.25,fo=.25,seed=3,howl=.5):       # wind that breathes
    d=F(b)-F(a); q=tt(d); r=np.random.default_rng(seed); n=r.normal(size=(len(q),2)); w=.62+.38*np.sin(2*np.pi*(.31*q+.13*np.sin(2*np.pi*.17*q))+seed); x=np.stack([filt(n[:,c],[lo,hi],'band') for c in (0,1)],1); y=np.stack([filt(n[:,c],[hi,hi*2.6],'band') for c in (0,1)],1); x=x/x.std()*w[:,None]+y/y.std()*(.30*w**2*howl)[:,None]; e=np.minimum(1,q/fi)*np.minimum(1,(d-q)/fo); add(fx,x*e[:,None]*.11,F(a),g)
def crash(t,g=1.):                    # the balcony door
    x=cut('open',0,26,.002,.25); add(fx,x,t,3.2*g); add(wet,x,t,.35*g); sfx(t,'cinematic-slam-big',.75*g); sfx(t,'impact-heavy-hard',.75*g); r=np.random.default_rng(4)
    for k in range(34): clink(t+.01+r.exponential(.16),r.uniform(1900,5200),g*r.uniform(.5,1.5)*math.exp(-k*.03),r.uniform(.10,.34),r.uniform(-.8,.8))
def rip(t,d=.75,g=1.):                # strong cotton cloth tears (tuned until a sound recogniser hears tearing)
    r=np.random.default_rng(1); q=tt(d); x=np.zeros(len(q)); u=0.
    while u<d: i=int(u*SR); L=min(len(q)-i,int(.002*SR)); x[i:i+L]+=r.normal(size=L)*np.exp(-np.arange(L)/SR/.0004)*r.uniform(.2,1.)**1.5; u+=r.exponential(1/(400+800*u/d))
    y=filt(x,[2000,9000],'band'); y/=y.std(); n=filt(r.normal(size=len(q)),[2000,9000],'band'); n/=n.std(); r.normal(size=len(q)); m=int(d*26)+2; w=np.clip(1+.5*np.interp(q,np.linspace(0,d,m),r.normal(size=m)),.1,3); e=np.minimum(1,q/.03)*np.minimum(1,(d-q)/.06); z=(y+.3*n)*w*e; z/=np.abs(z).max(); add(fx,z,t,2.0*g); add(wet,z,t,.12*g)
def poof(t,g=1.): wh(t+.02,.80,1500,260,1.25*g,1.2,.9,.12); wh(t+.05,.55,300,1300,.8*g,1.2,.8,.3,.4); wh(t+.09,.55,340,1500,.8*g,1.2,.8,.3,-.4); sfx(t,'bass-sub-drop-medium',.55*g); sfx(t+.05,'foley-fabric-slide',.9*g)
def creak(t,d,f0,f1,g=1.,seed=7,k=1.,bw=2.,wob=.5):     # a dry squeak: an old bed - or the neck of a goose
    r=np.random.default_rng(seed); q=tt(d); x=np.zeros(len(q)); u=0.
    while u<d: i=int(u*SR); x[min(i,len(x)-1)]+=r.uniform(.6,1.); u+=1/(max(12,(f0+(f1-f0)*(u/d))*(1+wob*np.sin(2*np.pi*3.1*u+seed)))*r.uniform(.96,1.04))
    y=sum(a_*res(x,f_*k,b_*bw) for f_,a_,b_ in ((520,.8,40),(1040,1.,60),(1730,.9,90),(2600,.6,140),(3600,.35,220))); e=np.minimum(1,q/.03)*np.minimum(1,(d-q)/.08)*(.6+.4*np.sin(np.pi*q/d)); y=y*e; y/=np.abs(y).max(); add(fx,y,t,.75*g); add(wet,y,t,.20*g)
def hum(a,b,g):                       # the fridge
    d=F(b)-F(a); q=tt(d); x=np.sin(2*np.pi*50*q)*.5+np.sin(2*np.pi*100*q+.5)*1.+np.sin(2*np.pi*200*q)*.35+np.sin(2*np.pi*300*q)*.18; x=x*(1+.1*np.sin(2*np.pi*3.1*q))+filt(np.random.default_rng(6).normal(size=len(q)),[300,1400],'band')*.35; e=np.minimum(1,q/.05)*np.minimum(1,(d-q)/.25); add(fx,x*e*.10,F(a),g)
def idle(a,b,g):                      # the waiting car, from the scene itself
    q=a
    while q<b: n=min(33,b-q); add(nat,cut('light',4,4+n,.12,.12),F(q),g) if n>6 else None; q+=30
def engine(a,b,g):                    # a car that waits
    d=F(b)-F(a); q=tt(d); r=np.random.default_rng(8); ph=np.cumsum(27+1.2*np.sin(2*np.pi*.9*q)+filt(r.normal(size=len(q)),4)*20)/SR; x=sum(math.pow(.72,k)*np.sin(2*np.pi*ph*k+k) for k in (1,2,3,4,6)); x=filt(x+.7*filt(r.normal(size=len(q)),[60,500],'band')*(1+.6*np.sin(2*np.pi*ph)),420); e=np.minimum(1,q/.12)*np.minimum(1,(d-q)/.12); add(fx,x/np.abs(x).max()*e,F(a),.20*g)
def blink(i,g=1.): add(fx,click(1750,240,.028,.5),F(i),.55*g,.25); add(fx,click(1250,200,.03,.5),F(i+5),.42*g,.25)       # the indicator: tick, tack
def echo(sh,a,b,ds,g,hp=500,lp=2600,semi=0.):     # the voice comes back from the white towers
    x=cut(SRC.get(sh,CL[sh][0]),a,b,.02,.08); x=pb.Pedalboard([pb.PitchShift(semitones=semi)])(x.astype(np.float32).T,SR).T if abs(semi)>.05 else x; y=np.stack([filt(x[:,c],[hp,lp],'band') for c in (0,1)],1)
    for k,d in enumerate(ds): p=(-.6,.6)[k%2]; add(fx,y*np.array([1-max(0,p),1+min(0,p)])[None],F(at_(sh,a))+d,g*(.62**k)); add(wet,y,F(at_(sh,a))+d,g*(.6**k)*.35)
def stab(i,ns,g=.9,d=.24): I(lead,61,[(F(i),m,.92,d) for m in ns],.52*g,.35); I(lead,48,[(F(i),m,.90,d) for m in ns],.50*g,.35); taiko([(F(i),33,1.)],.95*g); sfx(F(i),'impact-deep-hard',.40*g)
def pulse(a,b,r,g,step=5): I(bass,44,[(F(i),r+(12 if (i-a)//step%4==3 else 0),.62 if (i-a)//step%2==0 else .46,.13) for i in range(a,b,step)],.62*g,.06); I(lead,45,[(F(i),r+24+(0,7,3,7)[(i-a)//step%4],.50,.10) for i in range(a,b,step)],.46*g,.16)

# ================================================================== what is said
def jingle(i,n,g=.5,step=5,seed=1):      # sleigh bells: n strokes, one every step frames
    r=np.random.default_rng(seed); dk(83,[(F(i+k*step)+r.uniform(0,.006),(.80,.42,.62,.42)[k%4]) for k in range(n)],.62*g,.12); dk(54,[(F(i+k*step),(.34,.16,.26,.16)[k%4]) for k in range(n)],.20*g)
def bell(i,m=45,g=1.,d=5.):      # a big clock strikes
    q=tt(d); f=mf(m); y=sum(a*np.sin(2*np.pi*f*r*q+p)*np.exp(-q*k) for r,a,k,p in ((.5,.75,.55,0),(1.,1.,.75,.4),(1.19,.55,1.1,1),(1.5,.42,1.5,2),(2.,.62,1.7,.2),(2.52,.30,2.6,.9),(3.01,.26,3.4,1.7),(4.1,.16,5.,2.2),(5.4,.10,8.,.3)))
    y=y*np.minimum(1,q/.002)+filt(np.random.default_rng(5).normal(size=len(q)),[900,5000],'band')*np.exp(-q*70)*.5; y*=np.minimum(1,(d-q)/.3); y/=np.abs(y).max(); add(fx,y,F(i),.95*g); add(wet,y,F(i),.55*g); I(lead,14,[(F(i),m+12,.95,3.),(F(i),m+24,.6,3.)],.62*g,.5)
def ice(i,d,g,seed=4,n=60):      # ice that grows: small dry cracks, higher and higher
    r=np.random.default_rng(seed); u=0.
    for k in range(n):
        z=k/n; t_=F(i)+d*z**.8+r.uniform(0,.03); f=r.uniform(1800,5200)*(1+.5*z); q=tt(r.uniform(.012,.05)); y=(np.sin(2*np.pi*f*q)*.6+filt(r.normal(size=len(q)),[2200,9000],'band')*.6)*np.exp(-q*r.uniform(90,220)); add(fx,y,t_,g*r.uniform(.25,1.),r.uniform(-.8,.8)); add(wet,y,t_,g*.35)
def cold(a,b,g):                 # the still air of a stopped world: glass tones, far away
    for m,p in ((81,-.4),(88,.4),(93,0.)): I(lead,92,[(F(a),m,.42,F(b)-F(a))],.42*g,.8)
    wind(a,b,.20*g,900,2600,.5,.4,6,.2)
def boil(a,b,g,seed=3):          # a cauldron at work
    r=np.random.default_rng(seed); t_=F(a)
    while t_<F(b): bubble(t_,r.uniform(170,460),g*r.uniform(.5,1.),r.uniform(-.5,.5)); t_+=r.exponential(.055)
    d=F(b)-F(a); q=tt(d); x=np.stack([filt(r.normal(size=len(q)),[90,520],'band') for _ in (0,1)],1); x*=(.7+.3*filt(r.normal(size=len(q)),7)*8)[:,None]; e=np.minimum(1,q/.12)*np.minimum(1,(d-q)/.12); y=x*e[:,None]; add(fx,y/np.abs(y).max(),F(a),.40*g)
def bubble(t,f=520,g=.3,pan=0.): q=tt(.09); add(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.4*q/.09))/SR)*np.exp(-q*30)*np.minimum(1,q/.003),t,g,pan)
def rocket(i,g=1.,pan=0.,big=True):      # a rocket bursts: thump, crackle, falling sparks
    r=np.random.default_rng(int(i)); t_=F(i); q=tt(1.5); y=np.sin(2*np.pi*(58*q+26*(1-np.exp(-q*22))))*np.exp(-q*7.5); add(fx,y,t_,.95*g,pan*.4); n=filt(r.normal(size=len(q)),[160,1500],'band')*np.exp(-q*9); add(fx,n/np.abs(n).max(),t_,.62*g,pan); add(wet,n/np.abs(n).max(),t_,.62*g)
    for _ in range(46 if big else 18): u=t_+.10+r.gamma(2.,.20); w=tt(.012); add(fx,filt(r.normal(size=len(w)),[2200,9000],'band')*np.exp(-w*420),u,g*r.uniform(.10,.42),float(np.clip(pan+r.uniform(-.5,.5),-1,1)))
def knock(t,f=300,g=1.): q=tt(.12); add(fx,(np.sin(2*np.pi*f*q)*np.exp(-q*46)+.7*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*60)+filt(np.random.default_rng(2).normal(size=len(q)),[900,4000],'band')*np.exp(-q*160)*.6),t,.55*g); 

def shing(t,g=1.):               # a long blade in the light
    q=tt(1.3); y=sum(a*np.sin(2*np.pi*f*(1+.006*np.sin(2*np.pi*5*q))*q+p)*np.exp(-q*k) for f,a,k,p in ((3150,1.,3.4,0),(4720,.7,4.2,1),(6350,.5,5.,2),(8100,.35,6.5,.5),(2210,.4,5.,.8)))*np.minimum(1,q/.02); s=swish(.20,2600,9000,.5,.8,.9); add(fx,y/np.abs(y).max(),t,.42*g,.1); add(wet,y/np.abs(y).max(),t,.35*g); add(fx,s,t-.15,.6*g)


SEMI={'A1O':-3.4,'A3O':-3.6,'A6O':-2.0,'B5O':-3.4,'B8O':-3.2,'B9O':-3.2,'C3O':-4.0,'C4O':-2.2,'C5O':-3.0,'C6O':-3.6,'C7O':-4.0,'D5O':-2.4,'E5O':-2.2,'E6O':-2.0,'I2O':-.6,'I4O':-2.0,'A4M':-.8,'E2M':-2.0,'G2M':.8,'G3M':.8,'G4M':1.4,'I3M':-.6,'E1B':-2.2,'E4B':-1.6}          # the goose: always the same deep voice, higher only when it shouts; the buyer deeper than the young man
LEV={'A1O':-12.0,'A3O':-12.2,'A4M':-12.0,'A6O':-12.6,'B4O':-12.4,'B5O':-12.8,'B6M':-12.4,'B7O':-12.4,'B8O':-12.2,'B9O':-12.0,'C3O':-12.2,'C4O':-12.4,'C5O':-12.2,'C6O':-12.0,'C7O':-11.8,'D4O':-12.8,'D5O':-12.6,'D6M':-12.4,'E1B':-12.6,'E2M':-12.4,'E3M':-12.6,'E4B':-12.2,'E5O':-11.4,'E6O':-11.0,'G2M':-12.2,'G3M':-12.2,'G4M':-12.0,'I1O':-12.6,'I2O':-12.4,'I3M':-12.0,'I4O':-12.0}
SAID=[]
def spoken(s,w,a,b,db=None,semi=None,pre=2.5,post=4.0):
    a0=max(0,a-pre); c0,L=CL[s][1],LN[s]; line(s,'G' if w=='O' else 'M',a0,b+post,(a,b),SEMI.get(s+w,0.) if semi is None else semi,LEV.get(s+w,-13.) if db is None else db,.02,.07,1.5); SAID.append((s,a0,b+post))
for s_,w_,a_,b_,x_ in SAY: spoken(s_,w_,a_,b_)
def gaps(s,g,lo=None,hi=None):   # the clip's own sound wherever nobody speaks: cars, snow, wings
    c,a=CL[s]; b=a+LN[s]; q=[(a if lo is None else lo,b if hi is None else hi)]
    for z,u,v in SAID:
        if z!=s or s in AU: continue
        o=[]
        for x,y in q: o+= [(x,min(y,u+1)),(max(x,v-1),y)] if u<y and v>x else [(x,y)]
        q=[(x,y) for x,y in o if y-x>3]
    for x,y in q: own(s,x,y,g,.03,.05)
def far(s,a,b,ds,g,hp=300,lp=3000): echo(s,a,b,ds,g,hp,lp)
def res2(x,f,bw):
    from scipy.signal import lfilter
    r=np.exp(-np.pi*bw/SR); return lfilter([1-r],[1,-2*r*np.cos(2*np.pi*f/SR),r*r],x)
def horn(i,d,g,pan=0.,f=(415,520),n=1,gap=.09,far_=.35):   # a car horn (tuned until a sound recogniser is sure: car horn, 0.99)
    for j in range(n):
        q=tt(d); y=np.zeros(len(q))
        for f_ in f: ph=np.cumsum(f_*(1-.06*np.exp(-q*60)))/SR; y+=np.tanh(1.4*sum(np.sin(2*np.pi*k*ph)/k**.7 for k in range(1,14) if f_*k<9000))
        u,v=res2(y,1900,500),res2(y,2900,700); y=.35*y/np.abs(y).max()+u/np.abs(u).max()+.8*v/np.abs(v).max(); y=y*np.minimum(1,q/.010)*np.minimum(1,(d-q)/.03); y/=np.abs(y).max(); t_=F(i)+j*(d+gap); add(fx,y,t_,.36*g,pan)
        for k,(dl,a_) in enumerate(((.09,.5),(.19,.3),(.31,.18))): add(fx,filt(y,2500),t_+dl,.72*g*a_*far_,(-.6,.6,0)[k])
def pass_(i,g,d=.75,p0=.8,p1=-.8,f0=900,f1=180): wh(F(i),d,f0,f1,1.25*g,1.6,1.1,.45,p0); wh(F(i)+d*.18,d*.8,f0*.6,f1*.8,.9*g,1.5,1.0,.4,p1)
def chatter(a,b,g):              # teeth
    i=F(a); r=np.random.default_rng(8)
    while i<F(b): add(fx,click(2300*r.uniform(.9,1.1),520,.014,.5),i,.32*g*r.uniform(.6,1.),.15); i+=1/13.*r.uniform(.8,1.2)

# ================================================================== the film itself
def lift(a,b,g,f=.05):           # the band a little louder or softer from film frame a to b
    i,j,k=int(F(a)*SR),int(F(b)*SR),int(f*SR); e=np.ones(len(drum)); e[i:j]=g; e=np.convolve(np.pad(e,(k,k),'edge'),np.ones(k)/k,'same')[k:-k]
    for q in (drum,perc,bass,mus,lead,wet): q*=e[:,None]

def tone(i,f,d,g,pan=0.,k=(1.,.45,.22,.10),dec=3.2):      # a small bell: door, phone
    q=tt(d); y=sum(a_*np.sin(2*np.pi*f*r_*q)*np.exp(-q*dec*(1+.8*j)) for j,(r_,a_) in enumerate(zip((1.,2.,3.01,4.2),k)))*np.minimum(1,q/.003); add(fx,y/np.abs(y).max(),F(i),.42*g,pan); add(wet,y/np.abs(y).max(),F(i),.22*g)
def chime(i,f,g,dec=2.6,d=1.8,k=((1.,1.,1.),(2.0,.55,1.7),(2.76,.40,2.4),(5.40,.22,4.5),(8.93,.10,8.))):
    q=tt(d); y=sum(a_*np.sin(2*np.pi*f*r_*q)*np.exp(-q*dec*m_) for r_,a_,m_ in k)*np.minimum(1,q/.0015); y=y+filt(np.random.default_rng(3).normal(size=len(q)),[2500,7000],'band')*np.exp(-q*300)*.35; add(fx,y/np.abs(y).max(),F(i),.42*g); add(wet,y/np.abs(y).max(),F(i),.2*g)
def doorbell(i,g=1.): chime(i,659.3,g); chime(i+11,523.3,g)
def clock(a,b,g):                # nothing but a wall clock in the living room
    for k,i in enumerate(range(int(a),int(b),12)): c=click((1750,2100)[k%2],330,.03,.5); add(fx,c,F(i),g,.35); add(wet,c,F(i),g*.35)
def buzz(i,g=1.):                # a phone trembles in the hand, twice
    for j in (0,1): q=tt(.15); y=np.sin(2*np.pi*158*q+1.4*np.sin(2*np.pi*158*q))*np.minimum(1,q/.01)*np.minimum(1,(.15-q)/.02); y=filt(y,[120,1800],'band'); add(fx,y/np.abs(y).max(),F(i)+j*.22,.16*g)

def cheep(i,g=.3,pan=-.3,n=3,f=3300,seed=1):        # the chicks in the nest
    r=np.random.default_rng(seed*7+int(i)); t_=F(i)
    for k in range(n):
        d=r.uniform(.055,.085); q=tt(d); f0=f*r.uniform(.94,1.10); y=np.sin(2*np.pi*np.cumsum(f0+1100*np.sin(np.pi*(q/d)**.7)-500*q/d)/SR)*np.sin(np.pi*q/d)**.7; y+=.25*np.sin(4*np.pi*np.cumsum(f0+1100*np.sin(np.pi*(q/d)**.7)-500*q/d)/SR)*np.sin(np.pi*q/d); add(fx,y,t_,g*r.uniform(.7,1.),pan); add(wet,y,t_,g*.10); t_+=d+r.uniform(.05,.10)
def birds(a,b,g,seed=3):         # spring birds in the yard
    r=np.random.default_rng(seed); t_=F(a)
    while t_<F(b):
        f=r.uniform(2600,4300); p=r.uniform(-.8,.8)
        for k in range(r.integers(2,6)): d=r.uniform(.05,.10); q=tt(d); add(fx,np.sin(2*np.pi*np.cumsum(f+700*np.sin(np.pi*q/d)*r.choice([-1,1]))/SR)*np.sin(np.pi*q/d),t_,g*r.uniform(.4,1.),p); t_+=d+r.uniform(.02,.05)
        t_+=r.exponential(.28)
def steps(a,b,step,g,lo=90,hi=900,snow=False,seed=5):      # two pairs of feet: a shoe and a big soft web
    r=np.random.default_rng(seed); i=a; k=0
    while i<b:
        d=.13 if snow else .06; q=tt(d); n=filt(r.normal(size=len(q)),[500,5200] if snow else [lo,hi],'band'); e=np.sin(np.pi*np.minimum(1,q/d))**.8*(.4+.6*np.abs(filt(r.normal(size=len(q)),60)*12).clip(0,1)) if snow else np.exp(-q*70); y=n/np.abs(n).max()*e; add(fx,y,F(i),g*(1. if k%2 else .7),(-.25,.25)[k%2]); add(wet,y,F(i),g*.06)
        if not snow and k%2: q=tt(.07); y=filt(r.normal(size=len(q)),[250,1500],'band')*np.exp(-q*45); add(fx,y/np.abs(y).max(),F(i+step*.45),g*.55,.25)
        i+=step*r.uniform(.96,1.04); k+=1
def fast(a,b,g):                 # time flies: a clock that runs away
    for k,i in enumerate(np.arange(a,b,2.)): c=click((1750,2150)[k%2],330,.02,.5); add(fx,c,F(i),g*(.6+.4*(i-a)/(b-a)),.0); add(wet,c,F(i),g*.3)
def pitter(a,b,step,g): 
    for k,i in enumerate(np.arange(a,b,step)): q=tt(.03); add(fx,np.sin(2*np.pi*(620 if k%2 else 500)*q)*np.exp(-q*130),F(i),g,(-.2,.2)[k%2])


# ================================================================== music: the sneaky little tune of the sofa and taxi Reels (120 beats a minute, A minor): dutar, plucked strings, bassoon, jaw harp
def hat(i,n,g=.22): dk(42,[(F(i)+k*B+(sw if j else 0),(.30,.46)[j]) for k in range(n) for j in (0,1)],g); dk(37,[(F(i)+k*B,.5) for k in range(1,n,2)],.32,.15)
def oomf(i,n,ch,g=1.): oom(F(i),n,ch,g)
def bass1(i,r=A2,g=.95): I(bass,45,[(F(i),r,.9,.25)],1.*g,.12); I(bass,32,[(F(i),r,.75,.3)],.7*g,.05)
TH1=[(E4,D4s),(E4,C4),(B3,A3),(G3s,B3)]; TH2=[(A3,C4),(E4,None),(F4,E4),(D4,F4)]; TH3=[(E4,D4s),(E4,C4),(B3,G3s),(A3,None)]
def theme(i,L,g=1.,dbl=True): mel([(F(i)+k*B+(sw if j else 0),m,(.86,.62)[j],(.16,.10)[j]) for k,p in enumerate(L) for j,m in enumerate(p) if m],g,dbl)
def dn(i,m,v=.5,d=.6,g=.44): dutar(F(i),(m,m-12),v,d,g,.5,.1,.35)
def pad(i,n,ns,g=.42,v=.30): I(lead,48,[(F(i),m,v,F(n)*.98) for m in ns],g,.5)
def pz(i,m,g=.8): I(bass,45,[(F(i),m,.72,.2)],g,.15); I(bass,32,[(F(i),m,.55,.2)],.5*g)
def bsn(i,m,d=.2,g=.6,v=.72): I(lead,70,[(F(i),m,v,d)],g,.25)
def xyl(i,L,g=.34): I(lead,13,[(F(i+k),m,.62,.2) for k,m in L],g,.3)
def glock(i,L,g=.30): I(lead,9,[(F(i+k),m,.62,.5) for k,m in L],g,.4)

def walk(i,n,g=1.,L=None,h=.18,ch=(AM,E7)): oomf(i,n,list(ch),.66*g); theme(i,(L or TH1)[:n],.72*g,False); hat(i,n,h)

def bed(k,a,b,n0,n1,g,x=6):      # a quiet place: one piece of a clip's own sound again and again, film frames a..b
    q=a
    while q<b: n=min(n1-n0,b-q); add(nat,cut(k,n0,n0+n,x/24.,x/24.),F(q),g) if n>x*2 else None; q+=n1-n0-x
def acc(i,L,g=.42,rev=.3): I(lead,21,[(F(i+o),m,v,F(d)) for o,m,d,v in L],g,rev)
def snap(i,g=1.,pan=.2):         # fingers
    q=tt(.07); r=np.random.default_rng(int(i*7)+1); y=filt(r.normal(size=len(q)),[1500,5200],'band')*np.exp(-q*95); y=y/np.abs(y).max()+.55*np.sin(2*np.pi*1950*q)*np.exp(-q*120); add(perc,y,F(i),.55*g,pan); add(wet,y,F(i),.20*g)
def strut(i,n,g=1.,L=None,ch=None,h=.20,sn=1.,dbl=True):
    oomf(i,n,list(ch or (AM,E7)),.92*g); theme(i,(L or TH1)[:n],.92*g,dbl); dk(42,[(F(i)+k*B+(sw if j else 0),(.30,.46)[j]) for k in range(n) for j in (0,1)],h*g)
    for k in range(1,n,2): snap(i+k*12,.95*g*sn)
def gl(i,ns,g=.5,st=.038,v=.66): I(lead,46,[(F(i)+k*st,m,v,1.2) for k,m in enumerate(ns)],g,.5)          # harp
def squeak(i,d,f0,f1,g,pan=.2): creak(F(i),d,f0,f1,g,int(i)+3,1.35,1.2,.25)                          # the axle of the merry-go-round
def price(i,lo,g=1.,pan=.25):    # the price falls: marker, paper, and a little run down the xylophone - lower every time
    sfx(F(i-5),'writing-marker-draw',.55*g,pan); sfx(F(i),'foley-paper-touch',.9*g,pan); sfx(F(i),'impact-light-firm',.34*g,pan); xyl(i,[(k*1.1,m) for k,m in enumerate((lo+12,lo+9,lo+7,lo+3,lo))],.34*g)
def tagin(i,g=1.,pan=.25): wh(F(i)+.02,.22,2600,700,.30*g,1.2,.9,.4,pan); sfx(F(i+2),'foley-paper-touch',.9*g,pan); sfx(F(i+2),'props-shop-bell',.30*g,pan)
def slurp(i,g=1.,pan=0.,k='roof2A',a=30.5,b=38.6): x=cut(k,a,b,.02,.03); x=np.stack([filt(x[:,c],[500,9000],'band') for c in (0,1)],1); x=x/np.abs(x).max(); add(fx,x,F(i),.95*g,pan); add(wet,x,F(i),.14*g)
def rustle(i,d,g,lo=900,hi=7000,seed=3):    # dry leaves
    q=tt(d); r=np.random.default_rng(seed); x=np.zeros(len(q)); u=0.
    while u<d: k=int(u*SR); L=min(len(q)-k,int(.006*SR)); x[k:k+L]+=r.normal(size=L)*np.exp(-np.arange(L)/SR/.0016)*r.uniform(.15,1.)**2; u+=r.exponential(1/260.)
    y=filt(x,[lo,hi],'band'); y/=np.abs(y).max(); e=np.minimum(1,q/.01)*np.exp(-q*2.2/d); add(fx,y*e,F(i),g); add(wet,y*e,F(i),.10*g)
def roll(a,b,g,f=34,seed=5):     # the wheels of a suitcase: a soft rumble, and two small knocks at every joint of the paving
    d=F(b)-F(a); q=tt(d); r=np.random.default_rng(seed); n=filt(r.normal(size=len(q)),[300,3600],'band'); n/=n.std(); slow=filt(r.normal(size=len(q)),[3,30],'band'); slow/=slow.std(); y=n*np.clip(1+.35*slow,.15,3)*.22; u=.05
    while u<d-.1:
        for dt,v in ((0,1.),(.055,.8)): k=int((u+dt)*SR); L=min(len(q)-k,int(.06*SR)); t_=np.arange(L)/SR; y[k:k+L]+=1.4*v*(filt(r.normal(size=L+400),[500,4200],'band')[200:-200]*np.exp(-t_*110)+.8*np.sin(2*np.pi*240*t_)*np.exp(-t_*70))
        u+=.34*r.uniform(.95,1.05)
    e=np.minimum(1,q/.05)*np.minimum(1,(d-q)/.05); y=y/np.abs(y).max()*e; add(fx,y,F(a),.55*g); add(wet,y,F(a),.06*g)
def scrape(a,b,g,seed=7):        # four wooden legs of an armchair over stone
    d=F(b)-F(a); q=tt(d); r=np.random.default_rng(seed); n=filt(r.normal(size=len(q)),[300,2600],'band'); n/=n.std(); w=np.zeros(len(q)); u=0.
    while u<d: k=int(u*SR); L=min(len(q)-k,int(.05*SR)); w[k:k+L]+=np.exp(-np.arange(L)/SR/.016)*r.uniform(.4,1.); u+=r.uniform(.045,.085)
    e=np.minimum(1,q/.04)*np.minimum(1,(d-q)/.05); y=n*(.25+w)*e; y+=.8*filt(y,[180,420],'band')*4; add(fx,y*.085,F(a),g); add(wet,y*.085,F(a),.12*g)
def click_(i,g=1.): shutter(F(i),.85*g); sfx(F(i)+.01,'mechanical-shutter-light',.80*g)
t=t0
# ---------------------------------------------------------------- the heap of leaves has to sneeze: the goose's own voice
for s_,a_,b_,w_,v_ in (('C1',31,40.5,(33,37.5),-15.5),('C1',43.5,54,(45.5,52),-14.0),('C2',63.5,86,(73,80),-10.8)): line(s_,'G',a_,b_,w_,-2.2,v_,.02,.08,1.5); SAID.append((s_,a_,b_))
# ---------------------------------------------------------------- the places themselves
for s_,g_ in (('A1',2.0),('A3',2.0),('A4',2.0),('A6',1.6),('B1',2.4),('B5',1.6),('B6',1.4),('B10',.9),('C1',1.7),('C2',1.5),('C4',1.4),('C5',1.0),('C6',1.0),('C7',1.0),('D3',1.5),('D7',1.3),('E1',1.4),('E3',1.3),('E4',1.3),('G1',1.5),('I1',1.5),('I2',1.5),('I4',1.4)): gaps(s_,g_)
birds(0,t['B1'],.030,2); birds(t['B1'],t['B8'],.026,6); birds(t['E1'],t['N'],.028,9); birds(t['C1'],t['C2'],.030,4)
bed('hugB',t['D1'],t['D7'],2,58,1.9)          # the fountain in front of the airport
# 1 the merry-go-round
tagin(0,.9,-.4); sfx(F(at_('A1',12)),'money-register',.34,-.3)
for i_,d_,a_,b_,g_ in ((1,.30,300,420,.16),(13,.26,420,330,.13),(37,.30,300,430,.15),(50,.28,430,320,.13)): squeak(i_,d_,a_,b_,g_)
Q=t['A2']; wh(F(Q+8),.55,300,1900,.55,1.5,1.1,.55,.3); wh(F(Q+10),.42,1900,260,.40,1.3,1.,.2,.3); squeak(Q+2,.48,420,900,.17)
Q=t['A4']; steps(Q+17,Q+36,7.5,.17,110,1200); wh(F(Q+13),.25,700,2600,.24,1.3,.9,.7,-.1)
Q=t['A5']; wh(F(Q+5),.55,300,1700,.46,1.5,1.1,.5,.3); squeak(Q+1,.50,500,820,.16)
Q=t['A6']; squeak(Q+3,.42,560,380,.13); squeak(Q+17,.46,430,290,.12); squeak(Q+33,.40,330,200,.11)
# 2 the roof
Q=t['B1']; [flap(F(Q+k),v,.4,1.,2) for k,v in ((8,.16),(20,.24),(27,.20))]; clink(F(Q+7),1250,.8,.22,.35); wind(Q,t['B8'],.20,220,800,.4,.3,3,.3)
slurp(t['B2']+3,.95,.35,'glideA',22.6,29.6); sfx(F(t['B2']+6),'impact-light-soft',.30); Q=t['B3']; slurp(Q+8.5,1.1,.2); tagin(Q+2,.9,.35)
price(at_('B4',48.8),76,1.,.3); Q=t['B5']; slide(1150,300,.55,.085,F(Q+1),1.1,.03); wind(Q,Q+20,.30,300,1100,.15,.3,5,.5)
Q=t['B7']; clink(F(Q+21),1400,.7,.22,.2); Q=t['B8']; squeak(Q+1,.30,260,340,.20); squeak(Q+13,.26,330,250,.18); wind(Q,t['B9']+20,.30,260,1000,.2,.3,8,.5)
Q=t['B9']; squeak(Q+5,.34,240,460,.28); clink(F(Q+9),1700,1.1,.3,0.); sfx(F(Q+8),'props-scissors',.50,-.3); wh(F(Q+13),.70,1500,240,.60,1.4,1.,.2); slide(1500,210,1.05,.13,F(Q+12),1.15,.02); sfx(F(Q+12),'whoosh-medium-medium',.40); steps(Q+29,Q+38,4.2,.16,110,1300)
Q=t['B10']; wind(Q,t['C1'],.34,240,1000,.25,.25,4,.6); slurp(Q+1,.62,-.1,'glideA',22.6,29.6); flap(F(Q+12),.62,-.2,1.,0); flap(F(Q+14),.50,.3,1.,0); flap(F(Q+26),.42,.1,1.,0)
# 3 the park
Q=t['C1']; steps(Q,Q+22,11.5,.15,300,2600,seed=3); [rustle(Q+k,.26,.13,700,6000,k+2) for k in (1,12,23)]
Q=t['C2']; thud(F(Q+3),.95); sfx(F(Q+3),'celebration-popper',.45); wh(F(Q+5),.60,420,3000,.95,1.3,.9,.25); rustle(Q+2,1.0,.60); rustle(Q+8,.9,.45,500,5000,9); x_=cut('pileA',56,88,.02,.30); add(fx,x_,F(Q+2),4.2); add(wet,x_,F(Q+2),.30); [flap(F(Q+k),.36,(-.3,.3)[j%2],1.,0) for j,k in enumerate((6,14))]
tagin(t['C3']-1,.9,.35); price(at_('C3',31),73,1.,.3); rustle(t['C3'],.5,.14,900,7000,5); steps(t['C4']+18,t['C5'],5.5,.22,120,1500,seed=6)
for s_,lo_,f_ in (('C5',71,31),('C6',69,62),('C7',66,92)): price(at_(s_,f_),lo_,1.05,.3)
steps(t['C5'],t['D1'],6.,.22,120,1700,seed=7); scrape(t['C5'],t['D1'],.55); [rustle(t['C5']+k,.22,.10,900,7000,k+3) for k in (4,17,30,43,55)]
# 4 the airport
Q=t['D1']; roll(Q,t['D2']+3,.36); steps(Q,t['D2'],12.,.16,120,1200,seed=4); Q=t['D2']; sfx(F(Q+1),'impact-medium-soft',.40); heart(F(Q+2),.9)
Q=t['D3']; wind(Q,t['D6'],.34,260,900,.2,.3,7,.7); q=tt(.05); add(fx,filt(np.random.default_rng(3).normal(size=len(q)),[1400,6000],'band')*np.exp(-q*120),F(at_('D3',17)),.30,.1); sfx(F(at_('D5',94.8)),'tone-ding-high',.20)
Q=t['D7']; sfx(F(Q+1),'foley-fabric-slide',.9); [flap(F(Q+k),.22,.1,1.,2) for k in (30,42)]; sfx(F(Q+2),'shimmer-long-soft',.34)
# 5 the new owner
Q=t['E2']; tagin(Q-3,1.,-.35); ching(F(Q+2),.62); sfx(F(Q+2),'money-register',.42,-.3); Q=t['E5']; [flap(F(Q+k),.40,(-.35,.35)[j%2],1.,0) for j,k in enumerate((0,5,10,16,19,24,29,34))]; steps(Q+2,Q+36,5.,.14,200,2200,seed=9)
Q=t['G1']; click_(Q+5,1.1); sfx(F(Q+6),'shimmer-short-bright',.40); [sfx(F(t[s_]+2),'click-tap-firm',.55,.1) for s_ in ('G2','G3','G4')]
Q=t['H']; wh(F(Q)+.10,.48,300,1500,.66,1.3,.9,.6); sfx(F(Q+1),'pop-medium-in',.50); sfx(F(STAMP+3),'impact-heavy-firm',.85); thud(F(STAMP+3),.50); ching(F(STAMP+6),.75); sfx(F(STAMP+8),'money-coin-drop',.50,.2); ding(F(STAMP+15),.55)
# 6 the last word
Q=t['I1']; steps(Q,t['I4']+20,8.,.15,90,900,seed=12); steps(Q+4,t['I4']+20,8.3,.13,90,900,seed=13); [squeak(Q+k,.24,240,300,.07) for k in (6,23,40)]
tagin(t['I3']-1,1.,.2); ding(F(at_('I3',112)),.5)
Q=t['N']; wh(F(Q)+.05,.30,400,1900,.50,1.3,.9,.6); sfx(F(Q+2),'pop-medium-in',.45); [sfx(F(t['N']+k),'pop-small-in',.40) for k in (4,10,16)]; sfx(F(Q+23),'notification-success-pluck',.34)

# ================================================================== the music: the sneaky little tune of the goose, 120 beats a minute, A minor; a barrel organ on the playground, film strings at the airport
def organ(i,n,ch=((60,64,69),(59,62,68)),g=.30): I(lead,20,[(F(i)+k*B+sw,m,.62,.13) for k in range(n) for m in ch[(k//2)%len(ch)]],g,.25)
def bells(i,L,g=.20): I(lead,10,[(F(i)+k*B+(sw if j else 0),m+12,.62,.3) for k,p in enumerate(L) for j,m in enumerate(p) if m],g,.35)
bass1(0); strut(0,5,1.05,TH1+[(A3,None)],(AM,E7),.18,.0); organ(0,5); bells(0,TH1+[(A3,None)]); stop(t['A4']+3,.02)
Q=t['A5']; gl(Q,(57,60,64,69,72,76,81),.30,.040); Q=t['A6']; [bsn(Q+k,m,.34,.50) for k,m in ((2,57),(13,56),(24,55),(34,54))]
# tea in peace
Q=t['B1']; pad(Q,35,(57,60,64,69),.50,.34); [dn(Q+k,m,.46,.8,.46) for k,m in ((0,69),(6,72),(12,76),(18,79),(24,76),(30,72))]; [pz(Q+k,m,.60) for k,m in ((7,45),(10,47),(20,48),(23,50),(27,51))]; stop(t['B2'],.03)
Q=t['B3']; [pz(Q+k,m,.62) for k,m in ((0,45),(3,48))]; Q=t['B4']; stab(at_('B4',48.8),(45,52,57,60),.34,.16)
Q=t['B5']; [pz(Q+k,m,.66) for k,m in ((12,45),(18,46),(24,47),(30,48))]; Q=t['B6']; pulse(Q,t['B7'],33,.50,6); trem((57,60),Q+4,t['B7'],.12,.34,.36,.4,3); stop(t['B7'],.02); Q=t['B7']; xyl(Q,[(20,76),(23,81)],.30); pz(Q+20,45,.6)
# the price falls, and so do we
Q=t['B8']; stab(Q+1,(45,51,57,63),.46,.20); xyl(Q,[(4+2*k,m) for k,m in enumerate((88,87,86,85,84,83,82,81,80,79,78))],.24); trem((45,51,57),Q+4,t['B9']+7,.30,.95,.62,.4,3); I(drum,47,[(F(t['B9']-6)+k*B/4,40+k%2,.30+.08*k,.1) for k in range(7)],.9,.2); stop(t['B9']+9,.02)
Q=t['B10']; HV=((0,28,(53,57,60,65,69),41),(28,28,(55,60,64,67,72),48))
for a_,n_,c_,r_ in HV: I(lead,48,[(F(Q+a_),m,.52,F(n_)*.99) for m in c_],.62,.6); I(lead,52,[(F(Q+a_),m,.44,F(n_)*.99) for m in c_[1:]],.34,.6); I(bass,44,[(F(Q+a_),r_,.5,F(n_)*.98)],.56,.3)
gl(Q,(53,57,60,65,69,72,77,81,84),.46,.045); I(lead,73,[(F(Q+o),m,v,F(d)) for o,m,d,v in ((8,81,10,.62),(18,84,8,.66),(26,79,12,.64),(38,76,6,.58),(44,79,11,.62))],.46,.5); glock(Q,[(10,93),(28,91),(46,96)],.16); stop(t['C1'],.06)
# autumn, until the heap sneezes
Q=t['C1']; pad(Q,28,(45,52,57,60),.46,.34); I(lead,71,[(F(Q+o),m,v,F(d)) for o,m,d,v in ((0,76,8,.60),(8,74,4,.54),(12,72,8,.58),(20,71,3,.52))],.50,.45); stop(Q+23,.06)
Q=t['C2']; stab(Q,(45,52,57,60,69),.72,.30); dk(49,[(F(Q),.75)],.30,.35); taiko([(F(Q),33,1.),(F(Q+3),38,.7),(F(Q+6),33,.8)],.9); gl(Q+1,(93,91,88,84,81,79,76,72,69,67,64,60),.34,.045,.56)
Q=t['C3']; stab(at_('C3',31),(45,52,57,61),.44,.18); Q=t['C4']; pulse(Q,t['C5'],33,.66,4); trem((57,60,64),Q+2,t['C5'],.18,.72,.52,.4,3); taiko([(F(t['C5']-12+k*3),38,.34+.14*k) for k in range(4)],.7)
Q=t['C5']; hunt(Q,0,8,1.0); hunt(Q+48,3,2,1.0); stab(Q,(45,52,57,60),.40,.18); stab(t['C6'],(47,54,59,62),.42,.18); stab(t['C7'],(48,55,60,63),.46,.20); jingle(Q,12,.34,5); stop(t['D1']-2,.03)
# sunset
Q=t['D1']; pad(Q,34,(53,60,64,69),.58,.38); I(lead,4,[(F(Q+o),m,v,F(d)) for o,m,d,v in ((0,57,30,.5),(4,64,26,.46),(8,69,22,.5),(14,72,16,.5),(20,76,12,.5),(26,74,8,.46))],.62,.5); stop(t['D2'],.02)
Q=t['D2']; I(lead,0,[(F(Q+1),m,.72,.6) for m in (33,40,45)],.50,.5)
Q=t['D3']; harp(Q+2,33,.62,1.2); harp(Q+14,36,.36,.6); Q=t['D4']; harp(Q+17,33,.50,1.); Q=t['D5']; trem((60,64),Q+2,t['D6'],.08,.28,.40,.5,3)
Q=t['D6']; LV=((0,22,(53,57,60,65,69),41),(22,22,(55,59,62,67,71),43),(44,26,(60,64,67,72,76),48),(70,16,(57,60,65,69,77),41),(86,14,(55,60,64,72,79),48))
for j,(a_,n_,c_,r_) in enumerate(LV): u_=(.46,.62,.86,.86,.84)[j]; I(lead,48,[(F(Q+a_),m,u_,F(n_)*.99) for m in c_],.72,.6); I(lead,49,[(F(Q+a_),m+12,u_*.8,F(n_)*.99) for m in c_[2:]],.44,.6); I(bass,44,[(F(Q+a_),r_,u_*.9,F(n_)*.98)],.72,.3); I(lead,0,[(F(Q+a_)+k*.125,m,.50+.1*(j>1),.7) for k,m in enumerate((c_[0],c_[2],c_[3],c_[4],c_[3],c_[2])) if k*3<n_],.42,.5)
Q=t['D7']; I(lead,60,[(F(Q),m,.72,F(25)) for m in (60,64,67)]+[(F(Q+26),m,.70,F(15)) for m in (57,60,65)]+[(F(Q+42),m,.72,F(13)) for m in (60,64,67)],.50,.5); I(lead,40,[(F(Q+o),m,v,F(d)) for o,m,d,v in ((0,79,15,.86),(15,76,5,.74),(20,77,6,.78),(26,81,10,.90),(36,79,6,.80),(42,84,13,.92))],.60,.55); I(drum,47,[(F(Q-8)+k*B/6,43+k%2,.26+.08*k,.1) for k in range(8)],.9,.2); dk(49,[(F(Q),.78)],.30,.5); taiko([(F(Q),33,.9),(F(Q+26),33,.66),(F(Q+42),33,.66)],.8); gl(Q,(60,64,67,72,76,79,84,88,91,96),.42,.042); stop(t['E1'],.05)
# the new owner
Q=t['E1']; bass1(Q); strut(Q,2,1.0,TH1,(AM,E7),.18); acc(Q,[(6,60,4,.6),(6,64,4,.6),(18,60,4,.6),(18,64,4,.6)],.34); stop(t['E2']+1,.02)
Q=t['E3']; [bsn(Q+k,m,.30,.50) for k,m in ((1,57),(9,56),(17,55),(25,54))]; stop(t['E4'],.03); Q=t['E5']; stab(Q+1,(45,51,57,63),.56,.20); stab(t['E6']+1,(46,52,58,64),.60,.20); trem((57,60,63),Q+2,t['G1'],.30,.80,.46,.4,3); stop(t['G1'],.02)
for j,s_ in enumerate(('G2','G3','G4')): Q=t[s_]; pz(Q+1,(45,48,50)[j],.86); snap(Q+1,.8); xyl(Q+1,[(0,(69,72,74)[j]),(3,(76,79,81)[j])],.26); pz(Q+7,(45,48,50)[j]+7,.5)
Q=t['H']; bass1(Q); strut(Q,4,1.02,TH2,(AM,DM),.20); stab(STAMP+3,(45,52,57,64,69),.60,.26); dk(49,[(F(STAMP+3),.7)],.24,.35); stop(t['I1'],.05)
# the long way home
Q=t['I1']; I(bass,58,[(F(Q+k*12),m,.66,.24) for k,m in enumerate((45,40,45,40,45))],.66,.2); acc(Q,[(6+12*k,m,5,.52) for k in range(4) for m in (60,64)],.34); acc(Q,[(0,69,11,.66),(12,68,5,.56),(18,69,5,.58),(24,72,8,.66),(33,71,8,.60),(42,69,12,.60)],.42); stop(t['I3']-1,.05)
Q=int(at_('I4',148)); I(drum,38,[(0,0,0,.1)],0.) if False else None; dk(38,[(F(Q+2),.62),(F(Q+5),.70)],.60,.2); add(drum,kick(.20,50,120,22,16),F(Q+8),.85); dk(49,[(F(Q+8),.55)],.22,.3); dk(55,[(F(Q+8),.6)],.34,.3); I(bass,58,[(F(Q+8),33,.8,.3)],.6,.2)
Q=t['N']; bass1(Q); strut(Q,4,1.12,TH3,(AM,E7),.22); organ(Q,3,((60,64,69),(59,62,68)),.34); bells(Q,TH3[:3],.20); stab(Q+36,(45,52,57,64,69),.66,.26); dk(49,[(F(Q+36),.55)],.20,.35); xyl(Q,[(38,81),(41,84),(44,88)],.22); I(drum,47,[(F(END-9)+k*B/4,43,.2+.1*k,.1) for k in range(3)],.8,.2)
exec(open("/home/claude/r29/lift29.py").read())
# ================================================================== one room, tails run on into the next round
ir=np.random.default_rng(5).normal(size=(int(1.7*SR),2))*np.exp(-tt(1.7)*4.0)[:,None]; ir=np.stack([filt(ir[:,c],[180,5600],'band') for c in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); n=len(wet); W_=filt(wet,140,'high'); verb=np.stack([fftconvolve(W_[:,c],ir[:,c])[:n] for c in (0,1)],1)
L0=int(round(LOOP*SR))
def loop(b): o=b[:L0].copy(); t_=b[L0:L0+min(L0,max(0,len(b)-L0))]; o[:len(t_)]+=t_; return o
stems={k:loop(np.asarray(v)) for k,v in dict(drum=drum,perc=perc,bass=bass,mus=mus,lead=lead,fx=fx,amb=nat,radio=radio,verb=verb,vox=vox).items()}; G=dict.fromkeys(stems,1.)
from scipy.ndimage import uniform_filter1d,maximum_filter1d
e=np.sqrt(np.maximum(0,uniform_filter1d((stems['vox'].mean(1)**2).astype(np.float64),int(.03*SR)))); e=np.clip(e/10**(-27/20),0,1); e=maximum_filter1d(e,int(.16*SR)); e=uniform_filter1d(e,int(.07*SR)); DUCK=1-.70*e
for k in ('drum','perc','bass','mus','lead','verb'): stems[k]=stems[k]*DUCK[:,None]
stems['radio']=stems['radio']*(1-.35*e)[:,None]; stems['fx']=stems['fx']*(1-.44*e)[:,None]; stems['amb']=stems['amb']*(1-.40*e)[:,None]

