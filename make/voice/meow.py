import torch,warnings,soundfile as sf,numpy as np,subprocess;warnings.filterwarnings('ignore')
from chatterbox.tts import ChatterboxTTS
m=ChatterboxTTS.from_pretrained(device='cpu')
for n,t,ex,p,s in(('meow_1','Meeeow?',1.0,1.5,3),('meow_2','Mrreeeow! Meow!',1.3,1.42,5)):
    torch.manual_seed(s);w=m.generate(t,audio_prompt_path='ref/C.wav',exaggeration=ex,cfg_weight=.3,temperature=.8).squeeze().numpy();sf.write('/tmp/me.wav',w,m.sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/me.wav','-af',f'asetrate=24000*{p},aresample=24000,vibrato=f=6:d=0.25','court/'+n+'.wav'],check=True);print(n,len(w)/m.sr)
