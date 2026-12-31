import sys; sys.path.insert(0,'/home/claude/r26'); import ed26 as D,numpy as np
from PIL import Image
S=[int(v) for v in sys.argv[2].split(',')]; w=int(sys.argv[3]) if len(sys.argv)>3 else 640
Image.fromarray(np.hstack([np.array(Image.fromarray(D.frame(i)).resize((w,w*16//9),Image.LANCZOS)) for i in S])).save(sys.argv[1],quality=92); print(S,len(D.MISS))
