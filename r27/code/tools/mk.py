# ncnn weights of realesr-animevideov3-x2 -> ONNX (for the fast OpenVINO engine)
import numpy as np,onnx,struct
from onnx import helper as h,numpy_helper as nh,TensorProto as T
M='/home/claude/r19/tools/esr/models/realesr-animevideov3-x2'; b=open(M+'.bin','rb').read(); p=0; I=[]; N=[]; x='in'; k=0
for l in open(M+'.param').read().split('\n')[2:]:
    q=l.split()
    if not q: continue
    a=dict(s.split('=') for s in q[4:] if '=' in s)
    if q[0]=='Convolution':
        n=int(a['0']); w=int(a['6']); f,=struct.unpack_from('<I',b,p); p+=4
        if f==0x01306B47: W=np.frombuffer(b,np.float16,w,p).astype(np.float32); p+=(w*2+3)//4*4
        else: assert f==0,hex(f); W=np.frombuffer(b,np.float32,w,p); p+=w*4
        B=np.frombuffer(b,np.float32,n,p); p+=n*4; c=w//n//9
        I+=[nh.from_array(W.reshape(n,c,3,3).copy(),f'w{k}'),nh.from_array(B.copy(),f'b{k}')]; N.append(h.make_node('Conv',[x,f'w{k}',f'b{k}'],[f'c{k}'],kernel_shape=[3,3],pads=[1,1,1,1])); x=f'c{k}'; k+=1
    elif q[0]=='PReLU':
        s=np.frombuffer(b,np.float32,int(a['0']),p); p+=len(s)*4; I.append(nh.from_array(s.reshape(-1,1,1).copy(),f's{k}')); N.append(h.make_node('PRelu',[x,f's{k}'],[f'r{k}'])); x=f'r{k}'
print('bytes',p,len(b),'convs',k); assert p==len(b)
I+=[nh.from_array(np.array([1,1,4,4],np.float32),'sc'),nh.from_array(np.zeros(0,np.float32),'roi')]
N+=[h.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),h.make_node('Resize',['in','roi','sc'],['up'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric'),h.make_node('Add',['ps','up'],['x4'])]
v=np.array([-.09375,.59375,.59375,-.09375],np.float32); K=np.outer(v,v)[None,None].repeat(3,0); I.append(nh.from_array(K,'kd')); N.append(h.make_node('Conv',['x4','kd'],['out'],kernel_shape=[4,4],strides=[2,2],pads=[1,1,1,1],group=3))
g=h.make_graph(N,'esr',[h.make_tensor_value_info('in',T.FLOAT,[1,3,1280,720])],[h.make_tensor_value_info('out',T.FLOAT,[1,3,2560,1440])],I); m=h.make_model(g,opset_imports=[h.make_opsetid('',16)]); m.ir_version=9; onnx.checker.check_model(m); onnx.save(m,'esrx2.onnx')
