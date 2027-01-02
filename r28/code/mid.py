yv=np.arange(H,dtype=np.float32)[:,None]; BOT=np.clip((yv-1180)/420.,0,1); TOP=np.clip(1-yv/620.,0,1)
SHOT={s:globals()['s'+s] for s,_,_,_ in SH}
_x=np.arange(256.)/255; LUT=np.clip(255*(_x**.95)*1.015-1,0,255).round().astype(np.uint8)
def crisp(f,a=.42,s=1.0): return cv2.addWeighted(f,1+a,cv2.GaussianBlur(f,(0,0),s),-a,0)          # the last touch of sharpness, under the words
CLICK=[T0[p] for p in ('P1','P2','P3','P4','P5','P6')]           # the photos: a white flash, and the print is there
FL=(1.,.62,.34,.16,.07)
PRE={'B2':20,'G1':13,'G2':15,'G3':6}                              # flashes of the phone inside a shot
def frame(i):
    i%=N; sh,k,n=at(i); fr=SHOT[sh](k,n,i); fr=crisp(cv2.LUT(fr,LUT)) if sh!='N' else fr; h=(1-seg(i,HOOK-5,HOOK)) if i<HOOK else 0.
    if h>0: fr=(fr*(1-.30*TOP*h)[...,None]).astype(np.uint8)
    fr=np.ascontiguousarray(fr)
    for c_ in CLICK:
        if 0<=i-c_<5: flash(fr,FL[i-c_])
    if sh in PRE and 0<=k-PRE[sh]<3: flash(fr,(.50,.24,.10)[k-PRE[sh]])
    if i<HOOK: q=pop(i+6,0,3.,.7); E.draw(fr,words('Dostuň surata\n{düşürende…}',112,WHITE),540,318,s=.92+.08*q,op=h)
    if sh=='I1': pills(fr,i)
    subs(fr,i)
    if sh=='N':
        slogan(fr,i)
        if i>=CARD: q2=pop(i,CARD,2.4,.62); brand(fr,540,1512+50*(1-q2),1.16,min(1,(i-CARD+1)/4.)); E.draw(fr,words('App Store-da mugt',60,WHITE,fn=BD),540,1624+50*(1-q2),op=min(1,(i-CARD+1)/4.))
    return fr
