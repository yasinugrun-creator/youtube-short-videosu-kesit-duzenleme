import numpy as np,subprocess as sp,wave
from segs import *
SR=48000
raw=sp.run(['ffmpeg','-v','error','-i',V,'-ac','2','-ar',str(SR),'-f','f32le','-'],stdout=sp.PIPE).stdout
A=np.frombuffer(raw,np.float32).reshape(-1,2).copy()
B=[(64.24,64.77),(109.69,110.14),(126.24,127.14)]
for a,b in B:
  i,j=int(a*SR),int(b*SR);t=np.arange(j-i)/SR
  e=np.minimum(1,np.minimum(t,t[::-1])/.006)
  A[i:j]=(np.sin(2*np.pi*1000*t)*.16*e)[:,None]
o=[]
for (a,b,*_),n in zip(S,N):
  x=A[int(a*SR):int(a*SR)+n*SR//30].copy();f=int(.012*SR);r=np.linspace(0,1,f)[:,None]
  x[:f]*=r;x[-f:]*=r[::-1];o.append(x)
x=np.concatenate(o);x[-SR//5:]*=np.linspace(1,0,SR//5)[:,None]
W=wave.open('cut.wav','wb');W.setnchannels(2);W.setsampwidth(2);W.setframerate(SR);W.writeframes((x.clip(-1,1)*32767).astype(np.int16).tobytes())
