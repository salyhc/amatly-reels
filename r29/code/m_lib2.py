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

