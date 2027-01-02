import json,base64,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin');o=json.load(open('/home/claude/six/site/drive/voices.json'))
V={'g':('bf_isabella',.9,'en-gb','asetrate=24000*0.93,aresample=24000,highpass=f=180,lowpass=f=6500'),'y':('am_michael',.98,'en-us','anull'),'n':('af_bella',1.12,'en-us','highpass=f=200')}
for n,t in json.load(open('/home/claude/six/tools/heist_lines.json')).items():
    v,s,l,fx=V[n[0]];a,sr=k.create(t,voice=v,speed=s,lang=l);sf.write('/tmp/x.wav',a,sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-af',f'silenceremove=start_periods=1:start_threshold=-50dB,{fx},loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-b:a','56k','/tmp/x.mp3'],check=True);o[n]=base64.b64encode(open('/tmp/x.mp3','rb').read()).decode()
json.dump(o,open('/home/claude/six/site/heist/voices.json','w'),separators=(',',':'));print(len(o))
