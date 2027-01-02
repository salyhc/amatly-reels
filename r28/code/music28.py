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
    if k not in _w: x,r=sf.read(f'/home/claude/r28/clips/{k}.wav',always_2d=True); assert r==SR; _w[k]=np.stack([filt(x[:,c],80,'high') for c in (0,1)],1)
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

SEMI={'A1O':-3.6,'A2O':-2.8,'A3O':-3.0,'B3O':-1.2,'C4O':-1.2,'D2O':-1.0,'H2O':-3.4,'I1O':-.6,'L3O':-.8,'F1M':-1.6,'F2M':-1.6,'H1M':-.8,'K1B':-2.4}          # the goose: always about the same deep voice; the buyer deeper than the young man
LEV={'A1O':-12.2,'A2O':-12.4,'A3O':-12.4,'B3O':-12.6,'C1O':-12.8,'C2O':-11.6,'C4O':-12.4,'C5M':-12.4,'D1M':-12.2,'D2O':-12.4,'F1M':-13.0,'F2M':-12.6,'H1M':-12.6,'H2O':-12.8,'H3M':-12.8,'I1O':-12.6,'I2M':-12.0,'K1B':-13.0,'L2O':-13.0,'L3O':-13.0,'L4O':-13.2,'M1O':-12.6,'M2M':-12.2}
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
for _j,(_a,_b,_t,_x) in enumerate(SLO): spoken(f'w{_j}','O',_a,_b,-11.6,0.,1.0,4.)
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
CLK=[]
def click_(i,g=1.):              # the camera: a real shutter from the film itself, with a snap under it
    x=cut('hangB',16.7,22.6,.004,.05); x=x/np.abs(x).max(); add(fx,x,F(i)-.02,1.7*g); add(wet,x,F(i)-.02,.14*g); shutter(F(i),1.1*g); sfx(F(i)+.01,'mechanical-shutter-light',.9*g); CLK.append(i)
def bed(k,a,b,n0,n1,g,x=6):      # a quiet place: one piece of a clip's own sound again and again, film frames a..b
    q=a
    while q<b: n=min(n1-n0,b-q); add(nat,cut(k,n0,n0+n,x/24.,x/24.),F(q),g) if n>x*2 else None; q+=n1-n0-x
def cricket(i,g=.16,pan=.45,f=4400,n=4):      # tuned until the recogniser is sure: cricket, 0.96
    for c_ in range(n): q=tt(.018); y=(np.sin(2*np.pi*f*q)+.22*np.sin(4*np.pi*f*q))*np.sin(np.pi*q/.018)**.7; add(fx,y,F(i)+c_*.030,g*(.6+.1*c_),pan);
def air(a,b,v): d=F(b)-F(a); q=tt(d); x=np.random.default_rng(1).normal(size=(len(q),2))*(np.minimum(1,q/.03)*np.minimum(1,(d-q)/.1))[:,None]*v; add(fx,x,F(a),1.)      # a still evening
def snap(i,g=1.,pan=.2):         # fingers
    q=tt(.07); r=np.random.default_rng(int(i*7)+1); y=filt(r.normal(size=len(q)),[1500,5200],'band')*np.exp(-q*95); y=y/np.abs(y).max()+.55*np.sin(2*np.pi*1950*q)*np.exp(-q*120); add(perc,y,F(i),.55*g,pan); add(wet,y,F(i),.20*g)
def acc(i,L,g=.42,rev=.3): I(lead,21,[(F(i+o),m,v,F(d)) for o,m,d,v in L],g,rev)
def splash(i,g=1.):              # real water from the film's own clips, three layers, and a small thump (the recogniser hears: water, splash)
    for k,a_,b_,dt,v,p in (('legsA',0,28,0.,1.,-.15),('legsB',50,80,.05,1.,.15),('legsA',20,46,.10,1.,.0),('legsB',20,48,.28,.55,-.2)): x=cut(k,a_,b_,.008,.14); x=x/np.abs(x).max(); add(fx,x,F(i)+dt,.62*g*v,p); add(wet,x,F(i)+dt,.10*g*v)
    q=tt(.3); n=filt(np.random.default_rng(1).normal(size=len(q)),[60,300],'band'); add(fx,n/np.abs(n).max()*np.minimum(1,q/.004)*np.exp(-q*14),F(i),.50*g)
