import json,base64,subprocess,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin')
L={'start':('am_puck',1.1,'Okay. Nobody panic. Drive normal. Drive NORMAL!'),'lights':('af_jessica',1.05,'Why are the headlights off? Who forgot to pay for headlights?'),
'h1':('am_puck',1.1,'That was a cow!'),'h2':('af_jessica',1.1,'The money! The money is flying out!'),'h3':('bm_george',.95,'I want to be arrested. Please. It is safer.'),'h4':('am_fenrir',1.1,'Who gave this person the keys?'),'h5':('af_jessica',1.1,'You had one job. It was the road.'),'h6':('am_puck',1.12,'Left means left! The other left!'),
'cops':('am_fenrir',1.1,'They are right behind us!'),'win':('am_puck',1.05,'We made it! I cannot believe we made it!'),'lose':('bm_george',.92,'Good evening, officers. I have never seen these people before.')}
o={}
for n,(v,s,t) in L.items():
    a,sr=k.create(t,voice=v,speed=s,lang='en-gb' if v[0]=='b' else 'en-us');sf.write('/tmp/x.wav',a,sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-af','silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-b:a','56k','/tmp/x.mp3'],check=True);o[n]=base64.b64encode(open('/tmp/x.mp3','rb').read()).decode()
json.dump(o,open('/home/claude/six/site/drive/voices.json','w'),separators=(',',':'))
