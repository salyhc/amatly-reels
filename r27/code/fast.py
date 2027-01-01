# sharpening with the 8-bit network (1.5 s a frame here) + correction of the soft colour part, so nothing drifts
import openvino as ov,numpy as np,cv2
class Fast:
    def __init__(s,th=2):
        c=ov.Core(); s.m=c.compile_model('/home/claude/r27/tools/esr_int8.xml','CPU',{'INFERENCE_NUM_THREADS':th,'PERFORMANCE_HINT':'LATENCY','INFERENCE_PRECISION_HINT':'f32'}); s.r=s.m.create_infer_request()
    def __call__(s,f):
        a=np.ascontiguousarray(f[:,:,::-1].transpose(2,0,1)[None].astype(np.float32)/255); o=s.r.infer({0:a})[s.m.output(0)][0].transpose(1,2,0)[:,:,::-1]*255
        H,W=f.shape[:2]; lo=cv2.resize(o,(W//4,H//4),interpolation=cv2.INTER_AREA); li=cv2.resize(f.astype(np.float32),(W//4,H//4),interpolation=cv2.INTER_AREA); d=cv2.GaussianBlur(li-lo,(0,0),3); o=o+cv2.resize(d,(W*2,H*2),interpolation=cv2.INTER_LINEAR)
        return np.clip(o+.5,0,255).astype(np.uint8)
