import cv2,numpy as np
R='/home/claude/r26/hi/'
def yel(im,x0,x1,y0,y1):
    h=cv2.cvtColor(im[y0:y1,x0:x1],cv2.COLOR_BGR2HSV); m=((h[...,0]>=16)&(h[...,0]<=32)&(h[...,1]>110)&(h[...,2]>150)).astype(np.uint8)*255
    return m
out=[]
for n,fs in (('balconyA',(2,10,20,32,50,60,75,88)),('balconyB',(86,95,105,115,124))):
    row=[]
    for f in fs:
        im=cv2.imread(f'{R}{n}/{f:03d}.jpg'); H,W=im.shape[:2]
        m=yel(im,250,700,550,950); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); k,lab,st,cen=cv2.connectedComponentsWithStats(m)
        L=sorted([(st[i][4],i) for i in range(1,k)],reverse=True)[:3]; print(n,f,[(int(a),[int(v) for v in st[i][:4]]) for a,i in L])
        if L:
            x,y,w,h=[int(v) for v in st[L[0][1]][:4]]; x+=250; y+=550; c=im[max(0,y-15):y+h+15,max(0,x-15):x+w+15]; row.append(cv2.resize(c,(300,int(300*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC))
    hh=max(r.shape[0] for r in row); row=[cv2.copyMakeBorder(r,0,hh-r.shape[0],0,6,cv2.BORDER_CONSTANT) for r in row]
    while len(row)<8: row.append(np.zeros_like(row[0]))
    out.append(np.hstack(row))
cv2.imwrite('big/lamp0.jpg',np.vstack(out),[cv2.IMWRITE_JPEG_QUALITY,92])
