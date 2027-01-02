import sys,time,os,json;sys.path.insert(0,'/home/claude/studio');from kit2 import *
SH=sys.argv[1];OUT=sys.argv[2];FR=sys.argv[3];W,HH,SPP=int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6])
s=reset(W,HH,SPP,exp=.35);s.render.use_persistent_data=True;s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2;s.cycles.seed=3;s.cycles.adaptive_threshold=.07;world('#5a3a30',.3)
ROT={'A':1.0,'B':.34,'C':1.32,'D':1.32}[SH];exec(open('/home/claude/studio/court_scene.py').read());G=RIGS[0]
F=12;ease=lambda x:max(0,min(1,x))**2*(3-2*max(0,min(1,x)))
def spring(x,w=9,d=3.2):return 0 if x<=0 else 1-math.exp(-d*x)*math.cos(w*x)
bpy.context.view_layer.update();HD=CAT['hd'];TGT=HD.matrix_world@Vector((-.03,-.66,-.05))
def look(x,z,pr=1):
    for i,(sd,cx,cy,cz,r,off,o) in enumerate(G['iris']):
        d=Vector((x*.55-sd*.05,-1,z*.55)).normalized();o.location=(cx+d.x*r*off,cy+d.y*r*.72*off,cz+d.z*r*1.08*off);o.rotation_euler=d.to_track_quat('-Y','Z').to_euler()
def lids(v):
    for o in G['lids']:o.rotation_euler=(-.92+v*1.55,0,0)
def brow(dz,a=0):
    for sd,o,b in G['brow']:o.location.z=b+dz;o.rotation_euler=(0,sd*a,0)
def mouth(w,hh):
    a,b=G['mouth'];a.scale=(1.15*w,.45,.95*hh);b.scale=(1.1*w,.4,.6*hh);b.location.z=-.315-.03*hh
NP=G['nose'].data.splines[0].points
def nose(g,wob=0):
    h=G['h'];bpy.context.view_layer.update();T=h.matrix_world.inverted()@TGT;A=Vector((0,-.40,-.08));L=.23
    if g<=0:P=[A,A+Vector((0,-.1,0)),A+Vector((0,-.17,.01)),A+Vector((0,-L,.02))]
    else:
        C=A+Vector((0,-1.0,-.12+wob*.3));E=T-Vector((.0,-.03,0));q=lambda t:A*(1-t)**2+C*2*t*(1-t)+E*t*t;m=max(.09,g);P=[q(0),q(m/3),q(m*2/3)+Vector((0,0,wob*.12)),q(m)+Vector((0,0,wob*.2))]
    for i,p in enumerate(P):NP[i].co=(*p,1);NP[i].radius=[1.15,1-.12*g,.9-.1*g,1.0][i]
    G['tip'].location=P[3]
def cat(blink=0,lx=0,lz=0,nod=0,tilt=0,arm=0,narrow=0):
    for sd,o in CAT['lid']:o.rotation_euler=(.12+blink*1.1+narrow*.25,-sd*.28,0)
    for sd,o in CAT['pup']:o.location=(sd*.215+(lx if not isinstance(lx,tuple) else lx[0 if sd<0 else 1]),-.448,.09+lz);
    HD.rotation_euler=(nod,tilt,0);CAT['arm'].rotation_euler=(0,arm,0)
E0=G['e'].location.copy();E1=G['e'].scale.copy()
def gavel(t,t0):  # lift, slam
    x=t-t0
    if x<-.42 or x>.5:return 0
    if x<-.09:return ease((x+.42)/.3)*.62
    if x<0:return .62*(1-(x+.09)/.09)-.16*((x+.09)/.09)
    return -.16*math.exp(-9*x)*math.cos(16*x)
