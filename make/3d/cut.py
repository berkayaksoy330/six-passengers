import sys,glob,os,subprocess,numpy as np,soundfile as sf
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.signal import resample_poly,butter,lfilter
src,out,W,H=sys.argv[1],sys.argv[2],1280,720;VS=sys.argv[3] if len(sys.argv)>3 else 'v2';KEEP=len(sys.argv)>4;F=12;SR=48000;from kit2 import post
import glob as g
B=[f for f in g.glob('/home/claude/studio/*.ttf')]+g.glob('/usr/share/fonts/**/*Condensed*Bold*.ttf',recursive=True)+g.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True);font=lambda s:ImageFont.truetype(B[0],s);print(B[0])
SHOT=[('A',33),('B',41),('C',42),('D',32)];st={};n=0
for s,c in SHOT:st[s]=n/F;n+=c
CAP=[(.08,1.25,'All rise!'),(1.95,2.75,'Judge Biscuit.'),(st['B']+.08,st['B']+2.05,'Did you eat the last slice?'),(st['B']+2.25,st['B']+3.1,'"No."'),(st['D']+.8,st['D']+1.8,'Guilty.')]
os.makedirs('cut',exist_ok=True);[os.remove(x) for x in glob.glob('cut/*') if not KEEP];i=0
def cap(im,t):
    for a,b,tx in CAP:
        if a<=t<b:
            d=ImageDraw.Draw(im);f=font(46);w=d.textlength(tx,font=f);x,y=(W-w)/2,H-104;d.rounded_rectangle((x-26,y-12,x+w+26,y+62),16,fill='#15101f');d.text((x,y),tx,font=f,fill='#ffe9b8')
    return im
if KEEP:i=len(glob.glob('cut/*.png'))
else:
    for s,c in SHOT:
        for k in range(c):
            p=f'{src}/{s}{k:03}.png';post(p,'/tmp/p.png',bloom=.3,vig=.28,grain=2.5);im=Image.open('/tmp/p.png').convert('RGB').resize((W,H),Image.LANCZOS);z=1+.045*k/c if s in'ABD' else 1+.03*k/c;w,h=W/z,H/z;cx={'A':.5,'B':.52,'C':.5,'D':.55}[s]*W;x=min(max(cx-w/2,0),W-w);y=(H-h)*.4
            im=im.resize((W,H),Image.BICUBIC,box=(x,y,x+w,y+h))
            if s=='D' and 21<=k<=23:im=im.transform((W,H),Image.AFFINE,(1,0,(-1)**k*7,0,1,(-1)**k*5))
            cap(im,i/F).save(f'cut/{i:04}.png');i+=1
    last=im.filter(ImageFilter.GaussianBlur(9));T0=i/F
    for k in range(30):
        a=min(1,k/3);im=Image.blend(last,Image.new('RGB',(W,H),'#2a1516'),.25+.6*a);d=ImageDraw.Draw(im);sc=1+.35*max(0,1-k/3)+.07*(k in(18,21));f=font(int(128*sc));t='GUILTY,';t2='OBVIOUSLY';
        for tt,y in((t,190),(t2,320)):w=d.textlength(tt,font=f);d.text(((W-w)/2,y),tt,font=f,fill='#ffb25c')
        f=font(38);tt='NIGHTLIAR';w=d.textlength(tt,font=f);d.text(((W-w)/2,520),tt,font=f,fill='#fff3d6') if k>5 else None;im.save(f'cut/{i:04}.png');i+=1
D=i/F;N=int(D*SR);import pyloudnorm as pl
rng=np.random.default_rng(2)
def rd(f):
    a,r=sf.read(f);a=a if a.ndim==2 else np.stack([a,a],1);a=resample_poly(a,SR//r,1,axis=0) if r!=SR else a;o=np.zeros((N,2));n=min(N,len(a));o[:n]=a[:n];return o
V=np.zeros((N,2));B_,C_,D_,T_=st['B'],st['C'],st['D'],i/F-30/F
for n,t,v,pan in (('rise',.08,.95,.35),('bis',1.98,.9,.35),('q',B_+.1,.95,.3),('no',B_+2.28,.95,.55),('g',D_+.82,1,.4),('ob',T_+.02,.95,.45)):
    a,r=sf.read(f'{VS}_{n}.wav');w=np.where(np.abs(a)>.03)[0];a=a[max(0,w[0]-300):w[-1]+700];a=resample_poly(a,2,1);a[:96]*=np.linspace(0,1,96);a[-900:]*=np.linspace(1,0,900)
    a=lfilter(*butter(2,90/24000,'high'),a);a=a+.35*lfilter(*butter(1,[2200/24000,5200/24000],'band'),a);q=np.abs(a);en=lfilter([.004],[1,-.996],q);a=a/(1+4*en);a/=np.abs(a).max();k=int(t*SR);m=min(len(a),N-k);V[k:k+m,0]+=a[:m]*v*np.cos(pan*np.pi/2)*1.2;V[k:k+m,1]+=a[:m]*v*np.sin(pan*np.pi/2)*1.2
# a wooden courtroom
L=int(.9*SR);x=np.arange(L)/SR;ir=rng.normal(0,1,(L,2))*np.exp(-7.5*x)[:,None];ir=lfilter(*butter(1,[250/24000,5200/24000],'band'),ir,axis=0);ir[:int(.012*SR)]=0
for d,gn in ((.013,9),(.021,-7),(.034,5)):ir[int(d*SR)]+=gn
ir/=np.sqrt((ir**2).sum(0));from scipy.signal import fftconvolve
room=lambda a:np.stack([fftconvolve(a[:,c],ir[:,c])[:N] for c in(0,1)],1)
MU,FX,GA=rd('st_music.wav'),rd('st_fx.wav'),rd('st_gavel.wav');lev=lambda a,db:a*10**((db-pl.Meter(SR).integrated_loudness(a))/20)
V=lev(V,-16);V=V+.20*room(V);GA=GA/np.abs(GA).max()*.85;GA=GA+.30*room(GA);FX=lev(FX,-20);MU=lev(MU,-21)
e=np.abs(V).max(1);e=lfilter([1/4800],[1,-(1-1/4800)],e);duck=1/(1+9*e);mix=V+GA+FX+MU*duck[:,None];mix=lev(mix,-15);pk=np.abs(mix).max(1);from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=np.minimum(1,.9/np.maximum(maximum_filter1d(pk,960),1e-6));mix*=uniform_filter1d(g,480)[:,None];mix=np.clip(mix,-.95,.95);mix[-2400:]*=np.linspace(1,0,2400)[:,None];sf.write('cut/a.wav',mix,SR);print('loudness',round(pl.Meter(SR).integrated_loudness(mix),1),'peak',round(np.abs(mix).max(),2))
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(F),'-i','cut/%04d.png','-i','cut/a.wav','-r','24','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True);print(out,round(D,2),'s')
