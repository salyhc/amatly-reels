import sys,os; sys.path[:0]=['/home/claude/r26','/home/claude/r12/ear','/home/claude/r2']; os.environ['TL']='tl26'; os.environ['DUR']='44'; os.chdir('/home/claude/r2')
S=open('/home/claude/r26/music26.py').read(); A=S[:S.index("SEMI={'A3'")]; B=S[S.index("def horn("):S.index("# ================================================================== the film itself")]+S[S.index("def tone(i"):S.index("# the films' own quiet sounds")]
exec(A+B)
from ear import name
def test(t,fn,d=1.2):
    fx[:]=0; wet[:]=0; fn(); a=int(F(24)*SR)-int(.1*SR); x=(fx+.0*wet)[a:a+int(d*SR)]; print(f'{t:26s} peak {np.abs(x).max():.2f} ',name(x))
