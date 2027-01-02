"""plates.py NAME|all W H SPP -> court/NAME.png"""
import sys,os;sys.path.insert(0,'/home/claude/studio');import kit2;from looks import *
N=sys.argv[1].split(',');W,Hh,SP=[int(x) for x in sys.argv[2:5]];OUT='/home/claude/studio/court/';os.makedirs(OUT,exist_ok=True)
def begin(alpha=False,exp=.35):
    kit2.MC.clear();kit2.RIGS.clear();s=reset(W,Hh,SP,exp=exp);s.cycles.adaptive_threshold=.05;s.render.film_transparent=alpha;s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';world('#6d5a66',.35);return s
def room():
    g=dict(globals());g['ROT']=0;exec(open('court_base.py').read(),g);return g
def out(n):render(OUT+n+'.png');print('P',n,flush=True)
def cat(g,lid=.15,pup=1,mouth=0,mad=0):
    C=g['CAT']
    for o in C['lid']:o.rotation_euler=(.12+lid,o.rotation_euler[1],o.rotation_euler[2])
def rail(g,x0,y,w,h,label=None,z0=0):
    WD,WD2,GO=g['WD'],g['WD2'],g['GO'];box(x0,y,z0+h/2,w,.3,h,WD,bev=.05);box(x0,y-.04,z0+h+.03,w+.2,.46,.12,WD2,bev=.05);n=max(3,int(w/.34))
    for i in range(n):box(x0-w/2+w*(i+.5)/n,y-.17,z0+h*.5,.13,.08,h*.74,WD2,bev=.03)
    if label:box(x0,y-.24,z0+h*.55,len(label)*.125+.25,.05,.3,mat('#fbf3df',.6),bev=.02);text(label,(x0,y-.275,z0+h*.55),.19,mat('#a3251f',.5),ex=.004)
def spots(tx,tz=1.4):
    light('AREA',(tx-2.4,-3.6,4.4),(tx,.2,1.3),300,'#ffd2a0',1.6);light('SPOT',(tx,-1.6,5.4),(tx,.6,1.2),420,'#fff0d0',.3,spot=.7,blend=.6);light('AREA',(tx+3.4,-1.5,3),(tx,1,1.6),130,'#ff9a6a',1.4);light('AREA',(tx,2.1,4.8),(tx,.8,1.8),100,'#8fd0ff',2)
