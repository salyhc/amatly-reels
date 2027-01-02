# "Taksi": dutar, jaw harp, big drums, sleigh bells, strings. 24 frames a second, 144 beats a minute.
import sys; sys.path[:0]=['/home/claude/r28','/home/claude/r12/ear','/home/claude/r9']
exec(open('/home/claude/r9/music10.py').read().split('# ==================================================================')[0])
import json,glob,soundfile as sf
_m=open('/home/claude/r12/music13.py').read(); exec(_m[_m.index("SD='/home/claude"):_m.index("from snore import")])
from tl28 import *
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

