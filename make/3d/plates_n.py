"""plates.py NAME|all W H SPP -> court/NAME.png"""
import sys,os;sys.path.insert(0,'/home/claude/studio');import kit2;from looks import *
N=sys.argv[1].split(',');W,Hh,SP=[int(x) for x in sys.argv[2:5]];OUT='/home/claude/studio/hush/';os.makedirs(OUT,exist_ok=True)
def begin(alpha=False,exp=.35):
    kit2.MC.clear();kit2.RIGS.clear();s=reset(W,Hh,SP,exp=exp);s.cycles.adaptive_threshold=.05;s.render.film_transparent=alpha;s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';world('#6d5a66',.35);globals().update(DW=mat('#3d4a5c',.9,bump=.2,bscale=30),TR=mat('#6a5240',.6,0,.2));return s

def out(n):render(OUT+n+'.png');print('P',n,flush=True)
WOOD=lambda c='#6b4630',d='#4a2e1e',k=1.8:mat(c,.45,0,.3,col2=d,cs=k)
def spline(P,r,m,t=None):return tube(P,r,m,taper=t) if t else tube(P,r,m)
def IT(ox=0,oy=0,jaw=0,prop=None):
    SK=mat('#a9bcd8',.5,.25,bump=.3,bscale=14);lathe([(0,0),(.16,0),(.2,.6),(.17,1.2),(.27,1.75),(.22,2.1),(.1,2.25),(0,2.27)],SK,loc=(ox,oy,0))
    for s_ in(-1,1):
        up=prop in('sock','hat') and s_==1
        P=[(ox+s_*.2,oy,2.02),(ox+s_*.55,oy-.12,1.72),(ox+s_*.7,oy-.4,1.3),(ox+s_*.72,oy-.62,1.68),(ox+s_*.74,oy-.66,1.86)] if not up else [(ox+.2,oy,2.02),(ox+.6,oy-.15,1.8),(ox+.85,oy-.45,1.75),(ox+.95,oy-.62,2.1),(ox+.96,oy-.66,2.26)]
        tube(P,.06,SK,taper=[1.3,1,.9,.8,.9]);hx,hy,hz=P[-1]
        for k in range(4):tube([(hx,hy,hz),(hx+s_*(.05-.03*k),hy-.05,hz+.1+k*.03),(hx-s_*(.0+.03*k),hy-.12,hz+.14+k*.05),(hx-s_*(.05+.03*k),hy-.17,hz+.1+k*.05)],.028,SK,taper=[1,1,.9,.5])
    HZ=2.58;ball(ox,oy-.06,HZ,.34,SK,s=(.9,.9,1.16),seg=64)
    for s_ in(-1,1):ball(ox+s_*.42,oy,HZ+.1,.25,SK,s=(.95,.28,1.3),rot=(0,s_*.35,s_*.3));ball(ox+s_*.44,oy-.05,HZ+.1,.17,mat('#5b4a8a',.6,.2),s=(.85,.26,1.25),rot=(0,s_*.35,s_*.3));tube([(ox+s_*.07,oy-.36,HZ+.12),(ox+s_*.12,oy-.365,HZ+.10),(ox+s_*.17,oy-.34,HZ+.11),(ox+s_*.21,oy-.3,HZ+.14)],.012,mat('#5f6f90',.7))
    ball(ox,oy-.27,HZ-.16-jaw*.08,.2,mat('#14060a',.4),s=(1.08,.5,.5+jaw));TE=mat('#efe6cf',.25,.2,.5)
    for i in range(9):a=(i-4)/4;[ball(ox+a*.17,oy-.385+abs(a)*.07,HZ-.16+d*(.055-abs(a)*.025)-(jaw*.24*(1-abs(a)*.4) if d<0 else -jaw*.02),.026,TE,s=(.75,.6,1.25),seg=16) for d in(-1,1)]
    if prop=='hat':
        lathe([(.2,0),(.1,.28),(0,.52)],mat('#e5484d',.4,0,.5),loc=(ox+.04,oy-.02,HZ+.36));ball(ox+.04,oy-.02,HZ+.9,.06,mat('#ffd23a',.5));[torus(ox+.04,oy-.02,HZ+.42+k*.13,.19-k*.045,.018,mat('#ffd23a',.5)) for k in range(3)];tube([(ox+.05,oy-.45,HZ-.17),(ox+.15,oy-.6,HZ-.18),(ox+.25,oy-.72,HZ-.14),(ox+.3,oy-.78,HZ-.02)],.04,mat('#4fc3ff',.5),taper=[.5,.9,1,1.1])
    if prop=='sock':
        SO=mat('#e7e2d5',.9,0,0,.9,bump=.8,bscale=70,kind='vor');RD=mat('#d6463f',.9,0,0,.9,bump=.8,bscale=70,kind='vor');X,Y,Z=ox+.95,oy-.78,2.28;tube([(X,Y,Z),(X,Y,Z-.35),(X-.02,Y,Z-.62),(X-.3,Y,Z-.72)],.1,SO);ball(X-.31,Y,Z-.72,.108,RD);torus(X,Y,Z-.04,.1,.025,RD)
    if prop=='wig':
        HR=mat('#e6bd5c',.5,0,.15,.4,bump=.4,bscale=34);R_=random.Random(5);[ball(ox+R_.uniform(-.34,.34),oy-.05+R_.uniform(-.22,.2),HZ+.3+R_.uniform(-.02,.22),.13,HR,seg=18) for _ in range(26)];[ball(ox+s*.36,oy-.1,HZ-.02-k*.13,.1,HR,seg=18) for s in(-1,1) for k in range(3)];GL=mat('#14121a',.2,0,.8);[torus(ox+s*.14,oy-.39,HZ+.11,.11,.018,GL,rot=(1.57,0,0)) for s in(-1,1)];rod((ox-.03,oy-.4,HZ+.11),(ox+.03,oy-.4,HZ+.11),.014,GL);ball(ox,oy-.44,HZ+.0,.09,mat('#f0b795',.4,.3),s=(.9,1.5,.9))
