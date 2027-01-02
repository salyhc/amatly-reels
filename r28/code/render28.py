import sys,subprocess,time,os; sys.path[:0]=['/home/claude/r28']
import ed28 as D
k,a,b=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); t=time.time(); o=f'/home/claude/r28/part_{k}.mp4'; q=f'/home/claude/r28/tmp_{k}.mp4'
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','24','-i','-','-c:v','libx264','-preset','veryfast','-crf','9','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',q],stdin=subprocess.PIPE)
for i in range(a,b): p.stdin.write(D.frame(i).tobytes())
p.stdin.close(); p.wait(); os.replace(q,o) if p.returncode==0 else sys.exit(1); print('part',k,b-a,'frames',round(time.time()-t),'s')
