"""pack.py set -> trims, treats and packs wavs into site/<set>/voices.json"""
import json,base64,subprocess,sys,os,re,glob
S=sys.argv[1];D=f'/home/claude/six/site/{S}';L=json.load(open(D+'/lines.json'));o=json.load(open(D+'/voices.json')) if os.path.exists(D+'/voices.json') else {}
FX={'ev':'highpass=f=380,lowpass=f=3300,acrusher=bits=10:mix=0.18,volume=1.2','it':'asetrate=24000*0.84,aresample=24000,atempo=1.1,aecho=0.8:0.7:55|97:0.32|0.22'} if S=='hush' else {'n':'highpass=f=120'} if S=='heist' else {}
n=0;out={};ids=list(L)+[os.path.basename(f)[:-4] for f in glob.glob(f'{S}/meow*.wav')]
for i in ids:
    w=f'{S}/{i}.wav'
    if not os.path.exists(w):
        if i in o:out[i]=o[i]
        continue
    fx=FX.get(re.match('[a-z]+',i)[0],'anull')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-af',f'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,{fx},loudnorm=I=-16:TP=-1.5,apad=pad_dur=60ms','-ar','24000','-ac','1','-b:a','56k','/tmp/p.mp3'],check=True);out[i]=base64.b64encode(open('/tmp/p.mp3','rb').read()).decode();n+=1
json.dump(out,open(D+'/voices.json','w'),separators=(',',':'));print(S,n,'new of',len(L),'missing',[i for i in L if i not in out],os.path.getsize(D+'/voices.json')//1024,'KB')
