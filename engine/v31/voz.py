import numpy as np,soundfile as sf,subprocess
v,sr=sf.read('voz.wav'); v=v.mean(1) if v.ndim>1 else v
db=lambda t:20*np.log10(np.sqrt((v[int(t*sr):int((t+.02)*sr)]**2).mean())+1e-9)
print('2.2-3.4',[int(db(t)) for t in np.arange(2.0,3.4,.05)]); print('9.6-10.6',[(round(t,2),int(db(t))) for t in np.arange(9.6,10.3,.02)]); print('10.9-12.1',[(round(t,2),int(db(t))) for t in np.arange(10.9,12.2,.02)])
def low(a,b): T=np.arange(a,b,.004); return T[int(np.argmin([db(t) for t in T]))]+.01
A=low(9.92,10.14); B=low(11.22,11.42); C=low(11.86,12.06); print('cortes',A,B,C)
f=int(.012*sr); x=v[:int(A*sr)].copy(); y=v[int(B*sr):int(C*sr)].copy(); y[-int(.03*sr):]*=np.linspace(1,0,int(.03*sr))
o=np.concatenate([x[:-f],x[-f:]*np.linspace(1,0,f)+y[:f]*np.linspace(0,1,f),y[f:],np.zeros(int(2.3*sr))]); sf.write('v1.wav',o,sr); print(len(o)/sr,(len(x)+len(y))/sr)
subprocess.run(['ffmpeg','-v','error','-y','-i','v1.wav','-af','loudnorm=I=-15:TP=-1.5,aresample=48000','vo.wav'])
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','vo.wav','-ar','16000','-ac','1','-f','f32le','-']),np.float32)
print([(w.word,round(float(w.start),2),round(float(w.end),2)) for g in WhisperModel('small',compute_type='int8').transcribe(a,language='es',word_timestamps=True)[0] for w in g.words])