def slosh(i,k,a_,b_,g=.5,p=0.): x=cut(k,a_,b_,.008,.08); x=x/np.abs(x).max(); add(fx,x,F(i),g,p); add(wet,x,F(i),.10*g,0.)
def drip(i,g=.3,f=900,pan=0.): bubble(F(i),f,.6*g,pan); add(wet,0*tt(.01),F(i),0.)
S1=[(E4,E4),(G4,E4),(D4,C4),(A3,None)]; S2=[(C4,C4),(D4,D4s),(E4,None),(E4,G4s)]; S3=[(E4,E4),(G4,E4),(D4,B3),(A3,A3)]
def strut(i,n,g=1.,L=None,ch=None,h=.20,sn=1.,dbl=True):        # the walk of a great artist: plucked bass, dutar, fingers that snap
    oomf(i,n,list(ch or (AM,E7)),.92*g); theme(i,(L or S1)[:n],.92*g,dbl); dk(42,[(F(i)+k*B+(sw if j else 0),(.30,.46)[j]) for k in range(n) for j in (0,1)],h*g)
    for k in range(1,n,2): snap(i+k*12,.95*g*sn)

# ---------------------------------------------------------------- the places themselves
for s_,g_ in (('A1',1.5),('A2',1.5),('A3',1.5),('A4',2.4),('B1',5.0),('B2',4.0),('B3',1.2),('C1',1.3),('C2',1.3),('C3',3.0),('C4',1.2),('C5',1.2),('D1',1.4),('D2',1.4),('E1',1.8),('E2',1.8),('F1',1.2),('F2',1.1),('H1',1.2),('H2',1.2),('H3',1.2),('I2',1.1),('K1',1.3),('K2',1.3),('L1',.35),('L2',1.3),('L3',1.3),('L4',1.3),('M1',1.1),('M2',1.1),('M3',1.3)): gaps(s_,g_)
def works(i,k,a,b,g): add(nat,cut(k,a,b,.02,.15),F(i),g)
t=t0
bed('handA',t['F1'],t['K1'],2,88,2.6); bed('backA',t['P1'],t['C1'],84,104,1.3,4)
# 1 the fountain
birds(-2,t['A4'],.040,2); steps(t['A1']+18,t['A2'],7,.20,120,1400); steps(t['A2']+5,t['A2']+24,7,.20,120,1400); steps(t['A3']+2,t['A3']+14,5,.24,120,1400); wh(F(t['A4'])-.06,.42,900,260,.75,1.3,.9,.75); wh(F(t['A4'])+.02,.30,300,1700,.55,1.2,.9,.5)
splash(t['A4']+2,1.15); Q=t['B1']; [drip(Q+k,.30*v,f,p) for k,v,f,p in ((3,1.,820,-.3),(8,.8,1050,.3))]; slosh(Q+9,'splashA',22,36,.34)
Q=t['B2']; [(slosh(Q+k,c_,a_,a_+9,.40,p),bubble(F(Q+k)+.05,f,.16),bubble(F(Q+k)+.13,f*1.25,.12)) for k,c_,a_,p,f in ((1,'legsA',2,-.3,420),(8,'legsB',52,.3,360),(15,'legsA',26,-.2,460))]
click_(t['P1'],1.); Q=t['B3']; drip(Q+1,.24,980,.3); drip(Q+22,.24,760,-.3)
# 2 the crossing
engine(t['C1'],t['P2'],.55); horn(t['C1']+15,.15,.34,-.5,(392,494)); horn(t['C2']+20,.14,.46,.5,(440,554)); horn(t['C3'],.36,.70,-.25); horn(t['C3']+4,.24,.55,.5,(349,440)); horn(t['C3']+10,.12,.40,-.5,(392,494)); horn(t['C4']+21,.20,.42,.5,(440,554)); horn(t['C5']+14,.26,.50,-.4)
click_(t['P2'],1.); horn(t['D1']+1,.14,.30,.6,(392,494)); horn(t['D1']+28,.16,.22,-.6,(440,554))
# 3 bench and roof
birds(t['E1'],t['P3'],.055,6); [wh(F(t[s_])+.02,.20,600,2200,.40,1.3,.9,.5) for s_ in ('E1','E2')]; click_(t['P3'],1.); click_(t['P4'],1.)
# 4 the rainbow, the artist at work
Q=t['F1']; sfx(F(Q+2),'shimmer-long-sparkle',.55); Q=t['G1']; [flap(F(Q+k),.44,(-.3,.3)[j%2],1.,0) for j,k in enumerate((-5,0))]; click_(Q+13,.8); Q=t['G2']; thud(F(Q),.32); sfx(F(Q+1),'foley-fabric-slide',.9); click_(Q+15,.8); Q=t['G3']; flap(F(Q),.46,0.,1.,0); wh(F(Q)+.02,.18,500,1900,.45,1.3,.9,.5); click_(Q+6,.8); click_(t['P5'],1.)
# 5 sold
for j,i_ in enumerate(DINGS): ding(F(i_),.80); tone(i_,(784,988,1175)[j],.5,.34,(-.2,.1,.3)[j])
sfx(F(t['I2']-2),'money-register',.62); Q=t['J']; wh(F(Q)+.10,.50,300,1500,.70,1.3,.9,.6); sfx(F(Q+1),'pop-small-in',.45)
for j,i_ in enumerate(STAMP): sfx(F(i_+3),'impact-medium-firm',.80); add(drum,kick(.16,60,150,24,20),F(i_+3),.62); sfx(F(i_+3),'money-coin-drop',.34,(-.3,.3)[j%2],1+.06*j)
# 6 the buyers
Q=t['K1']; steps(Q,Q+40,6.5,.16,100,1100,seed=8); steps(Q+3,Q+40,7.5,.14,100,1100,seed=9); bed('buyersA',Q,t['L1']-2,86,138,1.1)
Q=t['L1']; air(Q,t['P6'],.0042); [cricket(Q+k,.28) for k in (2,10.9,19.8)]; cricket(t['L2']+12.5,.07)
click_(t['P6'],1.05); sfx(F(t['P6']+2),'shimmer-long-bright',.60); cricket(t['M3']+2,.07)
# 7 the last ad
Q=t['N']; wh(F(Q)+.06,.26,400,1700,.50,1.3,.9,.6); click_(SUR,1.05); sfx(F(SUR+1),'pop-medium-in',.35); sfx(F(BAH+1),'pop-medium-in',.55); sfx(F(BAH+2),'money-coin-drop',.55); sfx(F(HIT),'impact-heavy-firm',.85); thud(F(HIT),.55); ching(F(HIT+3),.75); sfx(F(CARD+1),'notification-success-pluck',.34)

