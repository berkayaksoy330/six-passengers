from midi import *;import random,os,json,sys
import pyloudnorm as pl
OUT='/home/claude/six/site/snd/';os.makedirs(OUT,exist_ok=True)
STR,TR,PZ,BS,TU,CL,HN,TP,MT,TB,TI,XY,VB,GL,MB,CE,HP,PN,UB,EB,SX,FL,WH,CB,VC,CHO,BRS,ORC,MAR,GT,WB,TT,APP,AC=48,44,45,70,58,71,60,56,59,57,47,13,11,9,10,8,46,0,32,33,67,73,78,43,42,52,61,55,12,27,115,117,126,21
def save(m,name,dur=None,loop=None,lufs=-18,br='64k',peak=.89):
    m.out('/tmp/q');a,sr=sf.read('/tmp/q.wav')
    if loop:a=a[int(loop*sr):int(2*loop*sr)];pre=a[-int(.06*sr):];post=a[:int(.06*sr)];a=np.concatenate([pre,a,post])
    else:
        a=a[:int(dur*sr)];f=int(.15*sr);a[-f:]*=np.linspace(1,0,f)[:,None]
    if loop or dur>.5:
        l=pl.Meter(sr).integrated_loudness(a if len(a)>sr*.45 else np.tile(a,(3,1)));a=a*10**((lufs-l)/20)
    else:a=a/np.abs(a).max()*.5
    p=np.abs(a).max();a=np.tanh(a/peak*1.0)*peak if p>peak else a
    sf.write('/tmp/q2.wav',a,sr);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/q2.wav','-ar','44100','-b:a',br,OUT+name+'.mp3'],check=True);print(name,round(len(a)/sr,2),os.path.getsize(OUT+name+'.mp3')//1024,'KB',flush=True)
def twice(L,f):
    m=M()
    for k in range(3):f(m,k*L)
    return m
S={}
def sfx(f):S[f.__name__.strip('_')]=f
def loop(f):S['m_'+f.__name__]=f
@sfx
def gavel():
    m=M()
    for t,v in((0,118),(.3,110),(.62,126)):m.n_(TT,t,.25,45,v);m.d(t,76,v-10);m.n_(WB,t,.1,50,v)
    save(m,'bang',1.5,lufs=-15)
@sfx
def vote():
    m=M();m.n_(MAR,0,.15,72,100);m.n_(MAR,.06,.3,79,100);save(m,'vote',.7,lufs=-20)
@sfx
def pop():
    m=M();m.n_(PZ,0,.12,[72,84],110);m.d(0,76,60);save(m,'pop',.5)
@sfx
def tick():
    m=M();m.d(0,76,80);save(m,'tick',.3)
@sfx
def chime():
    m=M();[m.n_(VB,i*.11,1.2,n,92) for i,n in enumerate((67,71,74,79))];m.n_(GL,.33,1.2,91,60);save(m,'chime',2)
@sfx
def win():
    m=M();[(m.n_(BRS,t,d,ns,100),m.n_(TU,t,d,ns[0]-12,100),m.n_(TI,t,.4,ns[0]-12,90)) for t,d,ns in((0,.14,(55,59,62)),(.16,.14,(55,59,62)),(.32,.9,(59,62,67)))];[m.n_(GL,.34+i*.05,.5,n,80) for i,n in enumerate((79,83,86,91))];m.d(.32,49,90);save(m,'win',2.2,lufs=-16)
@sfx
def lose():
    m=M()
    for i,n in enumerate((58,57,56)):m.n_(MT,i*.36,.32,n,104)
    m.n_(MT,1.08,1.1,55,108);m.bend(MT,1.2,2.1,lambda q:-2*q+.35*np.sin(q*40));m.n_(TU,1.08,.9,31,90);save(m,'lose',2.5,lufs=-16)
@sfx
def sting():
    m=M();m.n_(TR,0,1.6,[55,56,61,62],118);m.n_(HN,0,1.2,[43,49],104);m.n_(TI,0,1,38,120);m.n_(PN,0,1.5,[26,32],110);save(m,'sting',2.2,lufs=-16)
@sfx
def boom():
    m=M();m.n_(TI,0,1.4,36,127);m.n_(CB,0,1.5,[24,36],110);m.n_(PN,0,2,[24,31],120);m.d(0,35,127);save(m,'boom',2.6,lufs=-16)