def flame(x,y,z):lathe([(0,0),(.03,.02),(.038,.06),(.02,.13),(0,.19)],mat('#ffb040',.3,emit=28),loc=(x,y,z))
def do(n):
    a=n.endswith('_f') or n.startswith('it_') or n.startswith('candle')
    if n in('room_b','room_f'):
        begin(a,.55);world('#1c3060',.22)
        if not a:
            box(0,1.5,-.1,9,10,.2,WOOD());
            for s_ in(-1,1):box(s_*2.85,2.6,1.9,3.5,.2,4,DW,bev=.01);box(s_*2.85,2.48,.5,3.5,.06,1,TR,bev=.02);box(s_*1.14,2.6,1.55,.14,.34,3.1,TR,bev=.03);box(s_*1.2,4.6,1.9,.2,4,4,DW,bev=.01)
            box(0,2.6,3.5,2.3,.2,.9,DW,bev=.01);box(0,2.56,3.08,2.5,.36,.16,TR,bev=.03);box(0,6.5,2.2,3,.1,5,mat('#7fa6e0',.5,emit=.16),bev=.01)
            for x,z,r in((-2.0,2.35,.06),(-2.95,2.0,-.04),(2.1,2.25,-.09),(3.1,2.4,.05)):box(x,2.46,z,.62,.06,.78,mat('#a87a3c',.35,0,.5),rot=(0,r,0),bev=.03);box(x,2.42,z,.48,.04,.64,mat('#232a36',.5),rot=(0,r,0),bev=.01);ball(x,2.40,z-.02,.15,mat('#8d8578',.7),s=(1,.3,1.2))
            light('AREA',(.1,6.2,2.4),(0,0,1.4),170,'#7aa4ff',2.2);light('AREA',(-3.6,-2.6,3),(0,0,1),26,'#4a6fd0',2);light('POINT',(0,-1.0,.6),(0,0,0),42,'#ff9a3c',.3);fog((0,2.2,2),(9,9,4.2),.035,'#b8c8e8')
        else:
            BL=mat('#8a4a6a',.95,0,0,.9,bump=.8,bscale=26,kind='wave');tube([(-3.9,-.5,.1),(-2.2,-.75,.3),(-.9,-.7,.36),(.9,-.72,.34),(2.3,-.75,.3),(3.9,-.5,.1)],.36,BL,taper=[1.2,1.05,1,1,1.05,1.2]);tube([(-3.9,-1.0,-.05),(-2,-1.25,.02),(0,-1.2,.05),(2,-1.27,.02),(3.9,-1.0,-.05)],.34,BL)
            light('AREA',(-3.6,-2.6,3),(0,0,1),40,'#4a6fd0',2);light('POINT',(0,-2.1,.9),(0,0,0),90,'#ff9a3c',.3);light('POINT',(-1.5,-2.1,.8),(0,0,0),30,'#ff9a3c',.3);light('POINT',(1.5,-2.1,.8),(0,0,0),30,'#ff9a3c',.3)
        cam((0,-7.9,1.5),(0,0,1.36),46,focus=(0,-.5,1.1),f=2.2 if not a else 22);return out(n)
    if n.startswith('it_'):
        begin(True,.5);world('#1c3060',.3);IT(0,0,0 if n!='it_open' else .7,n[3:] if n[3:] in('hat','sock','wig') else None);light('AREA',(-1.6,2.4,3.4),(0,0,2.2),260,'#8fb4ff',1.4);light('AREA',(1.8,2.2,3.0),(0,0,2.2),200,'#8fb4ff',1.4);light('AREA',(0,-3.4,.5),(0,0,2.4),55,'#ffc890',.7);light('AREA',(-2,-3,3.6),(0,0,2.3),50,'#a8c4ff',1.5);cam((0,-9,1.9),(0,0,1.86),46,focus=(0,0,2),f=22);return out(n)
    if n.startswith('candle'):
        begin(True,.5);world('#33405f',.25);WX=mat('#f0e2c0',.4,.7);cyl(0,0,.03,.2,.05,mat('#b08a3c',.25,metal=.9),bev=.02);cyl(0,0,.28,.095,.46,WX,bev=.03);[ball(.095*math.cos(t),.095*math.sin(t),.05+.46*q,.024,WX,s=(1,1,2.6),seg=16) for t,q in((-1.2,.8),(-2.2,.7),(.3,.75),(-1.7,.55))];rod((0,0,.5),(.008,0,.57),.008,mat('#1a1210',.8))
        if n=='candle_on':flame(0,0,.55);light('POINT',(0,-.3,.75),(0,0,0),7,'#ff9a3c',.06);light('POINT',(0,-.6,.3),(0,0,0),5,'#ff9a3c',.1)
        else:tube([(0,0,.58),(.05,0,.7),(-.05,0,.84),(.05,0,1.0)],.012,mat('#9aa4b4',.9),taper=[.5,1,1.4,.3]);light('AREA',(-1,-2,2),(0,0,.3),14,'#7fa0e0',1)
        cam((0,-6,.9),(0,0,.5),110,focus=(0,0,.4),f=22);return out(n)
    if n in('scare1','scare2'):
        begin(False,.5);world('#0a1020',.2);IT(0,0,1.0 if n=='scare1' else .55,None if n=='scare1' else 'wig');box(0,3,2,12,.1,8,mat('#0d1626',.9));light('AREA',(0,-1.7,1.5),(0,0,2.6),75,'#ffd0a0',.5);light('AREA',(-1.6,1.6,3.3),(0,0,2.5),160,'#7fa8ff',1);light('AREA',(1.6,1.6,3.3),(0,0,2.5),160,'#7fa8ff',1);cam((0,-2.35,2.2),(0,-.1,2.5),34,focus=(0,-.4,2.5),f=3);return out(n)
    if n=='out':
        begin(False,.5);world('#16244a',.5);box(0,0,-.1,40,30,.2,mat('#25344a',.95,bump=.5,bscale=8));H_=mat('#39465e',.85,bump=.3,bscale=16);RF=mat('#1f2838',.7,bump=.5,bscale=10,kind='wave');box(0,3,1.5,4.6,3,3,H_,bev=.03)
        import bmesh;me=bpy.data.meshes.new('r');b=bmesh.new();P=[(-2.7,1.3,2.95),(2.7,1.3,2.95),(-2.7,4.7,2.95),(2.7,4.7,2.95),(-2.5,3,4.9),(2.5,3,4.9)];v=[b.verts.new(p) for p in P];[b.faces.new([v[i] for i in f]) for f in((0,1,5,4),(2,4,5,3),(0,4,2),(1,3,5))];b.to_mesh(me);o=bpy.data.objects.new('r',me);bpy.context.collection.objects.link(o);o.data.materials.append(RF);o.modifiers.new('b','BEVEL').width=.06
        box(1.3,2.8,4.6,.5,.5,1.4,mat('#4a3a3e',.8),bev=.03);box(-.2,1.46,.95,.95,.08,1.9,WOOD('#5d3a2a','#3d2418'),bev=.03);ball(.13,1.4,.95,.05,mat('#c9963c',.3,metal=.9));box(-.2,1.1,.06,1.6,.8,.12,TR,bev=.03)
        for x,z,e in((-1.55,1.25,0),(1.35,1.25,1),(-1.3,2.5,0),(1.0,2.55,0)):box(x,1.47,z,.72,.06,.8,mat('#ffb658' if e else '#0f1626',.3,emit=5 if e else 0),bev=.02);box(x,1.42,z,.05,.05,.8,TR);box(x,1.42,z,.72,.05,.05,TR)
        IT_=mat('#0b0d14',.9);ball(1.42,1.44,1.3,.12,IT_,s=(.9,.2,1.2));[ball(1.42+s*.15,1.44,1.36,.09,IT_,s=(.9,.2,1.3)) for s in(-1,1)];box(1.42,1.44,1.0,.14,.03,.4,IT_)
        R_=random.Random(3)
        for x,y,s in((-4.3,2,1.4),(4.4,2.6,1.6),(-6.4,4.5,1.8),(6.6,5,1.9),(-3.4,6,2),(3.2,7,2.2)):
            cyl(x,y,1.1*s,.1*s,2.2*s,mat('#1c1a22',.9));[tube([(x,y,(1.2+k*.25)*s),(x+d*.35*s,y,(1.6+k*.25)*s),(x+d*.6*s,y-.1,(1.75+k*.3)*s),(x+d*.75*s,y-.1,(2.1+k*.3)*s)],.045*s,mat('#1c1a22',.9),taper=[1.3,1,.7,.3]) for k,d in((0,-1),(1,1),(2,-1),(3,1))]
        ball(-4.6,16,9.2,1.3,mat('#fff3d0',.5,emit=3.2));light('SUN',(-4,8,9),(0,0,0),1.5,'#8fb0ff',.02) if 0 else None;l=bpy.data.lights.new('s','SUN');l.energy=1.3;l.color=lin('#8fb0ff');o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(.9,-.5,.3);light('POINT',(1.4,.7,1.2),(0,0,0),60,'#ffb050',.2);fog((0,2,1),(30,20,2.4),.05,'#a8bce8');cam((0,-7.6,1.3),(0,1,2.15),36,focus=(0,1.5,1.5),f=4);return out(n)
    if n=='radio':
        begin(False,.5);world('#1c3060',.2);box(0,3,2,12,.2,6,DW);box(0,0,.45,9,2.6,.14,WOOD('#7a4a2e','#55301c'),bev=.04);RB=WOOD('#a5613a','#7a4022');box(0,.2,1.2,2.5,.9,1.35,RB,bev=.3);box(-.45,-.27,1.25,1.2,.06,.85,mat('#d9c08c',.9,bump=.8,bscale=120,kind='vor'),bev=.1);[box(-.45,-.31,.95+i*.15,1.2,.03,.03,RB,bev=.01) for i in range(5)];cyl(.62,-.28,1.45,.33,.06,mat('#ffdf9a',.3,emit=1.6),rot=(1.57,0,0),bev=.02);torus(.62,-.3,1.45,.34,.035,mat('#c9963c',.25,metal=.9),rot=(1.57,0,0));rod((.62,-.33,1.45),(.78,-.33,1.68),.014,mat('#c4313c',.4));[cyl(.62+d,-.3,.92,.09,.12,mat('#efe3cc',.3,0,.5),rot=(1.57,0,0),bev=.03) for d in(-.2,.2)];rod((.9,.3,1.85),(1.9,.3,3.3),.016,mat('#c9d2df',.2,metal=.9));ball(1.9,.3,3.3,.035,mat('#c9d2df',.2,metal=.9))
        light('POINT',(-1.9,-1.1,1.0),(0,0,0),30,'#ff9a3c',.15);light('POINT',(2.0,-1.1,1.0),(0,0,0),22,'#ff9a3c',.15);light('AREA',(-3,-1,4),(0,0,1),60,'#5f86e0',2);light('AREA',(2,2.2,3.4),(0,0,1.4),60,'#7aa4ff',1.6);cam((0,-5.4,1.75),(0,0,1.3),42,focus=(0,-.3,1.2),f=2.4);return out(n)
    if n=='stairs':
        begin(False,.55);world('#1c3060',.22);box(0,4.6,3,12,.2,8,DW);box(0,0,-.1,12,12,.2,WOOD())
        for i in range(12):box(.4,1.0+i*.3,.12+i*.24,2.6,.34,.26+.0*i,WOOD('#7a4a2e','#55301c'),bev=.03);box(.4,1.0+i*.3,.255+i*.24,1.5,.35,.02,mat('#7a2f3c',.95,bump=.5,bscale=60),bev=.005)
        for s in(-1,1):
            [cyl(.4+s*1.35,1.0+i*.3,.65+i*.24,.035,.8,TR) for i in range(12)];rod((.4+s*1.35,.8,.98),(.4+s*1.35,4.5,3.95),.06,WOOD('#8a5636','#5f3420'));cyl(.4+s*1.35,.75,.6,.09,1.2,WOOD('#8a5636','#5f3420'),bev=.03);ball(.4+s*1.35,.75,1.25,.13,WOOD('#8a5636','#5f3420'))
        IT(.45,3.75,.2);bpy.context.view_layer.update()
        for o in list(bpy.data.objects):
            if o.type in('MESH','CURVE') and abs(o.location.y-3.75)<.9 and o.location.z<3 and o.location.z>=0 and abs(o.location.x-.45)<1.2 and not o.name.startswith('Cube'):pass
        light('AREA',(.45,4.3,5.6),(.45,3,2.6),210,'#7aa4ff',1.2);light('POINT',(-1.6,-1.4,.9),(0,0,0),45,'#ff9a3c',.2);light('POINT',(1.9,-1.2,.8),(0,0,0),28,'#ff9a3c',.2);fog((0,2.5,2.5),(10,7,5.4),.04,'#b8c8e8');cam((-.6,-5.2,1.25),(.3,2,1.95),36,focus=(.3,2,1.6),f=4);return out(n)
    if n=='phone':
        begin(False,.55);world('#1c3060',.22);box(0,.6,2,12,.2,8,DW);box(0,.48,.2,12,.1,1.4,TR,bev=.03);BK=mat('#8f2f38',.25,0,.8);box(0,.3,1.7,.95,.35,1.35,BK,bev=.16);cyl(0,.1,1.5,.34,.08,mat('#f2e6cf',.25,0,.7),rot=(1.57,0,0),bev=.03);[cyl(.22*math.cos(t*.628),.05,1.5+.22*math.sin(t*.628),.045,.04,mat('#1a1418',.4),rot=(1.57,0,0)) for t in range(10)];cyl(0,.04,1.5,.1,.04,BK,rot=(1.57,0,0))
        tube([(-.72,-.02,2.52),(-.3,-.08,2.64),(.3,-.08,2.62),(.72,-.02,2.44)],.09,BK);[ball(s*.72,-.04,2.38+(.08 if s<0 else 0),.18,BK,s=(1,.9,.8)) for s in(-1,1)];[rod((s*.2,.2,2.3),(s*.2,.05,2.52),.05,BK) for s in(-1,1)]
        P=[(-.45,.1,1.05)];[P.append((-.45+.12*math.sin(i*1.57)+i*.012,-.05+.1*math.cos(i*1.57),1.05-i*.045)) for i in range(1,21)];tube(P,.022,BK);[tube([(s*(.95+k*.22),-.1,2.3),(s*(1.05+k*.24),-.1,2.5),(s*(1.05+k*.24),-.1,2.7),(s*(.95+k*.22),-.1,2.9)],.03,mat('#ffd27a',.4,emit=1.6),taper=[.4,1,1,.4]) for s in(-1,1) for k in range(2)]
        box(1.9,.46,2.5,.7,.06,.9,mat('#a87a3c',.35,0,.5),bev=.03);box(1.9,.42,2.5,.54,.04,.74,mat('#232a36',.5),bev=.01);light('POINT',(-1.6,-1.6,1.1),(0,0,0),60,'#ff9a3c',.2);light('AREA',(2.5,-2.5,4),(0,0,1.8),70,'#6f94e8',1.5);light('SPOT',(0,-2.5,4.6),(0,.2,1.8),160,'#cfdcff',.3,spot=.5);cam((.25,-4.4,1.8),(.1,0,1.85),40,focus=(0,0,1.8),f=3);return out(n)
    if n=='shut':
        begin(False,.55);world('#1c3060',.22);box(0,.6,2,12,.2,8,DW);DR=WOOD('#7d4a30','#54301c',1.4);box(0,.45,1.6,1.7,.14,3.2,DR,bev=.04);[box(x,.35,z,.58,.06,h,WOOD('#8f5a3a','#663a22',1.4),bev=.04) for x in(-.38,.38) for z,h in((.85,1.1),(2.3,1.3))];[box(s*.98,.42,1.65,.22,.3,3.4,TR,bev=.04) for s in(-1,1)];box(0,.42,3.4,2.3,.3,.24,TR,bev=.04);ball(.66,.22,1.5,.09,mat('#c9963c',.25,metal=.9));[box(.72,.3,z,.3,.12,.12,mat('#8d99ad',.3,metal=.9),bev=.02) for z in(1.85,2.9)];tube([(.6,.2,2.2),(.3,.15,2.0),(.0,.15,2.02),(-.75,.25,2.25)],.03,mat('#8d99ad',.3,metal=.9));box(0,.2,-.02,1.9,1.2,.06,mat('#5a3a44',.95,bump=.6,bscale=50),bev=.01);box(0,-2,-.1,12,6,.1,WOOD())
        for i in range(5):tube([(-.5+i*.06,.3,2.9-i*.03),(-.45+i*.06,.27,2.6),(-.42+i*.06,.27,2.3),(-.35+i*.07,.3,2.05)],.012,mat('#2a160e',.9),taper=[.4,1,1,.3])
        light('POINT',(-1.7,-1.8,.9),(0,0,0),60,'#ff9a3c',.2);light('POINT',(1.6,-2,.7),(0,0,0),34,'#ff9a3c',.2);light('AREA',(0,-1,4.6),(0,.3,1.5),60,'#6f94e8',1.5);light('AREA',(0,.35,-.0),(0,-2,0),30,'#8fb8ff',1.2);cam((0,-5.4,1.5),(0,0,1.75),38,focus=(0,.3,1.7),f=3.4);return out(n)
    if n in('porch_b','porch_f'):
        begin(a,.55);world('#16244a',.5)
        if not a:
            box(0,0,-.1,40,40,.2,mat('#2a3a52',.95,bump=.5,bscale=8));R_=random.Random(6);ball(3.6,18,6.4,1.1,mat('#fff3d0',.5,emit=3.2))
            for i in range(14):x=-8+i*1.25+R_.uniform(-.4,.4);y=R_.uniform(4,10);s=R_.uniform(1.4,2.2);lathe([(.0,2.4),(.25,1.8),(.18,1.75),(.5,1.1),(.38,1.05),(.75,.3),(.1,.28),(0,.0)][::-1],mat('#1d3340',.9,bump=.4,bscale=12),loc=(x,y,0),s=(s,s,s))
            light('AREA',(-3,5,5),(0,0,1),120,'#8fb0ff',2);fog((0,5,1.5),(30,14,3.4),.05,'#a8bce8')
        else:
            [box(s*2.62,-1.2,2,1.7,.3,6,TR,bev=.05) for s in(-1,1)];box(0,-1.2,3.1,8,.3,1.1,TR,bev=.05);box(0,-1.1,.02,8,.9,.16,WOOD(),bev=.03);light('POINT',(-1.5,-3,1.3),(0,0,0),60,'#ff9a3c',.2);light('POINT',(1.5,-3,1.3),(0,0,0),60,'#ff9a3c',.2)
        cam((0,-6.4,1.55),(0,0,1.5),44,focus=(0,0,1.3),f=2.4 if not a else 22);return out(n)
    if n=='back':
        begin(False,.55);world('#1c3060',.25);box(0,2,2,14,.2,8,DW);box(0,0,-.1,14,8,.2,WOOD());DR=WOOD('#6d5a3a','#4a3c24',1.4);box(0,1.85,1.7,1.9,.14,3.4,DR,bev=.04);[box(x,1.76,2.35,.68,.05,1.3,mat('#8fb4ff',.3,emit=1.5),bev=.03) for x in(-.4,.4)];[box(s*1.08,1.8,1.75,.2,.3,3.6,TR,bev=.04) for s in(-1,1)];box(0,1.8,3.6,2.4,.3,.22,TR,bev=.04);ball(.75,1.68,1.5,.08,mat('#c9963c',.25,metal=.9))
        for x,c in((-3.0,'#5a4a7a'),(-2.4,'#7a4a3a'),(2.5,'#3a6a5a'),(3.1,'#7a6a3a')):rod((x,1.9,2.9),(x,1.65,2.9),.03,mat('#c9963c',.3,metal=.9));lathe([(0,0),(.16,-.05),(.3,-.5),(.34,-1.5),(.0,-1.5)],mat(c,.9,0,0,.7),loc=(x,1.65,2.9),s=(1,.4,1))
        light('AREA',(0,1.5,2.4),(0,-3,1),60,'#8fb4ff',1.4);light('POINT',(-2.4,-1.6,1.0),(0,0,0),60,'#ff9a3c',.2);light('POINT',(2.4,-1.6,1.0),(0,0,0),60,'#ff9a3c',.2);light('AREA',(0,-3,5),(0,0,1),30,'#6f94e8',2);cam((0,-7.4,1.8),(0,0,1.7),42,focus=(0,1,1.5),f=3);return out(n)
    if n=='free':
        begin(False,.25);world('#ffb98a',.9);box(0,6,-.1,60,40,.2,mat('#8fb35a',.95,0,0,.6,bump=.6,bscale=14));R_=random.Random(4);ball(0,30,3.6,3.2,mat('#fff0c0',.5,emit=4));[ball(-20+i*5,24+R_.uniform(-2,2),-1.5,4.6,mat('#7f9a6a',.9),s=(1.3,.5,.75)) for i in range(9)]
        box(5.6,11,1.3,3,2,2.6,mat('#6a6270',.9),bev=.04);lathe([(2.4,0),(0,1.8)],mat('#4a4450',.8),loc=(5.6,11,2.6));[box(5.1+i*1.0,9.96,1.4,.5,.05,.6,mat('#1a1620',.5)) for i in range(2)]
        for x,y,s in((-5.2,6,1.2),(-7,9,1.5),(8.4,8,1.3),(-3.6,10,1.2)):cyl(x,y,.5*s,.12*s,1.2*s,mat('#7a4f34',.8));[ball(x+R_.uniform(-.4,.4)*s,y+R_.uniform(-.3,.3)*s,1.5*s+R_.uniform(-.2,.5)*s,.55*s,mat('#6fa04a',.85,.1,0,.7,bump=.6,bscale=14)) for _ in range(6)]
        [[lathe([(0,0),(.02,.14),(0,.26)],mat('#a9c86a',.8),loc=(R_.uniform(-5,5),R_.uniform(-2.6,2),0),s=(1,.3,1))] for _ in range(70)];l=bpy.data.lights.new('s','SUN');l.energy=3;l.angle=.05;l.color=lin('#ffd09a');o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(1.15,.2,2.9);light('AREA',(-3,-5,4),(0,0,1),260,'#ffd9c0',3);fog((0,12,1),(50,26,3),.007,'#ffe0c0');cam((0,-7.4,1.7),(0,0,1.75),42,focus=(0,0,1.3),f=3);return out(n)
L=['room_b','room_f','it_plain','it_open','it_hat','it_sock','it_wig','candle_on','candle_off','scare1','scare2','out','radio','stairs','phone','shut','porch_b','porch_f','back','free']
for n in (L if N==['all'] else N):
    from PIL import Image
    f=OUT+n+'.png'
    if os.path.exists(f) and Image.open(f).size==(W,Hh) and '--force' not in sys.argv:continue
    try:do(n)
    except Exception as e:import traceback;traceback.print_exc()
print('ALL')
