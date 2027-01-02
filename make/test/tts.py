import json,os,subprocess,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin')
V={'THEO':('am_puck',1.05,'en-us'),'COLE':('am_fenrir',1.02,'en-us'),'HALE':('bm_george',.86,'en-gb'),'JUNE':('af_jessica',1.04,'en-us'),
'MARA':('af_heart',.97,'en-us'),'INES':('bf_emma',.9,'en-gb'),'SPEAKER':('af_kore',.88,'en-us'),'ROSE':('af_bella',.98,'en-us'),'WHISPER':('af_nicole',.85,'en-us')}
PA='highpass=f=380,lowpass=f=3000,acompressor,volume=1.6,aecho=0.8:0.5:60|110:0.35|0.2'
FX={'SPEAKER':PA,'WHISPER':'highpass=f=250,volume=2.2,aecho=0.8:0.6:90|170:0.4|0.3','HALE':'bass=g=3'}
out=os.path.join(os.path.dirname(__file__),'../voices_mp3')
SAY={'THEO!':'Theo!','KNEW':'knew','HER!':'her!','HIM!':'him!','my...':'my','the...':'the','aged a...':'aged a'}
for i,(id,l) in enumerate(json.load(open(os.path.join(os.path.dirname(__file__),'lines.json'))).items()):
    f=f'{out}/{id}.mp3'
    if os.path.exists(f): continue
    v,s,lang=V[l['who']];t=l['t']
    for a,b in SAY.items(): t=t.replace(a,b)
    a,sr=k.create(t,voice=v,speed=s,lang=lang)
    sf.write('/tmp/x.wav',a,sr)
    fx=PA+',volume=1.1' if l['radio'] else FX.get(l['who'],'anull')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/x.wav','-af',f'silenceremove=start_periods=1:start_threshold=-50dB,{fx},loudnorm=I=-17:TP=-1.5','-ar','24000','-ac','1','-b:a','56k',f],check=True)
print(len(os.listdir(out)))
