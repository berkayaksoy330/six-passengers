# the score and the effects, played by sampled instruments
import mido,subprocess,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000;F=12
B,C,D,T=33/F,74/F,116/F,148/F;END=T+2.5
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
m=M()
# the judge: a pompous little entrance
m.n_(HN,0,.5,[55,59,62],62);m.n_(TU,0,.45,43,70);m.n_(HN,.5,.9,[55,60,64],50);m.n_(TI,0,.5,43,70)
for i,(a,b) in enumerate(((2.0,43),(2.25,50),(2.5,42))):m.n_(PZ,a,.2,[b,b+12],78);m.n_(BS,a,.16,b,60)
# the question: tiptoe
bass=[43,50,42,50,41,50,42,50];lead=[67,None,70,69,None,66,67,None]
for i in range(8):
    t=B+i*.235;m.n_(PZ,t,.18,bass[i],84);m.n_(BS,t,.13,bass[i],58,50)
    if lead[i]:m.n_(CL,t+.117,.1,lead[i],56,84);m.n_(PZ,t+.117,.1,lead[i]+12,50,84)
# after "No": one guilty little figure
for i,n in enumerate((62,61)):m.n_(BS,B+2.98+i*.2,.17,n-12,60)
# the nose: strings hold their breath and swell
m.cc(TR,C,C+2.05,30,96);m.n_(TR,C+.05,2.02,[55,58,61],88);m.n_(TR,C+1.0,1.07,[67,70,73],84,80);m.cc(CB,C+1.0,C+2.05,40,110);m.n_(CB,C+1.0,1.07,37,80)
# the stare
m.n_(BS,C+2.45,.5,38,74);m.n_(BS,C+2.95,.5,37,70)
m.n_(CB,D+.9,.75,31,92);m.n_(BS,D+.9,.6,31,64)
# verdict and button
m.n_(TU,D+1.78,.4,31,100);m.n_(HN,D+1.78,.35,[50,55,58],92);m.n_(61,D+1.78,.3,[62,67,70],84)
S=.2;X=T+.98
for i,(k,n) in enumerate(((0,55),(1,50),(1.5,50),(2,52),(3,50))):
    m.n_(PZ,X-.0+k*S*.5,.1,[n,n+12],88);m.n_(TU,X+k*S*.5,.09,n-12,72);m.n_(CL,X+k*S*.5,.09,n+24,64)
for k,ns in ((.52,(54,57,62)),(.76,(55,59,62,67))):m.n_(61,X+k,.2 if k<.6 else .5,list(ns),96);m.n_(TU,X+k,.2 if k<.6 else .45,ns[0]-12,104);m.n_(TI,X+k,.4,38 if k<.6 else 43,100);m.n_(PZ,X+k,.2,[n+12 for n in ns],96)
m.out('st_music')
x=M()
# eyes: wood ticks, blinks: xylophone
for t,n in ((.5,76),(1.0,77),(1.5,76)):x.d(B+t,n,58)
x.n_(XY,B+1.43,.1,84,46);x.n_(XY,B+2.92,.1,79,54);x.n_(XY,B+3.04,.1,74,50)
# the gulp
x.d(B+1.9,79,86);x.n_(37,B+1.9,.28,50,92);x.bend(37,B+1.9,B+2.15,lambda q:5*np.sin(q*np.pi)-9*q)
# nose pops, then the slide whistle
for t,n,v in ((C+.55,72,96),(C+.95,77,104)):x.n_(PZ,t,.15,[n,n+12],v);x.d(t,78,v)
x.n_(WH,C+1.44,.66,70,112);x.bend(WH,C+1.44,C+2.08,lambda q:23*q**1.25)
x.d(C+2.09,79,118);x.n_(XY,C+2.09,.2,[91,96],110);x.n_(PZ,C+2.09,.2,84,96)
# boing
x.n_(32,C+2.14,1.0,45,110);x.bend(32,C+2.14,C+3.0,lambda q:6*np.exp(-3*q)*np.sin(2*np.pi*8*q))
for i in range(4):x.n_(XY,C+2.4+.09*i,.07,76-i*2,48-6*i)
x.n_(XY,D+.58,.15,60,70);x.n_(XY,D+.88,.15,55,64);x.out('st_fx')
g=M()
for t,v in ((1.29,112),(1.79,118),(D+1.78,125),(X+.52,104),(X+.76,118)):g.d(t,77,v);g.d(t,37,int(v*.8));g.d(t,35,int(v*.85));g.n_(116,t,.3,48,int(v*.55))
g.out('st_gavel');print('X',X,'END',END)
