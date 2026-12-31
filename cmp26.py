# python3 cmp26.py out.mp4 "label|clip|frames" ...   the same scene from several tools, one after the other, each with its own sound
import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
sys.path[:0]=['/home/claude/r26','/home/claude/r14','/home/claude/r2']
import eng as E
F=ImageFont.truetype(E.FD+'InterDisplay-Bold.otf',46)
def lab(t):
    im=Image.new('RGBA',(1080,130),(0,0,0,0)); d=ImageDraw.Draw(im); w=F.getlength(t); d.rounded_rectangle((540-w/2-34,18,540+w/2+34,104),43,fill=(10,10,12,225)); d.text((540-w/2,32),t,font=F,fill=(255,255,255,255)); return np.array(im)
o=sys.argv[1]; P=[x.split('|') for x in sys.argv[2:]]; p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p big/cmp_v.mp4'.split(),stdin=subprocess.PIPE); A=[]
for t,c,n in P:
    L=lab(t); a=L[...,3:]/255.; cap=cv2.VideoCapture(f'clips/{c}.mp4'); k=0
    while k<int(n):
        ok,f=cap.read()
        if not ok: break
        f=cv2.resize(f,(1080,1920),interpolation=cv2.INTER_CUBIC) if f.shape[:2]!=(1920,1080) else f.copy(); f[180:310]=(f[180:310]*(1-a)+L[...,2::-1]*a).astype(np.uint8); p.stdin.write(f.tobytes()); k+=1
    m=int(k/24*48000); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'clips/{c}.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,np.float32).reshape(-1,2); x=np.vstack([x,np.zeros((max(0,m-len(x)),2),np.float32)])[:m]; A.append(x*(.10/(np.sqrt((x**2).mean())+1e-6))); print(t,k)
p.stdin.close(); p.wait(); y=np.clip(np.vstack(A),-.98,.98).astype(np.float32); subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ac','2','-ar','48000','-i','-','big/cmp.wav'],input=y.tobytes())
subprocess.run(f'ffmpeg -y -v error -i big/cmp_v.mp4 -i big/cmp.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart {o}'.split())
