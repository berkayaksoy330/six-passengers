# the score and the effects, played by sampled instruments
import mido,subprocess,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000;F=12
class M:
    def __init__(s):s.e=[];s.ch={};s.n=0
    def chan(s,p,pan=64,vol=100):
        k=(p,pan)
        if k not in s.ch:
            c=s.n+(1 if s.n>=9 else 0);s.n+=1;s.ch[k]=c;s.e+=[(0,0,mido.Message('program_change',channel=c,program=p)),(0,0,mido.Message('control_change',channel=c,control=10,value=pan)),(0,0,mido.Message('control_change',channel=c,control=7,value=vol)),(0,0,mido.Message('control_change',channel=c,control=101,value=0)),(0,0,mido.Message('control_change',channel=c,control=100,value=0)),(0,0,mido.Message('control_change',channel=c,control=6,value=24))]
        return s.ch[k]
    def n_(s,p,t,d,ns,v=80,pan=64):
        c=s.chan(p,pan)
        for n in (ns if isinstance(ns,(list,tuple)) else [ns]):s.e+=[(t,2,mido.Message('note_on',channel=c,note=n,velocity=v)),(t+d,1,mido.Message('note_off',channel=c,note=n))]
    def d(s,t,n,v=100):s.e+=[(t,2,mido.Message('note_on',channel=9,note=n,velocity=v)),(t+.25,1,mido.Message('note_off',channel=9,note=n))]
    def bend(s,p,t0,t1,f,pan=64):
        c=s.chan(p,pan)
        for i in range(81):x=i/80;s.e.append((t0+(t1-t0)*x,1.5,mido.Message('pitchwheel',channel=c,pitch=int(np.clip(f(x)/24,-1,1)*8191))))
        s.e.append((t1+.3,1,mido.Message('pitchwheel',channel=c,pitch=0)))
    def cc(s,p,t0,t1,a,b,pan=64):
        c=s.chan(p,pan)
        for i in range(41):x=i/40;s.e.append((t0+(t1-t0)*x,1.5,mido.Message('control_change',channel=c,control=11,value=int(a+(b-a)*x))))
    def out(s,name):
        f=mido.MidiFile(ticks_per_beat=1000);t=mido.MidiTrack();f.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=1000000));last=0
        for a,_,m in sorted(s.e,key=lambda q:(q[0],q[1])):k=int(a*1000);t.append(m.copy(time=max(0,k-last)));last=max(last,k)
        f.save(name+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-F',name+'.wav','-O','float','-T','wav','-o','synth.reverb.room-size=0.55','-o','synth.reverb.level=0.35',SF,name+'.mid'],check=True,stderr=subprocess.DEVNULL)
PZ,BS,TU,CL,TR,HN,XY,WH,CB,TI=45,70,58,71,44,60,13,78,43,47
