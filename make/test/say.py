"""say.py film  -> speaks every line that is new or changed, writes site/<film>/voices.json"""
import json,base64,subprocess,sys,os,hashlib,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin')
HV='asetrate=24000*0.96,aresample=24000,aecho=0.8:0.6:18|31:0.25|0.18,highpass=f=140'; RAD='highpass=f=420,lowpass=f=3000,acrusher=bits=9:mix=0.25,volume=1.3'
V={'house':{'hv':('bf_emma',.88,'en-gb',HV),'leo':('am_puck',1.05,'en-us','anull'),'mia':('af_sarah',1.02,'en-us','anull'),'zoe':('af_nova',1.05,'en-us','anull'),'dan':('am_michael',1.05,'en-us','anull'),'ava':('af_bella',1.0,'en-us','anull'),'reed':('am_onyx',.92,'en-us','anull'),'nw':('af_heart',1.1,'en-us','highpass=f=200')},
'midnight':{'lena':('af_bella',1.0,'en-us','anull'),'max':('am_onyx',1.0,'en-us','anull'),'oscar':('am_puck',1.06,'en-us','anull'),'priya':('af_sky',1.06,'en-us','anull'),'adrian':('bm_george',.98,'en-gb','anull'),'nr':('bf_emma',.98,'en-gb','anull')},
'hush':{'ev':('bf_isabella',.88,'en-gb',RAD),'it':('af_nicole',.8,'en-us','asetrate=24000*0.86,aresample=24000,aecho=0.8:0.7:60|110:0.35|0.25')},
'space':{'br':('af_heart',1.06,'en-us','highpass=f=180,aecho=0.8:0.5:14:0.2'),'gr':('am_fenrir',1.0,'en-us',RAD)},
'court':{'cl':('bm_lewis',1.0,'en-gb','anull'),'al':('bf_alice',1.08,'en-gb','anull')}}
for f in sys.argv[1:]:
    d=f'/home/claude/six/site/{f}';L=json.load(open(d+'/lines.json'));o=json.load(open(d+'/voices.json')) if os.path.exists(d+'/voices.json') else {};hp=f'/home/claude/six/tools/.{f}.json';H=json.load(open(hp)) if os.path.exists(hp) else {};n=0
    for i,t in L.items():
        v,s,l,fx=V[f][i.split('_')[0]];h=hashlib.md5(f'{t}{v}{s}{fx}'.encode()).hexdigest()
        if H.get(i)==h and i in o:continue
        a,sr=k.create(t,voice=v,speed=s,lang=l);w=f'/tmp/{f}.wav';sf.write(w,a,sr)
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af',f'silenceremove=start_periods=1:start_threshold=-50dB,{fx},loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-b:a','48k',w+'.mp3'],check=True);o[i]=base64.b64encode(open(w+'.mp3','rb').read()).decode();H[i]=h;n+=1
    o={i:o[i] for i in L};json.dump(o,open(d+'/voices.json','w'),separators=(',',':'));json.dump(H,open(hp,'w'));print(f,n,'new',len(o),os.path.getsize(d+'/voices.json')//1024,'KB',flush=True)
