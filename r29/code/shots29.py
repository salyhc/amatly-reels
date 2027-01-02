# ================================================================ the shots
def film(sh,k,z,fx,fy,ox=540,oy=960,sk=(0,0)): c,a=CL[sh]; return warp(FR(c,int(round(a+k*SP.get(sh,1.)))),cam(z,fx,fy,ox,oy,sk))
def kick_(k,t,a,d=9.): return a*math.exp(-(k-t)/d*2.2) if k>=t else 0.
def bang(k,i,L): a=sum(kick_(k,t,v) for t,v in L); return (a*math.sin(i*2.7+.4),a*math.sin(i*3.3+1.9))
P_=lambda k,n,p=1.3: eio(k/(n-1.),p)
def mixf(n,a,b,w): return cv2.addWeighted(FR(n,a),1-w,FR(n,b),w,0)
# ---------------------------------------------------------------- 1 the merry-go-round
def turn(n,a,b,w,bl,C):          # the armchair flies round: two frames in one, blurred along the turn; the man and the towers stay sharp
    f=mixf(n,a,b,w); g=cv2.blur(f,(int(bl)*2+1,1)); g=cv2.blur(g,(int(bl)+1,1)); h,w_=f.shape[:2]; xx,yy=np.meshgrid(np.arange(w_,dtype=np.float32)/w_*1080,np.arange(h,dtype=np.float32)/h*1920); m=np.clip((xx-340)/70,0,1)*np.clip((yy-500)/70,0,1)*np.clip((1760-yy)/60,0,1); m=m[...,None]; return warp((f*(1-m)+g*m).astype(np.uint8),C)
def sA1(k,n,i): return film('A1',k,1.02+.05*P_(k,n,1.1),600,900,575,930)
def sA2(k,n,i):
    C=cam(1.07+.05*k/n,600,900,570,920); f=28+2*k
    if f in (44,46,48,50): a,b,w,bl={44:(45,46,.5,34),46:(47,48,.35,60),48:(47,48,.72,60),50:(50,51,.5,30)}[f]; return turn('spinA',a,b,w,bl,C)
    return warp(FR('spinA',f),C)
def sA3(k,n,i): return film('A3',k,1.24+.06*P_(k,n),640,800,545,820)
def sA4(k,n,i): return film('A4',k,1.30+.03*k/n,300,880,460,860,bang(k,i,((3,10),)))
def sA5(k,n,i):
    C=cam(1.10+.08*k/n,640,900,565,900); f=109+2*k
    if f in (115,117,119,121): a,b,w,bl={115:(115,116,.5,34),117:(118,120,.35,60),119:(118,120,.72,60),121:(121,122,.5,30)}[f]; return turn('spinA',a,b,w,bl,C)
    return warp(FR('spinA',f),C)
