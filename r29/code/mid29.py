yv=np.arange(H,dtype=np.float32)[:,None]; TOP=np.clip(1-yv/620.,0,1)
SHOT={s:globals()['s'+s] for s,_,_,_ in SH}
_x=np.arange(256.)/255; LUT=np.clip(255*(_x**.95)*1.015-1,0,255).round().astype(np.uint8)
def crisp(f,a=.42,s=1.0): return cv2.addWeighted(f,1+a,cv2.GaussianBlur(f,(0,0),s),-a,0)          # the last touch of sharpness, under the words
FLASH=T0['G1']+5                                                  # his photo
SLOG=[(CARD+4,'Surat,'),(CARD+10,'baha,'),(CARD+16,'boldy!')]
def slogan(fr,i):
    f=F(XB,104*1.5); ws=[f.getlength(t_)/1.5 for _,t_ in SLOG]; gap=30; x=540-(sum(ws)+2*gap)/2
    for (t_,tx),w in zip(SLOG,ws):
        if i>=t_: q=pop(i,t_,3.4,.6); E.draw(fr,words(tx,104,YEL),x+w/2,760,s=.72+.28*q,op=min(1,(i-t_+1)/2.))
        x+=w+gap
def frame(i):
    i%=N; sh,k,n=at(i); fr=SHOT[sh](k,n,i); fr=crisp(cv2.LUT(fr,LUT)) if sh!='N' else fr; h=(1-seg(i,HOOK-5,HOOK)) if i<HOOK else 0.
    if h>0: fr=(fr*(1-.30*TOP*h)[...,None]).astype(np.uint8)
    fr=np.ascontiguousarray(fr)
    if 0<=i-FLASH<5: flash(fr,(.92,.55,.28,.12,.05)[i-FLASH])
    tag(fr,i,sh)
    if i<HOOK: q=pop(i+6,0,3.,.7); E.draw(fr,words('{“Gymmat”}\ndiýip gitseň…',116,WHITE),540,310,s=.92+.08*q,op=h)
    cards(fr,i); subs(fr,i)
    if sh=='N':
        q2=pop(i,CARD-1,2.6,.60); brand(fr,540,985,1.75*(.80+.20*q2),min(1,(i-CARD+2)/3.)); slogan(fr,i); q3=pop(i,CARD+22,3.,.6); E.draw(fr,words('App Store-da mugt',84,WHITE,fn=XB),540,1190,s=.85+.15*q3,op=min(1,max(0,(i-CARD-21)/3.)))
    return fr