def EX_(k):
    """every exhibit, modelled as a toy standing at 0,0,0"""
    eye=lambda x,y,z,r=.07:(ball(x,y,z,r,mat('#ffffff',.1,0,1)),ball(x*1.02,y-r*.72,z,r*.5,mat('#0b0809',.1,0,1)))
    if k=='fish':
        FS=mat('#3fa7c4',.2,0,.9,bump=.5,bscale=24,kind='vor');ball(0,0,.42,.42,FS,s=(1.4,.5,.8));lathe([(0,0),(.1,.03),(.3,.34),(.04,.26)],FS,loc=(.52,0,.42),s=(1,.3,1)).rotation_euler=(0,1.57,0);eye(-.34,-.19,.52,.09);tube([(-.55,-.1,.33),(-.48,-.17,.3),(-.4,-.19,.31),(-.34,-.2,.35)],.016,mat('#c0596a',.3));HT=mat('#26222e',.5,0,.3,.5);cyl(-.1,0,.77,.27,.04,HT);cyl(-.1,0,.93,.17,.3,HT);torus(-.1,0,.82,.17,.025,mat('#d6463f',.5))
    if k=='sock':
        SO=mat('#e7e2d5',.9,0,0,.9,bump=.8,bscale=70,kind='vor');RD=mat('#d6463f',.9,0,0,.9,bump=.8,bscale=70,kind='vor');tube([(0,0,1.15),(.02,0,.7),(-.03,-.02,.28),(-.5,-.06,.17)],.2,SO,taper=[1,1,1.12,1.05]);[torus(0,0,z,.2,.045,RD,s=(1,1,.9)) for z in(1.1,.98)];ball(-.52,-.06,.17,.215,RD,s=(1,1,1));[ball(-.3+i*.17,-.26-(i%2)*.1,.05+.0*i,.05+.015*(i%3),mat('#bfe6ff',.02,0,1,trans=.8),s=(1.3,1.1,.5)) for i in range(6)]
    if k=='cheese':
        import bmesh;CH=mat('#ffc93d',.35,.3,.3);me=bpy.data.meshes.new('c');b=bmesh.new();P=[(-.7,-.35,0),(.6,-.45,0),(.55,.5,0),(-.7,-.35,.62),(.6,-.45,.62),(.55,.5,.62)];v=[b.verts.new(p) for p in P];[b.faces.new([v[i] for i in f]) for f in((0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5))];b.to_mesh(me);o=bpy.data.objects.new('c',me);bpy.context.collection.objects.link(o);m=o.modifiers.new('b','BEVEL');m.width=.05;m.segments=4;o.data.materials.append(CH)
        for x,z,r in((-.3,.4,.11),(.05,.2,.15),(.34,.43,.1),(-.05,.5,.06),(.42,.14,.07)):ball(x,-.41-.035*x*2,z,r,mat('#d99a17',.5,.2),s=(1,.22,1))
        eye(-.06,-.1,.72,.1);eye(.2,-.13,.72,.1);tube([(-.02,-.2,.63),(.05,-.22,.645),(.1,-.22,.645),(.17,-.22,.63)],.012,mat('#7a4a10',.5))
    if k=='duck':
        Y=mat('#ffd23a',.18,.2,.9);ball(0,0,.4,.44,Y,s=(1.2,.95,.9));ball(-.26,0,.95,.3,Y);lathe([(0,0),(.16,.02),(.1,.14),(0,.2)],Y,loc=(.45,0,.5)).rotation_euler=(0,.9,0);ball(-.56,-.02,.9,.13,mat('#ff7a2a',.25,.2,.6),s=(1.3,1.1,.42));eye(-.4,-.2,1.02,.065);SG=mat('#14141c',.1,0,1);[cyl(-.42+d,-.28+.06*d,1.02,.1,.03,SG,rot=(1.45,0,-.35)) for d in(0,.22)];tube([(-.5,-.3,1.06),(-.35,-.32,1.07),(-.2,-.3,1.07),(-.02,-.2,1.05)],.014,SG);[ball(.1,sx*.41,.42,.2,Y,s=(1.4,.3,.8)) for sx in(-1,)]
    if k=='rolls':
        TP=mat('#f7f4ee',.95,0,0,.6,bump=.35,bscale=40);KR=mat('#b48a5c',.8)
        for r,n in enumerate((4,3,2,1)):
            for i in range(n):x=(i-(n-1)/2)*.4;z=.17+r*.33;cyl(x,0,z,.19,.34,TP,bev=.03);cyl(x,0,z,.07,.345,KR,bev=.005)
        box(.62,-.3,.008,.34,.9,.012,TP,bev=.003)
    if k=='cucumber':
        CU=mat('#4f9a3c',.35,.2,.4,bump=.7,bscale=16,kind='vor');tube([(-.05,0,.05),(0,0,.4),(.02,0,.8),(0,0,1.15)],.2,CU,taper=[.95,1.05,1.05,.9]);ball(0,0,1.15,.18,CU);ball(-.05,0,.04,.19,CU);eye(-.09,-.19,.86,.075);eye(.11,-.19,.86,.075);tube([(-.08,-.215,.66),(-.02,-.23,.63),(.05,-.23,.63),(.11,-.215,.66)],.014,mat('#1f4a18',.5));HT=mat('#7a2f9a',.6,0,0,.8);cyl(0,0,1.33,.24,.03,HT);cyl(0,0,1.47,.15,.26,HT);torus(0,0,1.37,.15,.022,mat('#ffcf3a',.4))
    if k=='brush':
        PB=mat('#39b6e8',.15,.2,.9);tube([(.75,0,.16),(.3,0,.1),(-.1,0,.16),(-.62,0,.3)],.075,PB,taper=[1,1.1,.8,1.1]);box(-.58,0,.34,.5,.17,.1,PB,rot=(0,.24,0),bev=.04)
        for i in range(6):
            for j in range(3):x=-.76+i*.075;rod((x,-.05+j*.05,.4-(x+.58)*.24),(x+.03*((i*7+j)%3-1),-.05+j*.05,.62-(x+.58)*.24),.022,mat(('#ffffff','#ff8fb3','#ffffff')[j],.5))
        ball(.45,-.05,.25,.05,mat('#d6463f',.3))
    if k=='balloon':
        BL=mat('#e8402f',.06,.5,1);ball(0,0,1.0,.45,BL,s=(1,1,1.15));lathe([(.01,0),(.07,-.06),(.0,-.02)],BL,loc=(0,0,.47));tube([(0,0,.42),(.08,0,.3),(-.07,0,.18),(.02,0,.02)],.012,mat('#f4efe4',.7));eye(-.13,-.4,1.08,.085);eye(.13,-.4,1.08,.085);tube([(-.1,-.455,.85),(-.03,-.46,.89),(.03,-.46,.89),(.1,-.455,.85)],.014,mat('#7a1810',.4));box(0,-.05,.05,.3,.2,.1,mat('#ffcf3a',.3),bev=.03)
    if k=='trumpet':
        BR=mat('#f3b63a',.16,metal=.95);tube([(.75,0,.45),(.3,0,.45),(-.2,0,.45),(-.45,0,.45)],.035,BR);lathe([(.035,0),(.05,.12),(.12,.28),(.3,.4),(.32,.41),(.28,.4),(.03,.1)],BR,loc=(-.4,0,.45)).rotation_euler=(0,-1.57,0);torus(.15,0,.33,.2,.03,BR,rot=(1.57,0,0),s=(1.6,.62,1));[(cyl(x,0,.45,.05,.34,BR,bev=.01),cyl(x,0,.67,.045,.03,mat('#f7efe0',.2))) for x in(.02,.15,.28)];cyl(.79,0,.45,.05,.05,BR,rot=(0,1.57,0));ball(-.8,-.02,.4,.2,mat('#d9622a',.15,.2,.9),s=(.5,1.2,1));[ball(-.88,-.12+i*.11,.35+.1*(i%2),.05,mat(('#7fb33c','#f4d9a0','#e88a2a')[i%3],.4)) for i in range(4)];ball(-.95,-.05,.03,.26,mat('#d9622a',.1,.2,.9),s=(1.2,1,.13))