# ================================================================== the music: a slow proud walk in A minor (120 beats a minute), dutar, plucked strings, fingers; an accordion for the artist
bass1(0); dk(49,[(0.,.7)],.26,.35); strut(0,5,1.12,S1+[(C4,None)],(AM,DM)); Q=t['A3']; trem((57,60,64),Q+6,t['A4'],.26,.80,.52,.4,3); I(drum,47,[(F(Q+12)+k*B/4,43+k%3,.22+.07*k,.1) for k in range(8)],.9,.2); stop(t['A4'],.012)
Q=t['B1']; [bsn(Q+k,m,.26,.60) for k,m in ((6,45),(13,40))]; Q=t['B2']; [pz(Q+k,m,.66) for k,m in ((3,45),(10,48),(17,47))]; xyl(Q,[(3,76),(10,79),(17,78)],.26)
Q=t['P1']; bass1(Q); strut(Q+6,4,.84,S2,(AM,E7),.14,1.,False); stop(t['C1'],.02)
# the count: it climbs a half step every time, and the cars lose their patience
for a_,b_,r_ in ((t['C1'],t['C2'],33),(t['C2'],t['C3'],34),(t['C4'],t['C5'],35)): pulse(a_,b_,r_,.70,6)
clock(t['C1'],t['C3'],.55); stab(t['C3'],(46,53,58,62),.46,.20); trem((59,62,65),t['C4'],t['C5'],.20,.62,.46,.4,3); stop(t['C5'],.012)
Q=t['P2']; bass1(Q); wah(F(Q+4),[(B3,0.,.14),(58,.20,.34)],0,.62,59); pz(t['D1']+2,45,.5); stop(t['D1']+6,.05)
# "Bu ... sungat."
Q=t['D2']; acc(Q,[(0,45,7,.6),(8,60,5,.5),(8,64,5,.5),(16,60,5,.5),(16,64,5,.5),(24,45,6,.6)],.40); acc(Q,[(0,76,7,.72),(8,75,3,.62),(12,76,3,.62),(16,77,3,.66),(20,76,3,.62),(24,72,3,.60),(27,69,3,.62)],.40)
Q=t['E1']; bass1(Q); strut(Q,4,1.10,S1,(AM,DM),.20); acc(Q,[(6,60,4,.6),(6,64,4,.6),(18,60,4,.6),(18,64,4,.6),(30,62,4,.6),(30,65,4,.6),(42,62,4,.6),(42,65,4,.6)],.34); stop(t['F1'],.02)
# the rainbow: for a moment everything is beautiful
Q=t['F1']; I(lead,46,[(F(Q)+k*.046,m,.60+.01*k,.9) for k,m in enumerate((48,52,55,60,62,64,67,72,74,76,79,84,86,88,91,96))],.62,.5); pad(Q,34,(60,64,67,72),.66,.46); pad(Q+34,20,(60,65,69,72),.66,.46); pad(Q+52,15,(59,62,67,71),.66,.44); I(bass,44,[(F(Q),48,.45,F(33)),(F(Q+34),41,.45,F(18)),(F(Q+52),43,.45,F(14))],.6,.3); glock(Q,[(8,88),(20,91),(34,93),(44,88),(54,86)],.24); stop(t['G1'],.02)
# the artist at work: a small tango
Q=t['G1']; [pz(Q+k,m,.90) for k,m in ((0,45),(9,45),(12,52),(18,45),(24,40),(33,40),(36,47),(42,40))]; acc(Q,[(0,76,8,.80),(9,75,3,.66),(12,76,5,.76),(18,77,5,.78),(24,76,8,.78),(33,74,3,.66),(36,72,5,.74),(42,71,5,.74)],.46); acc(Q,[(k,m,3,.56) for k in (6,18,30,42) for m in ((60,64) if k<24 else (62,68))],.34); snap(Q+12,.8); snap(Q+36,.8)
Q=t['P5']; stab(Q,(45,52,57,60),.52,.18); acc(Q,[(0,69,6,.8),(0,60,6,.7)],.40)
# who shall buy that?
Q=t['H1']; stop(Q,.05); pz(Q+2,33,.42); Q=t['H2']; [bsn(Q+k,m,.20,.52) for k,m in ((1,45),(9,48),(17,47),(25,44))]; Q=t['H3']; trem((45,48,52),Q+2,Q+30,.14,.60,.50,.4,3); heart(F(Q+5),.9); heart(F(Q+20),1.1); stop(t['I1'],.012)
Q=t['I2']; stab(Q+1,(45,51,57,63),.50,.20); pz(Q+14,44,.4)
Q=t['J']; bass1(Q); strut(Q,5,1.0,S3+[(E4,G4s)],(AM,E7),.20,1.,True)
for j,i_ in enumerate(STAMP): I(lead,61,[(F(i_+3),m,.80,.16) for m in ((57,60,64),(59,62,65),(60,64,67),(62,65,69),(64,68,71))[j]],.40,.35)
# the buyers
Q=t['K1']; stop(Q,.02); oomf(Q,4,[AM,DM],.62); [bsn(Q+k,m,.18,.50) for k,m in ((0,45),(6,48),(12,50),(18,51),(24,52),(30,50),(36,48),(42,45))]; hat(Q,4,.12); stop(t['K2']+1,.05)
# nothing. then the count of a band leader, and heaven opens
[snap(t[s_],.85) for s_ in ('L2','L3','L4')]
Q=t['P6']; HV=((0,30,(53,57,60,65,69),41),(30,24,(55,59,62,67,71),43),(54,42,(60,64,67,72,76),48))
for a_,n_,c_,r_ in HV: I(lead,52,[(F(Q+a_),m,.70,F(n_)*.99) for m in c_],.60,.6); I(lead,48,[(F(Q+a_),m,.56,F(n_)*.99) for m in c_[1:]],.50,.5); I(bass,44,[(F(Q+a_),r_,.6,F(n_)*.98)],.66,.3)
I(lead,46,[(F(Q)+k*.040,m,.66,1.2) for k,m in enumerate((53,57,60,65,69,72,77,81,84,89,93,96))],.60,.5); dk(49,[(F(Q),.6)],.24,.5); glock(Q,[(4,96),(10,93),(16,89),(22,84),(54,96),(60,91),(66,88)],.22); [dn(Q+30+k,m,.44,1.0,.46) for k,m in ((0,67),(8,71),(16,74),(24,76),(32,79),(40,76),(48,72))]; stop(t['M3'],.12)
Q=t['M3']; [pz(Q+k,m,.72) for k,m in ((3,45),(9,46),(15,47))]
Q=t['N']; pz(SUR,48,.7); stab(HIT,(45,52,57,64,69),.80,.30); dk(49,[(F(HIT),.8)],.30,.35); G0=HIT+6; bass1(G0); strut(G0,4,1.10,S1,(AM,E7),.22); acc(G0,[(6,60,4,.6),(6,64,4,.6),(18,60,4,.6),(18,64,4,.6),(30,62,4,.6),(30,68,4,.6),(42,62,4,.6),(42,68,4,.6)],.34); I(drum,47,[(F(END-12)+k*B/4,43,.2+.1*k,.1) for k in range(4)],.8,.2); xyl(CARD+10,[(2,81),(6,84),(10,81),(14,84),(18,88)],.20)
exec(open('/home/claude/r28/lift.py').read())