@sfx
def slam():
    m=M();m.n_(ORC,0,.35,[48,60],118);m.d(0,35,127);m.n_(TI,0,.6,41,120);save(m,'slam',1.1,lufs=-15)
@sfx
def heart():
    m=M();[(m.n_(TI,t,.18,38,v),m.d(t,35,v)) for t,v in((0,100),(.26,76),(1.0,108),(1.26,80),(1.9,118),(2.16,88))];save(m,'heart',2.9,lufs=-20)
@sfx
def metal():
    m=M();m.n_(14,0,1.6,[43,50],104);m.n_(TT,0,.5,38,120);m.d(0,53,70);save(m,'metal',2,lufs=-17)
@sfx
def thud():
    m=M();m.n_(TT,0,.4,36,120);m.d(0,35,120);save(m,'thud',.8)
@sfx
def steps():
    m=M();[m.n_(TT,t,.2,40+i%2*2,70+i*6) for i,t in enumerate((0,.48,.96,1.44,1.92))];save(m,'steps',2.4,lufs=-24)
@sfx
def scare():
    m=M();m.n_(TR,0,1.5,[72,73,78,79,84,85],127);m.n_(ORC,0,.5,[48,54],127);m.n_(BRS,0,1.1,[53,54,59],122);m.n_(TI,0,1,36,127);m.d(0,49,120);m.n_(PN,0,1.6,[24,25,30],127);save(m,'scare',2,lufs=-9,peak=.97)
@sfx
def whoosh():
    m=M();m.d(0,38,1);m.n_(119,0,1.1,60,118);m.n_(HP,.0,.05,1,1);[m.n_(HP,i*.035,.5,n,70) for i,n in enumerate((60,62,64,67,69,72,74,76,79,81,84))];save(m,'whoosh',1.4,lufs=-20)
@sfx
def tinny():
    m=M();[m.n_(MB,i*.24,.9,n,84) for i,n in enumerate((76,79,83,81,79,76,74,71,72,76,79,78,76,74,71,72))];save(m,'tinny',4.6,lufs=-24)
@sfx
def roll():
    m=M();r=random.Random(2)
    for i in range(52):m.d(i*.045,38,int(34+i*1.35+r.random()*8))
    m.cc(TR,0,2.34,30,120);m.n_(TR,0,2.34,[50,56,59],96);m.cc(CB,0,2.34,30,110);m.n_(CB,0,2.34,38,90);save(m,'roll',2.4,lufs=-20)
@sfx
def nosegrow():
    m=M();P=[60,62,64,67,69,72,74,76,79]
    for i,n in enumerate(P):t=i*.17;m.n_(PZ,t,.14,[n,n+12],104);m.n_(BS,t,.13,n-12,92);m.d(t,78,76+i*4);m.n_(XY,t,.1,n+12,86)
    m.n_(WH,.0,1.5,64,84);m.bend(WH,0,1.5,lambda q:21*q**1.15);m.d(1.56,79,112);m.n_(MT,1.62,.85,[58,64],108);m.bend(MT,1.9,2.5,lambda q:-3*q);m.n_(TU,1.62,.6,34,104);save(m,'nosegrow',2.8,lufs=-15)
@sfx
def honest():
    m=M();[m.n_(GL,i*.07,1,n,92) for i,n in enumerate((79,83,86,91,95))];m.n_(CHO,.28,1.5,[62,67,71],88);m.n_(HP,0,1.2,[55,62,67],80);m.d(.3,81,80);save(m,'honest',2.2,lufs=-17)
@sfx
def clap():
    m=M();m.n_(APP,0,2.6,60,120);save(m,'clap',3.2,lufs=-22)
@sfx
def obj():
    m=M();m.n_(ORC,0,.5,[50,57,62],127);m.n_(BRS,0,.7,[50,57,62,66],124);m.n_(TI,0,.8,38,127);m.d(0,49,110);save(m,'obj',1.6,lufs=-13)
@sfx
def sad():
    m=M();m.n_(40,0,.5,67,90);m.n_(40,.5,.5,65,86);m.n_(40,1.0,1.4,63,92);m.n_(VC,0,2.4,[48,55],76);save(m,'sad',2.8,lufs=-18)