ALL_EX=['fish','sock','cheese','duck','rolls','cucumber','brush','balloon','trumpet']
def do(n):
    a=n.endswith('_f')
    if n.startswith('wide') or n.startswith('judge'):
        begin();g=room();exec(open('court_lights.py').read(),{**globals(),**g});rail(g,-1.9,-.3,1.7,.95,'THE ACCUSED')
        m=n.split('_')[1];C=g['CAT'];hd=C['hd'];bx=1.15
        for s_,o in C['lid']:o.rotation_euler[0]+={'calm':0,'mad':.28,'closed':1.05,'talk':-.12}[m]
        for s_,o in C['pup']:o.scale[0]*={'calm':1,'mad':.7,'closed':1,'talk':1.7}[m]
        if m=='mad':[rod((s_*.1,-.5,.16),(s_*.36,-.47,.31),.032,mat('#5a2a1a',.6),hd) for s_ in(-1,1)];C['arm'].rotation_euler=(.0,.35,0);hd.rotation_euler=(.1,0,0)
        if m=='talk':ball(0,-.5,-.27,.1,mat('#6a1a22',.3,.3,.4),hd,s=(1,.5,1.1));ball(0,-.545,-.31,.05,mat('#f08a90',.3,.4,.4),hd,s=(1,.4,.6));hd.rotation_euler=(-.12,0,0)
        if m=='closed':hd.rotation_euler=(.12,.14,0)
        if n[0]=='w':cam((-.25,-7.9,2.35),(-.2,.6,1.85),40,focus=(1.1,1,2.4),f=4)
        else:cam((.55,-3.1,2.75),(bx-.05,1.2,2.62),50,focus=(bx,.8,2.7),f=3.5)
        return out(n)
    if n in('dock_b','dock_f','stand_b','stand_f','jury_b','jury_f','desk_b','desk_f'):
        begin(a);k=n.split('_')[0];g=room();D={'dock':(-2.1,2.1,.98,'THE ACCUSED'),'stand':(2.0,1.9,.95,'WITNESS'),'jury':(-.6,7.4,.8,'THE JURY'),'desk':(.1,2.6,.9,None)}[k];x=D[0];keep=set(bpy.data.objects)
        for o in list(keep):
            if a:o.hide_render=True
            elif o.parent is None and abs(o.location.x-1.15)<1.9 and o.location.y<2.1 and o.location.z>.3 or o.parent is not None:o.hide_render=True
        if a or k!='x':
            if a:
                rail(g,x,-.55,D[1],D[2],D[3])
                if k=='stand':[(rod((x+.62,-.6,1.02),(x+.5,-.55,1.34),.02,g['GO']),ball(x+.49,-.56,1.37,.065,mat('#2a2a33',.4,metal=.6,bump=.5,bscale=60)))]
                if k=='desk':
                    for i,(c,w) in enumerate((('#b23a34',.6),('#2f6b8f',.55),('#e0b84a',.5))):box(x-.85,-.6,1.02+i*.1,w,.36,.09,mat(c,.5),rot=(0,0,.1*i-.1),bev=.015)
                    [box(x+.6+.02*i,-.6,.985+.008*i,.42,.34,.008,mat('#fbf6ea',.8),rot=(0,0,.05*i),bev=.002) for i in range(6)];lathe([(.16,0),(.15,.05),(.1,.12),(0,.14)],g['GO'],loc=(x+1.0,-.62,1.0));ball(x+1.0,-.62,1.16,.025,g['GO'])
        spots(x);z=1.35 if k!='jury' else 1.55
        if k=='jury':light('AREA',(2.2,-3.6,4.4),(1,.2,1.3),260,'#ffd2a0',1.6);cam((x,-9.2,1.9),(x,0,1.5),40,focus=(x,0,1.4),f=8)
        else:cam((x,-5.6,1.75),(x,0,1.38),50,focus=(x,0,1.4),f=2.2 if not a else 20)
        return out(n)
    if n.startswith('ex_'):
        begin();g=room();[setattr(o,'hide_render',True) for o in bpy.data.objects if o.parent is not None or (abs(o.location.x-1.15)<1.9 and o.location.y<2.1 and o.location.z>.3)]
        for o in list(bpy.data.objects):o['old']=1
        O=set(bpy.data.objects);EX_(n[3:]);E=bpy.data.objects.new('E',None);bpy.context.collection.objects.link(E)
        for o in set(bpy.data.objects)-O-{E}:
            if o.parent is None:o.parent=E
        E.location=(-2+(.15 if n=='ex_trumpet' else 0),-.7,.95 if n=='ex_fish' else 1.02);E.scale=(.98 if n in('ex_fish','ex_cheese','ex_brush','ex_sock') else .68 if n=='ex_cucumber' else .8,)*3;E.rotation_euler=(0,0,.18)
        cyl(-2,-.7,.45,.95,.9,g['WD'],bev=.05);cyl(-2,-.7,.95,1.06,.12,g['WD2'],bev=.05);torus(-2,-.7,.9,1.0,.03,g['GO']);box(-2,-1.72,.48,1.5,.06,.32,mat('#fbf3df',.6),bev=.02);text('EXHIBIT A',(-2,-1.76,.48),.22,mat('#a3251f',.5),ex=.004)
        light('AREA',(-4.2,-3.6,3.8),(-2,-.7,1.5),230,'#ffd2a0',1.3);light('SPOT',(-2,-1.9,5),(-2,-.7,1.4),460,'#fff6dc',.25,spot=.42,blend=.5);light('AREA',(.8,-1.2,2.6),(-2,-.7,1.5),120,'#7fc4ff',1.2);light('AREA',(-2,1.9,3.4),(-2,-.5,1.5),120,'#ffb37a',1)
        cam((-2,-4.9,2.0),(-2,-.6,1.42),50,focus=(-2,-1.1,1.5),f=1.8);return out(n)
    if n in('jail_b','jail_f'):
        begin(a,.3);ST=mat('#6f7a8c',.8,bump=.4,bscale=12)
        if not a:
            box(0,1.6,2,9,.2,5,ST)
            for r in range(8):
                for c in range(9):box(-4+c+(r%2)*.5,1.46,.3+r*.5,.94,.1,.44,mat(('#7c8799','#727d8f','#8690a2')[(r*5+c*3)%3],.85,bump=.3,bscale=14),bev=.05)
            box(0,0,-.1,9,4,.2,mat('#4a5160',.6));box(1.7,1.0,.55,1.9,.8,.12,mat('#8a6a4a',.6),bev=.04);ball(1.15,1.0,.72,.25,mat('#e9e2d2',.9,0,0,.6),s=(1.3,.9,.5));box(-1.9,1.36,2.6,.9,.1,.7,mat('#9fd0ff',.5,emit=1.3),bev=.02);[cyl(-2.2+i*.2,1.28,2.6,.03,.75,mat('#2b3038',.4,metal=.8)) for i in range(4)]
            for i in range(4):rod((.5+i*.09,1.39,2.25),(.5+i*.09,1.39,2.5),.012,mat('#f4f1e8',.9))
            rod((.44,1.38,2.28),(.84,1.38,2.48),.012,mat('#f4f1e8',.9))
        else:
            M=mat('#3a4250',.25,metal=.9)
            for i in range(9):cyl(-2.8+i*.7,-1.2,1.5,.06,4.4,M)
            box(0,-1.2,.35,6.4,.12,.16,M,bev=.03);box(0,-1.2,2.52,6.4,.12,.16,M,bev=.03);box(.35,-1.3,1.25,.36,.12,.42,M,bev=.04);ball(.35,-1.37,1.28,.045,mat('#0b0c10',.6))
        light('AREA',(-2.6,-3.4,3.6),(0,0,1.2),240,'#ffe0b8',1.3);light('SPOT',(-1.9,-.2,4.2),(.1,.4,.9),260,'#9fc8ff',.3,spot=.7);light('AREA',(3,-1,2.4),(0,0,1),80,'#ff9a6a',1);cam((0,-5.6,1.7),(0,0,1.38),50,focus=(0,0,1.4),f=2.8 if not a else 20);return out(n)
    if n=='free':
        begin(exp=.25);world('#8fd0ff',1.1);box(0,0,-.1,30,16,.2,mat('#86c25a',.9,0,0,.6,bump=.6,bscale=30));box(0,-1.5,-.03,2.2,9,.1,mat('#e6d3ae',.8),bev=.02);SN=mat('#f4ead6',.6);RF=mat('#d9694f',.6,bump=.3,bscale=8)
        G=(0,5.2);box(G[0],G[1],1.4,6.4,2.4,2.8,mat('#efdfc2',.7));box(0,3.9,.15,6.8,.9,.3,SN,bev=.04);box(0,3.6,.07,7.2,1.2,.16,SN,bev=.04)
        for i in range(6):cyl(-2.6+i*1.04,3.85,1.55,.2,2.6,SN)
        box(0,3.9,2.98,6.8,1.0,.28,SN,bev=.04);import bmesh;me=bpy.data.meshes.new('r');b=bmesh.new();P=[(-3.6,3.35,3.1),(3.6,3.35,3.1),(0,3.35,4.5),(-3.6,6.3,3.1),(3.6,6.3,3.1),(0,6.3,4.5)];v=[b.verts.new(p) for p in P];[b.faces.new([v[i] for i in f]) for f in((0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1))];b.to_mesh(me);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o);o.data.materials.append(RF);o.modifiers.new('b','BEVEL').width=.05
        box(0,3.72,1.0,1.1,.1,1.9,mat('#7d3f24',.5),bev=.03)
        R_=random.Random(3)
        for x,y,s_ in((-3.9,2.6,1),(3.9,2.9,1.1),(-6.4,4.4,1.3),(6.6,4.6,1.2),(-3.2,1.2,.45),(3.3,1.3,.5)):cyl(x,y,.5*s_,.12*s_,1.2*s_,mat('#8a5a34',.8));[ball(x+R_.uniform(-.4,.4)*s_,y+R_.uniform(-.3,.3)*s_,1.5*s_+R_.uniform(-.2,.5)*s_,.55*s_,mat('#5fae4a',.85,.1,0,.7,bump=.6,bscale=14)) for _ in range(6)]
        for x,z,s_ in((-5,5.6,1),(3.8,6.1,1.2),(7,5.2,.8),(-8.2,6.4,1)):[ball(x+d*s_,9,z+abs(d)*-.12,.55*s_*(1.2-abs(d)*.5),mat('#ffffff',.9,emit=.35),s=(1.2,1,.8)) for d in(-.8,-.3,.3,.8)]
        l=bpy.data.lights.new('s','SUN');l.energy=3.4;l.angle=.03;l.color=(1,.93,.8);o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(.75,-.35,.5);cam((0,-6.2,1.7),(0,0,1.62),38,focus=(0,0,1.3),f=3);return out(n)
    if n=='nose':
        begin(exp=.3);CU=mat('#5b2a86',.8,0,0,.9,bump=.25,bscale=40);V=[]
        for i in range(34):cyl(-5.4+i*.33,1.9+(i%2)*.12,2,.24,5.4,CU)
        box(0,0,-.1,12,5,.2,mat('#3a2030',.25,0,.6,col2='#2a1624',cs=2));WO=mat('#f2c65a',.4,0,.4,col2='#d9a53c',cs=4);box(.95,.55,.64,5.1,.1,.44,WO,bev=.03);IK=mat('#3a1a12',.5)
        for i in range(25):box(-1.45+i*.2,.49,.8-(.05 if i%4 else .09)/1,.018,.02,.1 if i%4 else .18,IK,bev=.002)
        for x,t in((-.95,'HONEST'),(.0,'FIB'),(.95,'LIE'),(1.98,'WHOPPER'),(3.0,'WOW')):text(t,(x,.485,.55),.15,IK,ex=.003)
        light('SPOT',(-1.2,-3,5.2),(-.5,.2,1.1),620,'#fff0d0',.3,spot=.6,blend=.35);light('AREA',(3.6,-2.8,3.4),(1.4,.4,1),170,'#ff8fb8',1.4);light('AREA',(-4,-2,3),(-1.5,1.6,2),110,'#6fa8ff',1.5);cam((.65,-7.2,1.72),(.65,0,1.3),50,focus=(.6,.1,1.3),f=3.2);return out(n)
L=['wide_calm','wide_mad','judge_calm','judge_mad','judge_closed','judge_talk','dock_b','dock_f','stand_b','stand_f','jury_b','jury_f','desk_b','desk_f','jail_b','jail_f','free','nose']+['ex_'+e for e in ALL_EX]
for n in (L if N==['all'] else N):
    from PIL import Image
    f=OUT+n+'.png'
    if os.path.exists(f) and Image.open(f).size==(W,Hh) and '--force' not in sys.argv:continue
    try:do(n)
    except Exception as e:import traceback;traceback.print_exc()
print('ALL')
