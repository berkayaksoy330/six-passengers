import soundfile as sf,subprocess
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin')
for n,t,v,s,l in (('rise','All rise. Judge Biscuit.','bm_lewis',1.0,'en-gb'),('q','Did you eat the last slice?','bm_lewis',1.0,'en-gb'),('no','No.','am_puck',.95,'en-us'),('g','Guilty. Obviously.','bm_lewis',.95,'en-gb')):
    a,sr=k.create(t,voice=v,speed=s,lang=l);sf.write(f'vo_{n}.wav',a,sr);print(n,len(a)/sr)