@sfx
def ring():
    m=M();[m.n_(124,t,1,68,100) for t in(0,)];save(m,'ring',1.6)
# ---------- loops ----------
@loop
def court():
    E=.235;L=64*E;B=[43,50,42,50,41,50,40,50, 39,46,43,46,38,45,42,45, 43,50,42,50,41,50,40,48, 39,43,38,42,43,38,43,0];T=[67,0,70,69,0,66,67,0, 0,62,63,0,65,0,62,0, 67,0,70,69,0,74,72,0, 70,69,0,66,67,0,0,0]
    def f(m,o):
        for i in range(64):
            t=o+i*E;b=B[i%32];a=T[i%32]
            if b:m.n_(PZ,t,.18,b,78);m.n_(BS,t,.12,b,46,50)
            if a:
                if i<32:m.n_(CL,t,.13,a,58,80);m.n_(PZ,t,.1,a+12,44,80)
                else:m.n_(FL,t,.12,a+12,50,90);m.n_(BS,t,.12,a,48,40)
            if i%4==2:m.d(t,76,34)
            if i%8==7:m.d(t,77,30)
            if i%32==30:m.n_(TU,t,.2,31,60)
    save(twice(L,f),'m_court',loop=L,lufs=-25)
@loop
def tense():
    E=.27;L=32*E
    def f(m,o):
        for i in range(32):
            t=o+i*E;m.n_(PZ,t,.14,[38,38,45,38,39,38,44,38][i%8],62 if i%4 else 78)
            if i%2==0:m.d(t,76 if i%4 else 77,40)
        for k,ns in enumerate(((50,53,57),(51,54,57),(50,53,58),(49,52,58))):m.n_(TR,o+k*8*E,8*E,ns,50)
        for i,n in((5,74),(7,73),(13,77),(15,76),(21,74),(23,70),(29,69)):m.n_(CE,o+i*E,.5,n,54)
    save(twice(L,f),'m_tense',loop=L,lufs=-25)
@loop
def home():
    Q=.46;L=32*Q;ch=[(41,(57,60,64,67)),(38,(54,60,64,69)),(43,(58,62,65,69)),(36,(58,62,64,69)),(41,(57,60,64,67)),(38,(54,60,63,69)),(43,(58,62,65,69)),(36,(58,61,64,70))]
    mel=[(0,72),(.66,74),(1,76),(2.66,72),(4,71),(4.66,69),(5.5,66),(8,70),(8.66,72),(9,74),(10.66,77),(12,76),(12.66,74),(13.5,70),(16,72),(16.66,74),(17,76),(18.66,81),(20,78),(21,75),(22.66,74),(24,70),(24.66,69),(25,70),(26.66,65),(28,67),(28.66,70),(29.66,73),(30.66,76)]
    def f(m,o):
        for k,(b,c) in enumerate(ch):
            t=o+k*4*Q;w=[b,b+4 if b!=38 else b+4,b+7,b+(5 if k%2 else 9)]
            for i in range(4):m.n_(UB,t+i*Q,Q*.85,w[i],84);m.d(t+i*Q,42 if i%2 else 51,40);m.d(t+(i+.66)*Q,51,26) if i%2 else None
            m.n_(4,t+.66*Q,.3,c,46,50);m.n_(4,t+2.66*Q,.5,c,42,50);m.d(t+Q,37,34);m.d(t+3*Q,37,40)
        for q,n in mel:m.n_(MT if 16<=q<24 else VB,o+q*Q,.34,n,70 if 16<=q<24 else 78,78)
    save(twice(L,f),'m_home',loop=L,lufs=-25,br='80k')
@loop
def sneak():
    E=.2;L=64*E;B=[40,0,40,43,0,45,46,47, 40,0,40,43,0,38,39,0, 45,0,45,48,0,50,51,52, 47,0,45,43,0,42,41,0];T=[0,0,0,0,71,0,70,0, 0,67,0,0,64,0,0,0, 0,0,0,0,76,0,75,0, 72,0,0,71,0,0,66,0]
    def f(m,o):
        for i in range(64):
            t=o+i*E;b=B[i%32];a=T[i%32]
            if b:m.n_(UB,t,.2,b,90);(m.n_(SX,t,.14,b+12,40,40) if i>=32 else None)
            if a:m.n_(VB if i<32 else MT,t,.3,a,72,84)
            if i%4==2:m.d(t,39 if 0 else 37,46);m.d(t,42,26)
            m.d(t,42,30 if i%2==0 else 16)
            if i%16==15:m.d(t,46,30)
        for k in(7,23,39,55):m.n_(GT,o+(k)*E,.3,[59,64,67],50,30)
    save(twice(L,f),'m_sneak',loop=L,lufs=-25)
