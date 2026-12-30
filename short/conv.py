import zipfile,pickle,numpy as np,onnx
from onnx import helper as h,numpy_helper as nh,TensorProto as T
z=zipfile.ZipFile('dl/g.pth');root=z.namelist()[0].split('/')[0]
def reb(st,off,size,stride,*a):
  n=int(np.prod(size));return st[off:off+n].reshape(size)
class U(pickle.Unpickler):
  def find_class(s,m,n):
    if n=='_rebuild_tensor_v2':return reb
    if n=='OrderedDict':
      import collections;return collections.OrderedDict
    if n=='FloatStorage':return np.float32
    if n=='HalfStorage':return np.float16
    raise ValueError((m,n))
  def persistent_load(s,p):return np.frombuffer(z.read(f'{root}/data/{p[2]}'),p[1]).astype(np.float32)
sd=U(z.open(f'{root}/data.pkl')).load();sd=sd.get('params_ema',sd.get('params',sd))
idx=sorted({int(k.split('.')[1]) for k in sd});print(len(idx),sd['body.0.weight'].shape)
N=[];I=[];x='x'
for i in idx:
  w=sd[f'body.{i}.weight']
  if w.ndim==4:
    I+=[nh.from_array(w.copy(),f'w{i}'),nh.from_array(sd[f'body.{i}.bias'].copy(),f'b{i}')]
    N.append(h.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'o{i}'],pads=[1]*4))
  else:
    I.append(nh.from_array(w.reshape(-1,1,1).copy(),f'w{i}'));N.append(h.make_node('PRelu',[x,f'w{i}'],[f'o{i}']))
  x=f'o{i}'
I.append(nh.from_array(np.array([1,1,4,4],np.float32),'sc'))
N+=[h.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),h.make_node('Resize',['x','','sc'],['up'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'),h.make_node('Add',['ps','up'],['y'])]
g=h.make_graph(N,'g',[h.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[h.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],I)
m=h.make_model(g,opset_imports=[h.make_opsetid('',17)]);m.ir_version=9;onnx.checker.check_model(m);onnx.save(m,'sr.onnx')
