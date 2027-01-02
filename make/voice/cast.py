"""cast.py set ref.wav exaggeration cfg -> speaks <set>.json, listens back with whisper, retries bad ones, keeps <set>/<id>.wav"""
import librosa,torch,time,sys,os,json,re,difflib,soundfile as sf,warnings;warnings.filterwarnings('ignore');torch.set_num_threads(2)
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
S=sys.argv[1];L=json.load(open(S+'.json'));os.makedirs(S,exist_ok=True);m=ChatterboxTTS.from_pretrained(device='cpu');W=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2);N=lambda t:re.sub(r'[^a-z ]','',t.lower().replace('-',' ')).split()
REF=json.loads(sys.argv[2]) if sys.argv[2][0]=='{' else {'*':[sys.argv[2],float(sys.argv[3]),float(sys.argv[4])]}
for i,t in L.items():
    p=f'{S}/{i}.wav'
    if os.path.exists(p) and os.path.exists(p+'.t') and open(p+'.t').read()==t:continue
    r,ex,cf=REF.get(re.match('[a-z]+',i)[0]) or REF['*'];best=(0,None);t0=time.time()
    for s in range(3):
        torch.manual_seed(31*s+len(t));w=m.generate(t,audio_prompt_path=r,exaggeration=ex,cfg_weight=cf,temperature=.75).squeeze().numpy();h=' '.join(x.text for x in W.transcribe(librosa.resample(w.astype('float32'),orig_sr=m.sr,target_sr=16000),language='en')[0]);q=difflib.SequenceMatcher(None,N(t),N(h)).ratio();d=len(w)/m.sr;q-=max(0,d-len(t)*.085-1.6)*.15
        if q>best[0] or best[1] is None:best=(q,w,h)
        if q>.93:break
    sf.write(p,best[1],m.sr);open(p+'.t','w').write(t);print(i,round(best[0],2),round(len(best[1])/m.sr,1),'s',round(time.time()-t0),'| '+best[2] if best[0]<.93 else '',flush=True)
print('ALL')
