if __name__=='__main__':
    o,S=sys.argv[1],[]
    for v in sys.argv[2].split(','):
        if v in T0 and v!='end': S+= [T0[v]+int(LN[v]*q) for q in (.05,.35,.7,.97)]
        elif '-' in v: r,st=(v.split('/')+['1'])[:2]; a,b=map(int,r.split('-')); S+=list(range(a,b,int(st)))
        else: S.append(int(v))
    w=int(sys.argv[3]) if len(sys.argv)>3 else 240; c=int(sys.argv[4]) if len(sys.argv)>4 else 6; h=w*16//9; Q=[]
    for i in S: f=cv2.resize(frame(i),(w,h),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{i} {at(i)[0]} {at(i)[1]}',(4,14),0,.42,(255,255,0),1,cv2.LINE_AA); Q.append(f)
    r=(len(Q)+c-1)//c; C=np.zeros((r*(h+3),c*(w+3),3),np.uint8)
    for j,f in enumerate(Q): C[j//c*(h+3):j//c*(h+3)+h,j%c*(w+3):j%c*(w+3)+w]=f
    Image.fromarray(C).save(o,quality=88); print(C.shape,len(MISS),'not sharpened yet')
