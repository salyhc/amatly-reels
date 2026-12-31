# the cover: goose and Father Frost over the city, the sky goes on above the picture (mirrored) so that the words have room
import sys; sys.path[:0]=['/home/claude/r26']
import ed26 as D,cv2,numpy as np
from PIL import Image
R='/home/claude/r26/'
def make(name,src,z,fx,fy,ox,oy,L,y0,sz,dark=.30,lh=1.12):
    im=cv2.cvtColor(cv2.imread(R+src),cv2.COLOR_BGR2RGB); s=1080/im.shape[1]*z; tx=min(0,max(1080-1080*z,ox-fx*z)); ty=max(1920-1920*z,oy-fy*z)
    fr=cv2.warpAffine(im,np.float64([[s,0,tx],[0,s,ty]]),(1080,1920),flags=cv2.INTER_AREA if s<.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    y=np.arange(1920.)[:,None]; g=1-dark*np.clip(1-np.abs(y-y0)/440.,0,1); fr=np.ascontiguousarray(np.clip(cv2.LUT(fr,D.LUT)*g[...,None],0,255).astype(np.uint8)); fr=np.ascontiguousarray(D.crisp(fr))
    D.E.draw(fr,D.words(L,sz,(D.WHITE,D.YEL)),540,y0); Image.fromarray(fr).save(R+name,quality=94,subsampling=0); return Image.fromarray(fr)
V=[make('cover_a.jpg','src/talk_2x.png',1.32,640,520,540,980,'Sugunlar\nhany?!',490,190),
   make('cover_b.jpg','src/home_2x.png',1.10,540,960,540,1010,'Sekiz stul\ndiýdim!',470,170),
   make('cover_c.jpg','src/fly_2x.png',1.30,480,600,500,1000,'Sugunlar\nhany?!',470,190)]
o=[]
for im in V: a=im.resize((360,640),Image.LANCZOS); b=im.crop((0,240,1080,1680)).resize((300,400),Image.LANCZOS); q=Image.new('RGB',(670,640),'black'); q.paste(a,(0,0)); q.paste(b,(366,0)); o.append(np.array(q))
Image.fromarray(np.hstack(o)).save(R+'big/cov.jpg',quality=90)