def pose(t):
    look(.5,.3);lids(0);brow(0);mouth(1,1);nose(0);cat();G['h'].rotation_euler=(0,0,0);G['e'].scale=E1
    if SH=='A':
        a=gavel(t,1.25)+gavel(t,1.75);cat(blink=1 if .42<t<.58 else 0,narrow=ease((t-.7)/.3)*1,arm=a,nod=-.05*ease((t-.8)/.3)+.07*math.exp(-8*abs(t-1.29))+.05*math.exp(-8*abs(t-1.79)),tilt=.05*ease((t-2.1)/.4),lx=-.045*ease((t-2.1)/.3))
    if SH=='B':
        x=-.7 if t<.5 else .75 if t<1.0 else -.1 if t<1.5 else .7;look(x,.35 if t<1.5 else .5);lids(1 if 1.42<t<1.58 or 2.9<t<3.05 else -.05);g=max(0,1-abs(t-1.95)/.28);G['h'].location=(0,0,1.34-.05*g);G['h'].rotation_euler=(.05*g,.05*math.sin(t*2.1),0)
        sp=2.3<t<2.75;mouth(.75+(.5 if sp else 0),.55+(.85*abs(math.sin((t-2.3)*9)) if sp else 0));brow(.03+.03*math.sin(t*14)*(t<2.2),-.12)
        if t>2.8:mouth(1.7,.22);brow(.05,-.2);look(.15,.1)
        nose(0)
    if SH in'CD':
        u=t if SH=='C' else 99;g=.02+.08*spring(u-.55,16,7)+.14*spring(u-.95,14,6)+.76*(ease((u-1.45)/.62)) if u<90 else 1
        if u>2.05:g=1+.0*u
        wb=math.exp(-4*max(0,u-2.07))*math.sin(20*(u-2.07))*.5 if 2.07<u<90 else 0
        sc=1+.0;nose(0 if u<.55 else min(1,g),wb);pop=max(0,1-abs(u-.62)/.14)+max(0,1-abs(u-1.02)/.14);G['e'].scale=(E1.x*(1+.05*pop),E1.y*(1+.05*pop),E1.z*(1-.05*pop));lids(1 if 2.6<u<2.72 else -.12);look(-.1+.0,-.35 if u>.6 else .3);brow(.05 if u>.55 else 0,-.15);mouth(1.1 if u<.55 else .8+.25*pop,1.0 if u>.55 else .5)
        if SH=='C':
            hit=u>2.07;cat(lx=(.075,-.075) if u>2.35 else -.07 if u>.7 else 0,lz=-.02 if u>2.35 else -.04 if u>.7 else 0,nod=-.10*math.exp(-5*max(0,u-2.07))*(hit)+.04*(u>2.35),blink=1 if hit and u<2.3 else 0);FE.location=(-.5+.0,-1.14,.95+(.028 if u>1.5 else 0))
        else:
            k=t;cat(lx=(.08,-.08) if k<.55 else (-.01,.01),lz=-.03 if k<.55 else 0,blink=ease((k-.55)/.12) if k<.85 else 1-ease((k-.85)/.15),narrow=1.25*ease((k-.9)/.1),arm=gavel(k,1.75),nod=.05*ease((k-.9)/.2)+.09*math.exp(-8*abs(k-1.79)))
CAMS={'A':((.25,-4.6,2.75),(.72,1.0,2.5),46,(.95,.6,2.7)),'B':((-1.25,-4.3,2.05),(-1.78,.1,1.86),58,(-1.7,-.35,2.0)),'C':((-.3,-8.7,2.45),(-.22,.2,1.98),50,(-.8,-.2,2.1)),'D':((.35,-3.9,2.75),(.78,1.0,2.62),50,(1.0,.5,2.7))}
c=CAMS[SH];cam(c[0],c[1],c[2],focus=c[3],f=2.4)
a,b,st=[int(x) for x in FR.split(':')];os.makedirs(OUT,exist_ok=True)
SEEN={}
for f in range(a,b,st):
    p=f'{OUT}/{SH}{f:03}.png'
    if os.path.exists(p):continue
    pose(f/F+.001);bpy.context.view_layer.update();t0=time.time()
    sg=str([[round(v,3) for r in o.matrix_world for v in r] for o in [G['h'],G['e'],HD,CAT['arm'],FE]+[x[6] for x in G['iris']]+G['lids']+[x[1] for x in G['brow']]+G['mouth']+[x[1] for x in CAT['lid']+CAT['pup']]])+str([[round(v,3) for v in q.co] for q in NP])
    if sg in SEEN:
        import shutil;shutil.copy(SEEN[sg],p);print('COPY',SH,f,flush=True);continue
    render(p);SEEN[sg]=p;print('FRAME',SH,f,round(time.time()-t0,1),flush=True)
