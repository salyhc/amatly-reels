SEMI={'A1O':-3.6,'A2O':-2.8,'A3O':-3.0,'B3O':-1.2,'C4O':-1.2,'D2O':-1.0,'H2O':-3.4,'I1O':-.6,'L3O':-.8,'F1M':-1.6,'F2M':-1.6,'H1M':-.8,'K1B':-2.4}          # the goose: always about the same deep voice; the buyer deeper than the young man
LEV={'A1O':-12.2,'A2O':-12.4,'A3O':-12.4,'B3O':-12.6,'C1O':-12.8,'C2O':-11.6,'C4O':-12.4,'C5M':-12.4,'D1M':-12.2,'D2O':-12.4,'F1M':-13.0,'F2M':-12.6,'H1M':-12.6,'H2O':-12.8,'H3M':-12.8,'I1O':-12.6,'I2M':-12.0,'K1B':-13.0,'L2O':-13.0,'L3O':-13.0,'L4O':-13.2,'M1O':-12.6,'M2M':-12.2}
#SAID
for _j,(_a,_b,_t,_x) in enumerate(SLO): spoken(f'w{_j}','O',_a,_b,-11.6,0.,1.0,4.)
#LIB2
#MUS
def click_(i,g=1.):              # the camera: a real shutter from the film itself, with a snap under it
    x=cut('hangB',16.7,22.6,.004,.05); x=x/np.abs(x).max(); add(fx,x,F(i)-.02,.80*g); add(wet,x,F(i)-.02,.10*g); shutter(F(i),.55*g); sfx(F(i)+.01,'mechanical-shutter-light',.45*g)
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
#LIFT
#END