# ================================================================== one room, tails run on into the next round
ir=np.random.default_rng(5).normal(size=(int(1.7*SR),2))*np.exp(-tt(1.7)*4.0)[:,None]; ir=np.stack([filt(ir[:,c],[180,5600],'band') for c in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); n=len(wet); W_=filt(wet,140,'high'); verb=np.stack([fftconvolve(W_[:,c],ir[:,c])[:n] for c in (0,1)],1)
L0=int(round(LOOP*SR))
def loop(b): o=b[:L0].copy(); t_=b[L0:L0+min(L0,max(0,len(b)-L0))]; o[:len(t_)]+=t_; return o
stems={k:loop(np.asarray(v)) for k,v in dict(drum=drum,perc=perc,bass=bass,mus=mus,lead=lead,fx=fx,amb=nat,radio=radio,verb=verb,vox=vox).items()}; G=dict.fromkeys(stems,1.)
from scipy.ndimage import uniform_filter1d,maximum_filter1d
e=np.sqrt(np.maximum(0,uniform_filter1d((stems['vox'].mean(1)**2).astype(np.float64),int(.03*SR)))); e=np.clip(e/10**(-27/20),0,1); e=maximum_filter1d(e,int(.16*SR)); e=uniform_filter1d(e,int(.07*SR)); DUCK=1-.70*e
for i_ in CLK:
    a_=int((F(i_)-.03)*SR); n_=int(.20*SR); w_=np.ones(n_)*.38; k_=int(.02*SR); w_[:k_]=np.linspace(1,.38,k_); w_[-int(.06*SR):]=np.linspace(.38,1,int(.06*SR)); DUCK[a_:a_+n_]=np.minimum(DUCK[a_:a_+n_],w_)      # the band makes room for the camera
for k in ('drum','perc','bass','mus','lead','verb'): stems[k]=stems[k]*DUCK[:,None]
stems['radio']=stems['radio']*(1-.35*e)[:,None]; stems['fx']=stems['fx']*(1-.44*e)[:,None]; stems['amb']=stems['amb']*(1-.40*e)[:,None]
