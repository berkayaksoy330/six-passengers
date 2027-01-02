import numpy as np,soundfile as sf,pyworld as pw
from scipy.ndimage import gaussian_filter1d as gf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/models/kokoro-v1.0.onnx','/home/claude/models/voices-v1.0.bin')
def mixv(**w):return sum(k.get_voice_style(n)*x for n,x in w.items())
CL=mixv(bm_george=.55,bm_lewis=.25,bm_fable=.20);AC=mixv(am_puck=.65,am_liam=.35)
def trim(a,th=.012):
    i=np.where(np.abs(a)>th*np.abs(a).max())[0];return a[max(0,i[0]-400):i[-1]+1500]
def act(t,v,spd,lang,rng=1.45,base=1.0,form=1.0,curve=None,stretch=1.0):
    a,sr=k.create(t,voice=v,speed=spd,lang=lang);a=trim(a).astype(np.float64);f,tt=pw.harvest(a,sr,f0_floor=60,f0_ceil=600);s=pw.cheaptrick(a,f,tt,sr);p=pw.d4c(a,f,tt,sr);vo=f>0;from scipy.signal import medfilt;lf=np.log(f[vo]);m=np.median(lf);o=np.log(2);lf=np.where(lf<m-.45*1.3,lf+o,lf);lf=np.where(lf>m+.6,lf-o,lf);lf=medfilt(lf,7);m=np.median(lf);f=f.copy();f[vo]=np.exp(lf);lim=.5;lf=m+np.clip(lf-m,-lim/rng,lim/rng);g=f.copy();x=np.linspace(0,1,len(f));g[vo]=np.exp(m+(lf-m)*rng)*base
    if curve:g[vo]*=2**(np.interp(x,*curve)[vo]/12)
    if form!=1:
        n=s.shape[1];ix=np.clip(np.arange(n)/form,0,n-1);s=np.array([np.interp(ix,np.arange(n),r) for r in s]);p=np.array([np.interp(ix,np.arange(n),r) for r in p])
    y=pw.synthesize(g,np.ascontiguousarray(s),np.ascontiguousarray(p),sr,pw.default_frame_period*stretch);print(t,round(len(y)/sr,2),'s  pitch',round(np.exp(m)*base),'Hz  range',round(12*np.log2(np.percentile(g[vo],95)/np.percentile(g[vo],5)),1),'semitones (before',round(12*np.log2(np.percentile(f[vo],95)/np.percentile(f[vo],5)),1),')');return y/np.abs(y).max()
L={'rise':act('All rise!',CL,.92,'en-gb',1.3,.9,.95),'bis':act('Judge Biscuit.',CL,.98,'en-gb',1.3,.9,.95),
'q':act('Did you... eat the last slice?',CL,1.02,'en-gb',1.3,.9,.95),
'no':act('No.',AC,.8,'en-us',1.2,1.18,1.08,([0,.3,.45,.6,1],[0,1,7,3,5])),
'g':act('Guilty.',CL,.82,'en-gb',1.3,.84,.94),'ob':act('Obviously.',CL,.9,'en-gb',1.3,.88,.95)}
for n,y in L.items():sf.write(f'v2_{n}.wav',y,24000)

for n in L:
    f,tt=pw.harvest(L[n].astype(np.float64),24000,f0_floor=60,f0_ceil=600);print(n,' '.join(str(int(x)) for x in f[::12]))
