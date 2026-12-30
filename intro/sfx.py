# intro_animasyonlu icin tiklama/zil sesleri -> sfx.wav
import numpy as np,wave
S=48000;x=np.zeros(20*S);R=np.random.default_rng(1)
def add(t,s,g):i=int(t*S);x[i:i+len(s)]+=s*g
T=lambda d:np.arange(int(d*S))/S
def pop():t=T(.16);return np.sin(2*np.pi*(320*t+1500*t*t))*np.exp(-t*26)*np.minimum(1,t/.003)
def clk():t=T(.05);return (R.normal(size=len(t))*.5+np.sin(2*np.pi*1900*t))*np.exp(-t*130)
def bell(f,d):t=T(d);return sum(np.sin(2*np.pi*f*k*t)*a*np.exp(-t*(3+k*1.5)) for k,a in((1,1),(2.01,.5),(3.02,.25)))*np.minimum(1,t/.002)
for t in(.85,5.45,10.25,10.37,10.49):add(t,pop(),.3)
for t in(12,14,16):add(t,clk(),.3);add(t+.03,pop(),.2)
add(16.04,bell(1319,1.6),.17);add(16.18,bell(1760,1.8),.15)
w=wave.open('sfx.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(S);w.writeframes((x.clip(-1,1)*32767).astype(np.int16).tobytes())