def sA6(k,n,i): return film('A6',k,1.20+.32*eio(k/(n-6.),1.5),730,700,580,760)
# ---------------------------------------------------------------- 2 the roof
def sB1(k,n,i): return film('B1',k,1.05+.05*P_(k,n),560,1000,545,1040)
def sB2(k,n,i): return film('B2',k,1.58+.05*k/n,352,640,490,800,bang(k,i,((6,7),)))
def sB3(k,n,i): return film('B3',k,1.44+.04*k/n,540,1230,540,1000)
def sB4(k,n,i): return film('B4',k,1.66+.03*k/n,690,1130,590,880,bang(k,i,((1,7),)))
def sB5(k,n,i): return film('B5',k,1.44+.05*P_(k,n),520,1200,540,980)
def sB6(k,n,i): return film('B6',k,1.64+.05*P_(k,n),372,1080,480,860,bang(k,i,((1,10),)))
def sB7(k,n,i): return film('B7',k,1.66+.10*P_(k,n),690,1120,560,880)
def sB8(k,n,i): return film('B8',k,1.13+.07*P_(k,n),600,900,555,900,bang(k,i,((0,10),)))
def sB9(k,n,i): u=eio(seg(k,8,26),1.6); return film('B9',k,1.20+.10*u,620-230*eio(seg(k,17,31),1.5),860+250*u,545,880,bang(k,i,((7,12),)))
def sB10(k,n,i): return film('B10',k,1.03-.03*P_(k,n),540,900,540,900)
# ---------------------------------------------------------------- 3 the autumn park
def sC1(k,n,i): return film('C1',k,1.14+.16*P_(k,n),640,1180,555,1010,bang(k,i,((7,4),(19,7))))
def sC2(k,n,i): return film('C2',k,1.20-.10*eo(k/12.),600,1080,550,990,bang(k,i,((3,24),(9,16))))
def sC3(k,n,i): return film('C3',k,1.48+.04*k/n,735,760,570,850,bang(k,i,((1,9),)))
def sC4(k,n,i): return film('C4',k,1.12+.05*P_(k,n),560,860,545,900)
def run_(k,i,a): return (a*.5*math.sin(i*1.05),a*abs(math.sin(i*.52))-a*.5)             # the camera runs too
def sC5(k,n,i): return film('C5',k,1.12+.02*k/n,540,860,540,880,plus(run_(k,i,16),bang(k,i,((1,10),))))
def sC6(k,n,i): return film('C6',k,1.32+.02*k/n,580,830,545,850,plus(run_(k,i,18),bang(k,i,((1,12),))))
def sC7(k,n,i): return film('C7',k,1.54+.03*k/n,640,820,545,830,plus(run_(k,i,20),bang(k,i,((1,15),))))
# ---------------------------------------------------------------- 4 the airport at sunset
def sD1(k,n,i): return film('D1',k,1.16+.07*P_(k,n),540,1120,540,960)
def sD2(k,n,i): return film('D2',k,1.62+.03*k/n,540,1090,540,850,bang(k,i,((1,10),)))
def sD3(k,n,i): return film('D3',k,1.22+.04*k/n,520,1260,540,980)
def sD4(k,n,i): return film('D4',k,1.60+.04*k/n,560,1230,545,900)
def sD5(k,n,i): return film('D5',k,1.66+.06*P_(k,n),560,1215,545,890)
def sD6(k,n,i): return film('D6',k,1.10+.24*P_(k,n,1.2),560,920,540,850)
def sD7(k,n,i): return film('D7',k,1.60-.42*eio(k/(n-1.),1.5),545,1180,540,960)
# ---------------------------------------------------------------- 5 the new owner
def sE1(k,n,i): return film('E1',k,1.22+.04*k/n,430,980,530,920)
def sE2(k,n,i): return film('E2',k,1.56+.03*k/n,600,1090,545,860,bang(k,i,((1,11),)))
def sE3(k,n,i): return film('E3',k,1.60+.08*P_(k,n),600,1080,545,860)
def sE4(k,n,i): return film('E4',k,1.26+.03*k/n,380,960,520,900)
def sE5(k,n,i): return film('E5',k,1.05+.05*P_(k,n),620,820,560,850,plus(shake(i,9),bang(k,i,((2,10),))))
def sE6(k,n,i): return film('E6',k,1.34+.05*P_(k,n),640,640,575,760,plus(shake(i,10),bang(k,i,((1,16),))))
def sG1(k,n,i): return film('G1',k,1.05+.02*k/n,520,960,540,940)
def sG2(k,n,i): return film('G2',k,1.22+.02*k/n,430,930,520,880)
def sG3(k,n,i): return film('G3',k,1.40+.02*k/n,370,900,500,850)
def sG4(k,n,i): return film('G4',k,1.60+.02*k/n,320,880,490,830)
# ---------------------------------------------------------------- the phone in his hand: the app stands where the film is green, turned with the hand
_gl={}
def rect(n,i):                   # centre, size and turn of the green glass in the 1440x2560 frame
    if (n,i) not in _gl:
        f=raw(n,i); a_=f.astype(np.int16); g=((a_[...,1]-np.maximum(a_[...,0],a_[...,2]))>70).astype(np.uint8); g=cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((9,9),np.uint8)); g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); c=max(cv2.findContours(g,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea); (x,y),(w,h),an=cv2.minAreaRect(cv2.convexHull(c))
        if w>h: w,h,an=h,w,an-90
        an=(an+90)%180-90
        _gl[(n,i)]=np.array((x*2,y*2,w*2,h*2,an))
    return _gl[(n,i)]
def glass(n,i): L=[rect(n,j) for j in range(max(0,i-2),min(last(n),i+2)+1)]; return np.mean(L,0)
def phone(sh,k,pg,C):
    c,a=CL[sh]; fr=warp(FR(c,a+k),C); z=C[0]; q=z*W/1440.; x,y,w,h,an=glass(c,a+k); x,y,w,h=x*q+C[1],y*q+C[2],w*q+3,h*q+3; s=w/886.; hh=h/s; t_=math.radians(an); co,si=math.cos(t_)*s,math.sin(t_)*s; top=0.
    M=np.float32([[co,-si,x-co*443+si*(hh/2+top)],[si,co,y-si*443-co*(hh/2+top)]])
    a_=fr.astype(np.int16); g=a_[...,1]-np.maximum(a_[...,0],a_[...,2]); key=np.clip((g-40)/80.,0,1).astype(np.float32); yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(xx-x)*math.cos(t_)+(yy-y)*math.sin(t_); v=-(xx-x)*math.sin(t_)+(yy-y)*math.cos(t_); key*=np.clip(w/2+14-np.abs(u),0,1)*np.clip(h/2+14-np.abs(v),0,1)      # only the glass, never the trees
    P2=cv2.warpAffine(cv2.GaussianBlur(pg,(0,0),max(.01,.40/s-.3)) if s<.8 else pg,M,(W,H),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    near=(np.clip(w/2+22-np.abs(u),0,1)*np.clip(h/2+22-np.abs(v),0,1))[...,None]; d=fr.copy(); d[...,1]=np.minimum(a_[...,1],np.maximum(a_[...,0],a_[...,2])+6).clip(0,255).astype(np.uint8); d=(d*near+fr*(1-near)).astype(np.uint8)
    key=cv2.GaussianBlur(key,(0,0),.8)[...,None]; return np.ascontiguousarray((d*(1-key)+P2*key).astype(np.uint8))
def sH(k,n,i):
    u=eio(seg(k,1,13),2.); z=1.16+(2.02-1.16)*u+.03*k/n; sk=bang(i-STAMP,i,((3,16),)) if i>=STAMP else (0,0); gx,gy=545,960; tx=540-gx*z+sk[0]; ty=(940+(925-940)*u)-gy*z+sk[1]; return phone('H',k,U.page(i-STAMP),(z,tx,ty))
# ---------------------------------------------------------------- 6 sold, and the last word
def sI1(k,n,i): return film('I1',k,1.22+.10*P_(k,n),640,1010,550,900)
def sI2(k,n,i): return film('I2',k,1.50+.04*k/n,700,960,570,850)
def sI3(k,n,i): return film('I3',k,1.56+.03*k/n,290,930,480,840)
def sI4(k,n,i): return film('I4',k,1.60+.10*P_(k,n),700,960,560,840,bang(k,i,((2,9),)))
@lru_cache(None)
def nback0(): f=warp(FR('moversA',158),cam(1.70,700,960,560,840)); g=cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA); g=cv2.GaussianBlur(g,(0,0),5); return (cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC).astype(np.float32)*.42).clip(0,255).astype(np.uint8)
def sN(k,n,i): return np.ascontiguousarray(warp(nback0(),cam(1.02+.12*k/n,540,900,540,900)))
# ---------------------------------------------------------------- the price tag on its string
PAPER,EDGE,DARK,REDP,GREENP=(253,247,232),(214,40,48),(34,30,32),(214,40,48),(18,140,80)
TW,TH=330,236
@lru_cache(None)
def tagspr(now,old,cut):         # cut 0..1: how far the red line has run through the old price
    ss=2.; pad=40; w,h=TW,TH; im=Image.new('RGBA',(int((w+2*pad)*ss),int((h+2*pad)*ss)),(0,0,0,0)); X=lambda *p:[(int((x+pad)*ss),int((y+pad)*ss)) for x,y in p]; c=58
    P=X((c,0),(w-c,0),(w,c),(w,h-18),(w-5,h-5),(w-18,h),(18,h),(5,h-5),(0,h-18),(0,c)); m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(P,fill=255); a=np.array(m).astype(np.float32); sd=cv2.GaussianBlur(np.roll(a,int(10*ss),0),(0,0),12*ss)*.50; o=np.zeros(a.shape+(4,),np.float32); o[...,3]=sd; im=Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im)
    d.polygon(P,fill=PAPER+(255,)); q=12; P2=X((c+5,q),(w-c-5,q),(w-q,c+5),(w-q,h-q-10),(w-q-10,h-q),(q+10,h-q),(q,h-q-10),(q,c+5)); d.line(P2+P2[:1],fill=(GREENP if now=='MUGT' else EDGE)+(255,),width=int(5*ss),joint='curve')
    hx,hy=X((w/2,34))[0]; r=int(13*ss); d.ellipse((hx-r-int(5*ss),hy-r-int(5*ss),hx+r+int(5*ss),hy+r+int(5*ss)),fill=(196,160,90,255)); d.ellipse((hx-r,hy-r,hx+r,hy+r),fill=(70,54,38,255))
    txt=now; free=now=='MUGT'; fs={1:138,2:138,3:134}.get(len(txt),118); f=F(XB,fs*ss); tw=f.getlength(txt)
    while tw>(w-50)*ss: fs-=2; f=F(XB,fs*ss); tw=f.getlength(txt)
    base_=X((0,(176 if free else 166)))[0][1]; x0=im.width/2-tw/2; d.text((x0,base_),txt,font=f,fill=(GREENP if free else REDP)+(255,),anchor='ls')
    if not free: d.text((im.width/2,X((0,213))[0][1]),'TMT',font=F(XB,44*ss),fill=DARK+(255,),anchor='ms')
    if cut>0: x1=x0-14*ss; x2=x0+tw+14*ss; y=base_-fs*.36*ss; d.line((x1,y+16*ss,x1+(x2-x1)*min(1,cut),y+16*ss-32*ss*min(1,cut)),fill=(20,20,22,255),width=int(14*ss))
    return E.Spr(np.array(im),ss)
