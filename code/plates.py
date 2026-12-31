# for every painting: a background version (near things taken away by filling from what lies behind) and a clean sky
import numpy as np,json,cv2,sys,os
os.makedirs('/home/claude/city/plates',exist_ok=True)
def fill(im,ok,it=12):      # push-pull filling
    im=im.astype(np.float32)*ok[...,None]; w=ok.astype(np.float32); P=[(im,w)]
    while min(P[-1][1].shape)>2:
        a,b=P[-1]; h,k=b.shape; h2,k2=(h+1)//2,(k+1)//2; A=cv2.resize(a,(k2,h2),interpolation=cv2.INTER_AREA); Bq=cv2.resize(b,(k2,h2),interpolation=cv2.INTER_AREA); P.append((A,Bq))
    c=P[-1][0]/np.maximum(P[-1][1],1e-6)[...,None]
    for a,b in P[-2::-1]:
        c=cv2.resize(c,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC); n=a/np.maximum(b,1e-6)[...,None]; m=np.clip(b*1.0,0,1)[...,None]; c=c*(1-m)+n*m
    return np.clip(c,0,255)
BORD={'flight':[0,151,190,240,310,430,588,1100,31000]}
def wide(car,L=1.15,Rr=.35,Uu=.35,Dd=.45):   # every car with the place of its painted shadow (sun from the right)
    n,_,st,_=cv2.connectedComponentsWithStats(cv2.dilate(car.astype(np.uint8),np.ones((2,2),np.uint8))); o=cv2.dilate(car.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,5)))
    for x,y,w,h,_a in st[1:]:
        cv2.rectangle(o,(int(x-L*w-1),int(y-Uu*h-1)),(int(x+w+Rr*w+1),int(y+h+Dd*h+1)),1,-1)
    return o
