# "Taksi": dutar, jaw harp, big drums, sleigh bells, strings. 24 frames a second, 144 beats a minute.
import sys; sys.path[:0]=['/home/claude/r26','/home/claude/r12/ear','/home/claude/r9']
exec(open('/home/claude/r9/music10.py').read().split('# ==================================================================')[0])
import json,glob,soundfile as sf
_m=open('/home/claude/r12/music13.py').read(); exec(_m[_m.index("SD='/home/claude"):_m.index("from snore import")])
from tl26 import *
from scipy.signal import butter,sosfiltfilt,resample_poly
F=lambda i:i/24.; LOOP=END/24.; B=60/120.; sw=B*.60; S=B/4; vox,nat,radio=zeros(),zeros(),zeros(); t0=T0
_w={}
def src(k):
    if k not in _w: x,r=sf.read(f'/home/claude/r26/clips/{k}.wav',always_2d=True); assert r==SR; _w[k]=np.stack([filt(x[:,c],80,'high') for c in (0,1)],1)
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

SEMI={'A1':-2.0,'A2':-2.0,'A3':-3.4,'B1':-3.0,'B3':-1.8,'C3':-4.0,'F1':-2.6,'F2':-2.4}
LEV={'A1':-11.6,'A2':-12.8,'A3':-12.8,'B1':-13.2,'B2':-14.4,'B3':-12.8,'C1':-13.4,'C2':-13.2,'C3':-12.8,'D1':-13.0,'D2':-13.0,'D3':-13.8,'E1':-13.6,'F1':-13.0,'F2':-13.0,'F3':-13.8,'F4':-13.4,'G1':-13.2,'G2':-13.0}
SAID=[]
def spoken(s,w,a,b,db=None,semi=None,pre=2.5,post=4.0):
    a0=max(0,a-pre); c0,L=CL[s][1],LN[s]; line(s,'G' if w=='O' else 'M',a0,b+post,(a,b),SEMI.get(s,0.) if semi is None else semi,LEV.get(s+w.lower(),LEV.get(s,-14.)) if db is None else db,.02,.07,1.5); SAID.append((s,a0,b+post))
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
# the films' own quiet sounds: wings, bells, snow, the room, the fireworks
for s_,g_ in (('A1',1.4),('A2',1.4),('A3',1.4),('B1',1.3),('B2',1.5),('B3',1.3),('C1',1.2),('C3',1.2),('D1',1.2),('D2',1.1),('D3',1.1),('E1',1.3),('F1',1.2),('F2',1.1),('F3',1.4),('F4',1.2),('G1',1.1),('G2',1.1),('H1',.80),('H2',1.4)): gaps(s_,g_)
t=t0; add(nat,cut('handA',14,56,.03,.05),F(t['C2']),1.2)
echo('A1',2,24,(.17,.35),.20,400,2600,-3.); echo('A2',35,56,(.17,.35),.18,400,2600,-2.6)
def munch(i,n,g=1.,a=58): add(nat,cut('saladA',a,a+n,.03,.06),F(i),3.0*g)     # the reindeer really chews (from the other take)
def works(i,k,a,b,g): add(nat,cut(k,a,b,.004,.12),F(i),g)                     # real fireworks from the clips
# 1 the flight
wind(-1,t['C1'],.20,240,1000,.02,.2,5); pass_(28,.42,.7,.8,-.8,700,220); pass_(58,.42,.7,-.8,.8,700,220)
for i in (27,39,51,63,75,87): flap(F(i),.36,(-.3,.3)[(i//12)%2],1.,0)
# 2 sold
wind(t['C1'],t['D1'],.14,240,900,.2,.1,7); Q=t['C2']; wh(F(Q),.24,400,1700,.45,1.4,.9,.6); sfx(F(SOLD),'impact-heavy-hard',.55); thud(F(SOLD),.55); ching(F(SOLD+2),.95)
# 3 mum's living room
Q=t['D1']; thud(F(Q),.45); sfx(F(Q),'whoosh-medium-hard',.5); jingle(Q+2,4,.5,3,4); jingle(t['D2']+40,3,.3,4,6)
# 4 the salad
Q=t['E1']; clock(Q-2,t['E2']+6,.24); munch(t['E2']+2,28,1.)
# 5 the balcony
Q=t['F1']; sfx(F(Q),'cinematic-slam-big',.28); wh(F(Q)+.05,.9,260,1200,.75,1.3,.9,.3,-.5); wind(Q,t['G1'],.20,240,900,.05,.2,9,.6); clock(t['F3']+2,t['F4']+4,.24); munch(t['F3']+2,15,.6,66)
# 6 midnight
Q=t['G1']; works(Q-1,'feastA',0,36,1.7); works(Q+30,'softA',2,42,1.3); works(t['G2']+34,'feastA',4,34,.8)
[clink(F(Q+3)+d,f,.35,.5,p) for d,f,p in ((0,2600,.2),(.07,3100,-.2),(.16,2850,.4))]
# 7 the meter runs
Q=t['H1']; sfx(F(METER),'pop-small-in',.8); tone(METER,988,.35,.30)
for k in range(1,END-METER):
    if (k<30 and k%5==0) or (k>=30 and (k-30)%3==0): tick(METER+k,.70 if k<30 else .55,.25)
sfx(F(CARD+1),'pop-medium-in',.35); sfx(F(CARD+6),'notification-success-pluck',.40)

# ================================================================== music: the sneaky little tune of the sofa Reel (120 beats a minute, A minor), now with sleigh bells: dutar, plucked strings, bassoon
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
# 1 the flight: the sneaky tune at full speed, sleigh bells on every eighth
bass1(0); dk(49,[(0.,.8)],.30,.35); oomf(0,8,[AM,E7],1.08); theme(0,TH1+TH2,1.08); hat(0,8,.26); jingle(0,16,.95,6); glock(0,[(0,88),(12,84),(24,83),(36,80),(48,81),(72,88)],.30)
# 2 where are they?
Q=t['B1']; stop(Q,.02); oomf(Q,3,[AM,E7],.62); jingle(Q,6,.40,6); [bsn(Q+k,m,.16,.55) for k,m in ((26,45),(30,44))]; stop(t['B2'],.01)
Q=t['B2']; [pz(Q+k,m,.5) for k,m in ((2,45),(8,44))]; dk(37,[(F(Q+34),.45)],.28,.3)
Q=t['B3']; stab(Q+2,(44,50,56),.50,.18); stop(Q+14,.05)
# 3 sold
Q=t['C1']; oomf(Q,2,[AM],.60); xyl(Q,[(0,76),(6,75),(12,76),(18,81)]); jingle(Q,4,.35,6)
Q=t['C2']; oomf(Q,2,[CM],.62); xyl(Q,[(0,79),(6,83),(12,84),(18,88)]); stop(SOLD-1,.01); tada(F(SOLD),.80)
Q=t['C3']; stop(Q,.05); trem((57,58,64,70),Q+4,t['D1'],.20,.72,.62,.4,3)
# 4 mum's living room
Q=t['D1']; stop(Q,.004); stab(Q,(45,57,63,69),.95,.5); dk(49,[(F(Q),.9)],.34,.5); I(lead,57,[(F(Q+4+k*4),m,.80,.16) for k,m in enumerate((69,68,67,66))]+[(F(Q+20),65,.84,.5)],.36,.35)
Q=t['D2']; oomf(Q,4,[AM,E7],.62); theme(Q,TH1,.60,False); hat(Q,4,.15); jingle(Q,8,.18,6)
Q=t['D3']; stop(Q,.02); [bsn(Q+k,m,.22,.62) for k,m in ((2,57),(10,56),(18,55),(26,54),(36,53),(42,52))]; [pz(Q+k,m,.45) for k,m in ((2,45),(18,43),(36,40))]
# 5 the salad: nothing, then the bassoon goes on eating
Q=t['E1']; stop(Q,.05)
Q=t['E2']; [bsn(Q+k,m,.15,.66) for k,m in ((0,45),(6,48),(12,47),(18,44))]; [pz(Q+k,m,.55) for k,m in ((0,33),(12,40))]; dk(37,[(F(Q+24),.4)],.26,.3)
# 6 the balcony
Q=t['F1']; stop(Q,.01); I(lead,61,[(F(Q),m,.80,.9) for m in (60,64,67,72)],.42,.4); I(lead,52,[(F(Q),m,.7,F(60)) for m in (60,64,67,72)],.40,.5); taiko([(F(Q),33,1.)],.9); jingle(Q,11,.7,6); dk(49,[(F(Q),.7)],.26,.4); glock(Q,[(0,84),(6,88),(12,91),(18,96),(30,91),(36,96)],.34)
Q=t['F2']; I(lead,48,[(F(Q),m,.55,F(30)) for m in (65,69,72)],.46,.5); I(bass,44,[(F(t['F1']),48,.7,F(30)),(F(Q),41,.7,F(30))],.6,.2)
Q=t['F3']; stop(Q,.06); [pz(Q+k,m,.40) for k,m in ((30,45),(33,44))]
Q=t['F4']; stop(Q+1,.02); [pz(Q+k,m,.55) for k,m in ((30,40),(33,33))]
# 7 midnight: the band in C, bells and brass
Q=t['G1']; stop(Q,.01); epic(Q,(60,64,67,72),36,((0,79,.92),(6,79,.78),(12,84,.92),(24,83,.80),(30,79,.80),(36,81,.84),(42,83,.86),(48,84,.92)),54); jingle(Q,9,.95,6); I(lead,14,[(F(Q),72,.9,2.),(F(Q+24),79,.7,2.)],.40,.5); dk(49,[(F(Q),.9)],.34,.4); glock(Q,[(0,96),(12,91),(24,95),(36,93),(48,96)],.34)
Q=t['G2']; stop(Q,.05)
for k,(c,r) in enumerate((((60,64,67,72),48),((59,62,67,71),43))): i=Q+24*k; pad(i,24,c,.60,.40); I(bass,44,[(F(i),r,.42,F(23))],.5,.3); [dutar(F(i+6*j),(c[(0,2,3,1)[j]]+12,),.42,.9,.40,.45,.12*(-1)**j,.5) for j in range(4)]; I(lead,9,[(F(i),c[3]+12,.40,.6)],.26,.6)
# 8 it is waiting
Q=t['H1']; stop(Q,.05); [bsn(Q+k,m,.17,.60) for k,m in ((6,45),(30,44))]; [pz(Q+k,m,.45) for k,m in ((6,33),(30,32))]
tada(F(CARD),.62); Q=t['H2']-6; bass1(Q); oomf(Q,4,[AM,E7],1.0); theme(Q,TH3,1.0); hat(Q,4,.24); jingle(Q,8,.8,6); I(drum,47,[(F(END-12)+k*B/4,43,.2+.1*k,.1) for k in range(4)],.8,.2)
lift(0,96,1.05); lift(t['B1'],t['B2'],1.5); lift(t['B2'],t['C1'],1.7); lift(t['C1'],t['D1'],1.35); lift(t['D1'],t['D2'],1.15); lift(t['D2'],t['D3'],1.35); lift(t['D3'],t['F1'],1.9); lift(t['F1'],t['F3'],1.25); lift(t['F3'],t['G1'],2.2); lift(t['G1'],t['G2'],1.0); lift(t['G2'],t['H1'],2.4); lift(t['H1'],CARD,1.8)

# ================================================================== one room, tails run on into the next round
ir=np.random.default_rng(5).normal(size=(int(1.7*SR),2))*np.exp(-tt(1.7)*4.0)[:,None]; ir=np.stack([filt(ir[:,c],[180,5600],'band') for c in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); n=len(wet); W_=filt(wet,140,'high'); verb=np.stack([fftconvolve(W_[:,c],ir[:,c])[:n] for c in (0,1)],1)
L0=int(round(LOOP*SR))
def loop(b): o=b[:L0].copy(); t_=b[L0:L0+min(L0,max(0,len(b)-L0))]; o[:len(t_)]+=t_; return o
stems={k:loop(np.asarray(v)) for k,v in dict(drum=drum,perc=perc,bass=bass,mus=mus,lead=lead,fx=fx,amb=nat,radio=radio,verb=verb,vox=vox).items()}; G=dict.fromkeys(stems,1.)
from scipy.ndimage import uniform_filter1d,maximum_filter1d
e=np.sqrt(np.maximum(0,uniform_filter1d((stems['vox'].mean(1)**2).astype(np.float64),int(.03*SR)))); e=np.clip(e/10**(-27/20),0,1); e=maximum_filter1d(e,int(.16*SR)); e=uniform_filter1d(e,int(.07*SR)); DUCK=1-.70*e
for k in ('drum','perc','bass','mus','lead','verb'): stems[k]=stems[k]*DUCK[:,None]
stems['radio']=stems['radio']*(1-.35*e)[:,None]; stems['fx']=stems['fx']*(1-.44*e)[:,None]; stems['amb']=stems['amb']*(1-.40*e)[:,None]