# when the tag is on the screen: film frames in..out, where it hangs, how it leaves
HANG=[(0,T0['A4']+17,0,0,'up'),(T0['B3']+2,T0['B9']+28,0,0,'drop'),(T0['C3'],T0['C7']+LN['C7'],0,0,'cut'),(T0['E2'],T0['E6']+LN['E6']-3,0,0,'up'),(T0['I3'],END,0,0,'cut')]
POS={'A1':(212,548),'A2':(212,548),'A3':(316,538),'A4':(560,400),'B3':(862,345),'B4':(850,400),'B5':(850,420),'B6':(850,420),'B7':(850,420),'B8':(262,350),'B9':(262,350),'C3':(880,285),'C4':(900,290),'C5':(850,400),'C6':(850,400),'C7':(850,400),'E2':(232,320),'E3':(232,320),'E4':(232,300),'E5':(222,320),'E6':(212,300),'I3':(800,400),'I4':(840,380),'N':(540,250)}
SCL={'A1':.80,'A2':.80,'A3':.90,'N':1.5}
def swing(i,t0,a=.34,f=1.15,d=1.5): u=(i-t0)/24.; return a*math.exp(-d*u)*math.cos(2*math.pi*f*u) if u>=0 else 0.
def tag(fr,i,sh):
    for a,b,_,_,how in HANG:
        if not a<=i<b: continue
        ev=[e for e in TAG if a-1<=e[0]<b]; cur=[e for e in ev if i>=e[0]]; nxt=[e for e in ev if i<e[0]]; x,y=POS.get(sh,(850,400)); first=ev[0][0]; drop=first-5 if ev[0][1]=='' else a
        if i<drop: return
        k=pop(i+1,drop,2.1,.52); yy=-260+(y+260)*k; rot=swing(i,drop+2,.20)+sum(swing(i,e[0],.26*(-1)**j) for j,e in enumerate(cur[1:] if ev[0][1]=='' else cur)); sx=1.; cutl=0.; now=cur[-1][2] if cur else (ev[0][1] or ev[0][2]); op=1.
        if nxt and nxt[0][1]:
            r=nxt[0][0]-i
            if r<=7: cutl=(8-r)/4.
            if r<=2: sx=(.62,.16)[int(2-max(1,math.ceil(r)))]
        if cur and cur[-1][1]:
            r=i-cur[-1][0]
            if r<3: sx=(.30,.78,1.04)[int(r)]
        z=SCL.get(sh,1.)
        if cur and i-cur[-1][0]<8: z*=1+.20*math.exp(-(i-cur[-1][0])/2.6)
        if how=='up' and i>=b-6: yy-=(i-b+7)**2*14
        if how=='drop' and i>=b-20: q=(i-b+20)/20.; yy+=1750*q*q; rot+=2.3*q*q                  # the string breaks: the price falls with the armchair
        broke=how=='drop' and i>=b-20; L_=yy-34*z; xa=x+rot*-60
        if L_>0 and not broke: cv2.line(fr,(int(x+40),-4),(int(x+math.sin(rot)*0),int(L_-6)),(46,36,28),7,cv2.LINE_AA); cv2.line(fr,(int(x+40),-4),(int(x),int(L_-6)),(226,206,160),3,cv2.LINE_AA)
        E.draw(fr,tagspr(now,'',round(cutl,2)),x,yy,s=z,rot=rot,ax=.5,ay=(40+34)/(TH+80.),sx=sx); return
# ---------------------------------------------------------------- «next day», «3 months later» …
CARDS=[(T0['B1'],30,'Ertesi gün'),(T0['C1'],28,'3 aýdan soň'),(T0['D1'],32,'Ýene 1 aýdan soň')]
def cards(fr,i):
    for a,n,tx in CARDS:
        if a<=i<a+n: k=pop(i,a,3.,.6); E.draw(fr,words(tx,118 if len(tx)<13 else 104,WHITE),540,330,s=.70+.30*k,rot=-.045*(1-.35*min(1,k)),op=min(1,(i-a+1)/2.)*min(1,(a+n-i)/3.))
