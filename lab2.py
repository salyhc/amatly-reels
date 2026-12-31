exec(open('/home/claude/r26/sndlab.py').read())
def chime(i,f,g,dec=2.6,d=1.8,k=((1.,1.,1.),(2.0,.55,1.7),(2.76,.40,2.4),(5.40,.22,4.5),(8.93,.10,8.))):
    q=tt(d); y=sum(a_*np.sin(2*np.pi*f*r_*q)*np.exp(-q*dec*m_) for r_,a_,m_ in k)*np.minimum(1,q/.0015); y=y+filt(np.random.default_rng(3).normal(size=len(q)),[2500,7000],'band')*np.exp(-q*300)*.35; add(fx,y/np.abs(y).max(),F(i),.42*g); add(wet,y/np.abs(y).max(),F(i),.2*g)
test('chime 659/523',lambda:[chime(24,659.3,.8),chime(36,523.3,.8)],2.4)
test('chime 784/622',lambda:[chime(24,784,.8),chime(36,622.3,.8)],2.4)
test('chime 988/784 fast',lambda:[chime(24,988,.8,3.5),chime(33,784,.8,3.)],2.0)
test('ching x2',lambda:[ching(F(24),1.),ching(F(34),1.)],2.0)
import soundfile as sf
for n,a,b in (('wideA',.2,2.),('wideA',2.,4.),('airA',7.8,9.6),('runA',3.0,3.9),('arriveA',2.0,3.4),('endA',4.,6.5),('doorB',3.1,4.6),('shootA',1.0,1.5),('shootB',1.0,1.6),('giftA',6.6,8.6)):
    x,r=sf.read(f'/home/claude/r26/clips/{n}.wav'); x=x[int(a*r):int(b*r)]; print(f'{n:8s}{a:4.1f}-{b:4.1f} {20*np.log10(np.sqrt((x**2).mean())+1e-9):6.1f} dB',name(x/np.abs(x).max()*.5,r))
