from faster_whisper import WhisperModel
import wave,numpy as np,json
def L(f):
  W=wave.open(f);return np.frombuffer(W.readframes(W.getnframes()),np.int16).astype(np.float32)/32768
m=WhisperModel('large-v3',device='cpu',compute_type='int8',cpu_threads=4)
P='Yayıncı arkadaşıyla oyunda eşek hakkında gülerek konuşuyor. Küfürler yazılır: lan, amk, sikecek, sikmek, siktir git.'
out=[]
for f in('b.wav','a.wav'):
  A=L(f)
  for a,b in((39,54),(52,67),(64,84),(80,92),(90,106),(100,115),(108,124),(119,132),(129,140.3)):
    s,_=m.transcribe(A[int(a*16000):int(b*16000)],language='tr',word_timestamps=True,condition_on_previous_text=False,initial_prompt=P,beam_size=5)
    print('##',f,a,b)
    for g in s:
      print(f'{g.avg_logprob:.2f} ns{g.no_speech_prob:.2f}',' '.join(f'{w.word.strip()}[{a+w.start:.2f}-{a+w.end:.2f} {w.probability:.1f}]' for w in g.words),flush=True)
