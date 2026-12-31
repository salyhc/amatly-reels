import sys; sys.path[:0]=['/home/claude/r26','/home/claude/r26/tools']
import ed26 as D,cv2,numpy as np,os
from PIL import Image
R='/home/claude/r26/'
def pic(p):
    if p.endswith('.png') or p.startswith('hi'): return cv2.cvtColor(cv2.imread(R+p),cv2.COLOR_BGR2RGB)
    q=R+p.replace('.jpg','_c.png')
    if not os.path.exists(q):
        from esr2 import Up
        cv2.imwrite(q,Up(1,True,200)(cv2.imread(R+p),768))
    return cv2.cvtColor(cv2.imread(q),cv2.COLOR_BGR2RGB)
V=[]
for n,p,z,fx,fy,ox,oy,tx,y0,sz in eval(open(R+'cov.txt').read()):
    im=pic(p); s=1080/im.shape[1]*z; C=D.cam(z,fx,fy,ox,oy); fr=cv2.warpAffine(im,np.float64([[s,0,C[1]],[0,s,C[2]]]),(1080,1920),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    y=np.arange(1920.)[:,None]; g=1-.36*np.clip(1-np.abs(y-y0)/420.,0,1); fr=np.ascontiguousarray(np.clip(cv2.LUT(fr,D.LUT)*g[...,None],0,255).astype(np.uint8)); fr=np.ascontiguousarray(D.crisp(fr)); D.E.draw(fr,D.words(tx,sz,(D.WHITE,D.YEL)),540,y0); V.append(fr); Image.fromarray(fr).save(f'{R}cover_{n}.jpg',quality=94,subsampling=0)
o=[]
for f in V: im=Image.fromarray(f); a=im.resize((360,640),Image.LANCZOS); b=im.crop((0,240,1080,1680)).resize((480,640),Image.LANCZOS); q=Image.new('RGB',(850,640),'black'); q.paste(a,(0,0)); q.paste(b,(366,0)); o.append(np.array(q))
os.makedirs(R+'big',exist_ok=True); Image.fromarray(np.hstack(o)).resize((850*len(o)*2//3,427),Image.LANCZOS).save(R+'big/cov.jpg',quality=90)
