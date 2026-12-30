import cv2,numpy as np,onnxruntime as o,subprocess as sp,sys
from segs import *
op=o.SessionOptions();op.intra_op_num_threads=1
s=o.InferenceSession('sr.onnx',op)
def sr(a):
  x=np.ascontiguousarray(a[:,:,::-1]).astype(np.float32).transpose(2,0,1)[None]/255
  return (s.run(None,{'x':x})[0][0].transpose(1,2,0)[:,:,::-1].clip(0,1)*255).astype(np.uint8)
R=lambda a,w,h:cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC)
def job(i,f0,f1):
  a,b,x0,x1=S[i];n=N[i];st=a+f0/30
  p=sp.Popen(['ffmpeg','-v','error','-ss',f'{st:.4f}','-i',V,'-vf','fps=30,crop=592:332:80:614','-frames:v',str(f1-f0),'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
  out=f'seg/{i:02d}_{f0:04d}.mp4'
  q=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-threads','1','-pix_fmt','yuv420p',out],stdin=sp.PIPE)
  last=None
  for k in range(f0,f1):
    d=p.stdout.read(592*332*3)
    if len(d)==592*332*3: fr=np.frombuffer(d,np.uint8).reshape(332,592,3)
    x=round(x0+(x1-x0)*min(1,k/max(1,n*.5)))
    c=fr[240:332,457:591];g=fr[18:332,x:x+287]
    if last is not None and last[0]==x and np.abs(fr.astype(int)-last[1]).mean()<.05: im=last[2]
    else:
      C=cv2.addWeighted(R(sr(c),1080,740),.7,R(c,1080,740),.3,0)
      im=np.vstack([C,R(sr(g),1080,1180)]);last=(x,fr.astype(int),im)
    q.stdin.write(im.tobytes())
  q.stdin.close();q.wait();p.wait();print(out,flush=True)
J=[(i,f,min(f+30,n)) for i,n in enumerate(N) for f in range(0,n,30)]
if __name__=='__main__':
  w=int(sys.argv[1])
  for j in J[w::4]:job(*j)