def run(scene,names,day=None):
    day=day or names[0]
    d=np.load(f'/home/claude/city/dep_{scene}.npy')
    for n in names:
        im=cv2.imread(f'/home/claude/city/out/{n}.png'); H,W=im.shape[:2]; z=cv2.resize(d,(W,H),interpolation=cv2.INTER_NEAREST)
        cv2.imwrite(f'/home/claude/city/plates/{n}.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,97])
        sky=(z<=0); sk=cv2.erode(sky.astype(np.uint8),np.ones((9,9),np.uint8)); s=fill(im,sk); cv2.imwrite(f'/home/claude/city/plates/{n}_sky.jpg',s.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96])
        # height of every painted point above the ground, from the 3D model
        J=json.load(open(f'/home/claude/city/dep_{scene}.json')); Pm=np.array(J['P']).reshape(4,4).T; Mm=np.array(J['M']).reshape(4,4).T; hh,ww=d.shape; U_,V_=np.meshgrid((np.arange(ww)+.5)/ww*2-1,1-(np.arange(hh)+.5)/hh*2); yw=((U_+Pm[0,2])*d/Pm[0,0])*Mm[1,0]+((V_+Pm[1,2])*d/Pm[1,1])*Mm[1,1]-d*Mm[1,2]+Mm[1,3]; gr=((d>0)&(yw<.38)&(d<2500)).astype(np.uint8)
        car=np.load(f'/home/claude/city/car_{scene}.npy') if os.path.exists(f'/home/claude/city/car_{scene}.npy') else np.zeros((H//4,W//4),np.uint8)
        if car.shape!=(H//4,W//4): car=cv2.resize(car,(W//4,H//4),interpolation=cv2.INTER_NEAREST)
        # ground: everything standing on it is taken away and closed from the ground around
        half=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA); g1=cv2.erode(cv2.resize(gr,(W//2,H//2),interpolation=cv2.INTER_NEAREST),np.ones((7,7),np.uint8)); g1[cv2.resize(wide(car),(W//2,H//2),interpolation=cv2.INTER_NEAREST)>0]=0; gp=fill(half,g1); cv2.imwrite(f'/home/claude/city/plates/{n}_gnd.jpg',gp.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95])
        # things that stand: eight ranges of distance
        zz=np.where(z<=0,3e4,z); zl=cv2.resize(zz,(W//4,H//4),interpolation=cv2.INTER_NEAREST); il=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); st=cv2.erode(1-cv2.resize(gr,(W//4,H//4),interpolation=cv2.INTER_NEAREST),np.ones((3,3),np.uint8)); cm=cv2.dilate(car.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,7))); s_=zl[(zl<2.9e4)&(st>0)]; q=np.quantile(s_,np.linspace(0,1,9)); q[0]=0; q[-1]=3.1e4; q=np.array(BORD.get(scene,q),float); cells=[]
        ed=cv2.dilate(zl,np.ones((5,5),np.uint8)); near=(zl<ed*.94)
        for k in range(8):
            base=((zl>=q[k])&(zl<q[k+1]*1.10)&(zl<2.9e4)&(cm==0)&(st>0)); ok=(base&(~near)).astype(np.uint8); ok=ok if ok.sum()>400 else base.astype(np.uint8); cells.append(fill(il,ok).astype(np.uint8) if ok.sum()>50 else gp[::2,::2][:H//4,:W//4].astype(np.uint8))
        at=np.vstack([np.hstack(cells[:4]),np.hstack(cells[4:])]); cv2.imwrite(f'/home/claude/city/plates/{n}_bg.jpg',at,[cv2.IMWRITE_JPEG_QUALITY,95]); json.dump([float(v) for v in q],open(f'/home/claude/city/plates/{scene}.json','w'))
        # the road without cars, in full size; at night made from the clean day road and the slow part of the night light, so painted light trails do not stand still
        cb=wide(car); big=cv2.resize(cb,(W,H),interpolation=cv2.INTER_NEAREST)>0; s2=np.clip(cv2.GaussianBlur(big.astype(np.float32),(0,0),7)*1.5-.1,0,1)[...,None]
        # the lines under the cars come from the 3D model, its light and colour from the painting around
        lay=cv2.imread(f'/home/claude/city/L_{scene}_nc.jpg'); lay=cv2.resize(lay,(W,H)) if lay.shape[:2]!=(H,W) else lay; f=4; w=(cv2.resize(1-big.astype(np.float32),(W//f,H//f),interpolation=cv2.INTER_AREA)>.99).astype(np.float32); g=lambda x:cv2.GaussianBlur(x,(0,0),11); A=cv2.resize(im.astype(np.float32),(W//f,H//f),interpolation=cv2.INTER_AREA); Bq=cv2.resize(lay.astype(np.float32),(W//f,H//f),interpolation=cv2.INTER_AREA); sat=lambda x:(x.max(2)-x.min(2))/(x.max(2)+1); dk=((A.mean(2)<170)&(Bq.mean(2)<120)&(sat(Bq)<.30)).astype(np.float32)*w+1e-4; ra=(g(A*dk[...,None])/g(dk)[...,None]+2)/(g(Bq*dk[...,None])/g(dk)[...,None]+2); cl=np.clip(lay*cv2.resize(ra,(W,H),interpolation=cv2.INTER_CUBIC),0,255); out=im*(1-s2)+cl*s2
        if day and n!=day and 'night' in n:
            dr=cv2.imread(f'/home/claude/city/plates/{day}_road.jpg').astype(np.float32); f=6; a=cv2.resize(out.astype(np.float32),(W//f,H//f),interpolation=cv2.INTER_AREA); b=cv2.resize(dr,(W//f,H//f),interpolation=cv2.INTER_AREA); ra=np.clip((a+3)/(b+3),0,2.2); ra=np.dstack([cv2.medianBlur(ra[...,c].astype(np.float32),5) for c in range(3)]); 
            hv=[cv2.medianBlur(np.clip(ra[...,c]*100,0,255).astype(np.uint8),17).astype(np.float32)/100 for c in range(3)]; ra=np.minimum(ra,np.dstack(hv)*1.10); ra=cv2.GaussianBlur(ra,(0,0),1.6); out=np.clip(dr*cv2.resize(ra,(W,H),interpolation=cv2.INTER_CUBIC),0,255)
        cv2.imwrite(f'/home/claude/city/plates/{n}_road.jpg',out.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,96]); print(n,'layers',[round(float(v)) for v in q],flush=True)
if __name__=='__main__': run(sys.argv[1],sys.argv[2:])
