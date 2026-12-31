import cv2,numpy as np,sys,os
from up import x2
def grade(im,sat=1.0,con=1.0,gam=1.0):
    f=im.astype(np.float32)/255; f=np.power(f,gam); l=f.mean(2,keepdims=True); f=l+(f-l)*sat; f=(f-.5)*con+.5; return np.clip(f*255,0,255).astype(np.uint8)
def go(n,o,**k):
    im=cv2.imread(f'raw/{n}.jpg'); g=x2(im).astype(np.float32); b=cv2.resize(im,(g.shape[1],g.shape[0]),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    bl=cv2.GaussianBlur(b,(0,0),2.2); b=b+.55*(b-bl)                      # plain enlargement, sharpened: keeps slabs, joints, brush marks
    m=np.clip(.58*g+.42*b,0,255).astype(np.uint8); m=cv2.resize(m,(2160,3840),interpolation=cv2.INTER_AREA); m=grade(m,**k); cv2.imwrite(f'out/{o}.png',m); cv2.imwrite(f'out/{o}.jpg',m,[cv2.IMWRITE_JPEG_QUALITY,95]); print(o,m.shape,os.path.getsize(f'out/{o}.jpg'),flush=True)
J=[('avenue_morning','01_Avenue_morning'),('avenue_evening','02_Avenue_sunset'),('avenue_night','03_Avenue_night'),('avenue_snow','04_Avenue_snow'),('walk_b','05_Footpath_day'),('walk_evening','06_Footpath_evening'),('flight_b','07_From_the_air_day'),('flight_night','08_From_the_air_night'),('square_b','09_Fountain_square_sunset'),('alem_a','10_Alem_day'),('alem_evening','11_Alem_evening'),('yard_b','12_House_yard_day'),('yard_evening','13_House_yard_evening'),('boulevard_day','14_Boulevard_day')]
if __name__=='__main__':
    w=sys.argv[1:]
    for a,b in J:
        if not w or b[:2] in w: go(a,b)
