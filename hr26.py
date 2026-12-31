# every film frame sharpened to 1440x2560 with the strong anime model (Real-ESRGAN animevideov3 x2, OpenVINO bf16, about .8 s a frame).  hr24.py clip[:from-to] ...
import sys,os,cv2,time,threading
sys.path.insert(0,'/home/claude/r26/tools'); from fast import Fast
R='/home/claude/r26/'; u=Fast(2); t0=time.time(); done=0
def save(o,g): cv2.imwrite(o+'.part.jpg',g,[cv2.IMWRITE_JPEG_QUALITY,96]); os.replace(o+'.part.jpg',o)
for a in sys.argv[1:]:
    n,_,r=a.partition(':'); lo,hi=(map(int,r.split('-')) if r else (0,10**6)); os.makedirs(f'{R}hi/{n}',exist_ok=True); c=cv2.VideoCapture(f'{R}clips/{n}.mp4'); i=-1
    while 1:
        ok,f=c.read(); i+=1
        if not ok or i>hi: break
        o=f'{R}hi/{n}/{i:03d}.jpg'
        if i<lo or os.path.exists(o): continue
        g=u(f); threading.Thread(target=save,args=(o,g)).start(); done+=1
    print(a,i,'frames',done,round(time.time()-t0),'s',flush=True)
