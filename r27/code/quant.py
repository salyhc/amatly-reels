# the sharpening network in 8 bit (VNNI): calibrated on crops of today's films
import openvino as ov,nncf,numpy as np,cv2,time,random
random.seed(3); c=ov.Core(); m=c.read_model('/home/claude/r24/tools/esrx2.onnx'); print([ (o.get_type_name(),o.get_friendly_name()) for o in m.get_ordered_ops()][-14:])
L=['flyA','alemB','walkB','eveA','nightB','snowA','yardA','lampB','backB','endB','handA']; D=[]
for n in L:
    v=cv2.VideoCapture(f'clips/{n}.mp4'); N=int(v.get(7))
    for k in range(6):
        v.set(1,random.randrange(N)); ok,f=v.read()
        if not ok: continue
        y,x=random.randrange(1280-320),random.randrange(720-320); D.append(np.ascontiguousarray(f[y:y+320,x:x+320,::-1].transpose(2,0,1)[None].astype(np.float32)/255))
m.reshape({0:[1,3,320,320]}); t=time.time()
ds=nncf.Dataset(D); conv=[o.get_friendly_name() for o in m.get_ordered_ops() if o.get_type_name() in('Convolution','GroupConvolution')]; print(len(conv),conv[0],conv[-2:],len(D))
q=nncf.quantize(m,ds,preset=nncf.QuantizationPreset.MIXED,subset_size=len(D),fast_bias_correction=True,ignored_scope=nncf.IgnoredScope(names=[conv[0],conv[-2],conv[-1]]))
q.reshape({0:[1,3,1280,720]}); ov.save_model(q,'tools/esr_int8.xml',compress_to_fp16=False); print('quantized in',round(time.time()-t),'s')
