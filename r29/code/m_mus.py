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
