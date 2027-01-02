SEMI={'A1O':-3.4,'A3O':-3.6,'A6O':-2.0,'B5O':-3.4,'B8O':-3.2,'B9O':-3.2,'C3O':-4.0,'C4O':-2.2,'C5O':-3.0,'C6O':-3.6,'C7O':-4.0,'D5O':-2.4,'E5O':-2.2,'E6O':-2.0,'I2O':-.6,'I4O':-2.0,'A4M':-.8,'E2M':-2.0,'G2M':.8,'G3M':.8,'G4M':1.4,'I3M':-.6,'E1B':-2.2,'E4B':-1.6}          # the goose: always the same deep voice, higher only when it shouts; the buyer deeper than the young man
LEV={'A1O':-12.0,'A3O':-12.2,'A4M':-12.0,'A6O':-12.6,'B4O':-12.4,'B5O':-12.8,'B6M':-12.4,'B7O':-12.4,'B8O':-12.2,'B9O':-12.0,'C3O':-12.2,'C4O':-12.4,'C5O':-12.2,'C6O':-12.0,'C7O':-11.8,'D4O':-12.8,'D5O':-12.6,'D6M':-12.4,'E1B':-12.6,'E2M':-12.4,'E3M':-12.6,'E4B':-12.2,'E5O':-11.4,'E6O':-11.0,'G2M':-12.2,'G3M':-12.2,'G4M':-12.0,'I1O':-12.6,'I2O':-12.4,'I3M':-12.0,'I4O':-12.0}
#SAID
#LIB2
#MUS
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
#LIFT
#END
