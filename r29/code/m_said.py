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