@loop
def chase():
    E=.155;L=64*E;R=[40,40,40,43,40,40,45,46, 40,40,40,43,40,38,39,40, 45,45,45,48,45,45,50,51, 47,47,45,45,43,43,42,41]
    def f(m,o):
        for i in range(64):
            t=o+i*E;b=R[i%32];m.n_(EB,t,.13,b-12 if b-12>27 else b,96);m.n_(GT,t,.11,b+12,64,34);m.d(t,42,54 if i%2==0 else 34)
            if i%8 in(0,3,6):m.d(t,36,100)
            if i%4==2:m.d(t,38,96)
            if i%32==0:m.d(t,49,74)
        for i,ns in((0,(64,67,71)),(3,(64,67,71)),(6,(64,69,72)),(16,(69,72,76)),(19,(69,72,76)),(24,(66,71,75)),(27,(66,69,75)),(30,(63,66,71)),(32,(64,67,71)),(35,(64,67,71)),(38,(64,70,76)),(48,(69,72,76)),(51,(69,72,78)),(56,(66,71,75)),(59,(66,71,78)),(62,(71,75,80))):m.n_(BRS,o+i*E,.16,ns,90,70)
    save(twice(L,f),'m_chase',loop=L,lufs=-22)
@loop
def dread():
    L=19.2
    def f(m,o):
        m.n_(CB,o,9.5,[28,35],66);m.n_(CB,o+9.6,9.5,[27,34],66);m.n_(TR,o+2,6.5,[52,53],40);m.n_(TR,o+11.5,6.8,[51,52,58],40)
        for t,n in((1.2,76),(1.9,77),(6.4,72),(11,79),(11.7,78),(16.1,71)):m.n_(PN,o+t,2.2,n,38,74)
        for t in(4.8,14.4):m.n_(TI,o+t,1,36,44)
        for t,n in((8.2,88),(8.5,87),(17.8,90)):m.n_(MB,o+t,1,n,36,40)
    save(twice(L,f),'m_dread',loop=L,lufs=-27)
@loop
def warm():
    Q=.5;L=32*Q;ch=[(48,(60,64,67,71)),(45,(60,64,67,69)),(41,(60,65,69,72)),(43,(59,62,65,67))]*2
    def f(m,o):
        for k,(b,c) in enumerate(ch):
            t=o+k*4*Q;m.n_(UB,t,1.4,b-12,74);m.n_(UB,t+3*Q,.4,b-5,60);m.n_(STR,t,2,c,40)
            for i,n in enumerate((c[0],c[2],c[1],c[3],c[2],c[1],c[3],c[2])):m.n_(HP,t+i*Q/2,.6,n,56,50)
        for q,n in((0,76),(1.5,79),(2,83),(5,81),(6,79),(8,77),(9.5,81),(10,84),(13,83),(14,79),(16,76),(17.5,79),(18,88),(21,86),(22,84),(24,81),(25,79),(26,77),(28,79),(30,74)):m.n_(CL,o+q*Q,.45,n,56,80)
    save(twice(L,f),'m_warm',loop=L,lufs=-25)
@loop
def dawn():
    L=16
    def f(m,o):
        for k,c in enumerate(((41,(60,65,69)),(48,(60,64,67)),(45,(60,64,69)),(46,(58,62,65)))):
            m.n_(STR,o+k*4,3.95,(c[0]-12,)+c[1],54);[m.n_(PN,o+k*4+i*.5,.9,n+12,52) for i,n in enumerate((c[1][0],c[1][1],c[1][2],c[1][1],c[1][2],c[1][0]+12,c[1][2],c[1][1]))]
    save(twice(L,f),'m_dawn',loop=L,lufs=-25)
for n,f in S.items():
    if len(sys.argv)<2 or n in sys.argv[1:]:f()
