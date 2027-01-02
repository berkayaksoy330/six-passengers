"""plates.py NAME|all W H SPP -> court/NAME.png"""
import sys,os;sys.path.insert(0,'/home/claude/studio');import kit2;from looks import *
N=sys.argv[1].split(',');W,Hh,SP=[int(x) for x in sys.argv[2:5]];OUT='/home/claude/studio/heist/';os.makedirs(OUT,exist_ok=True)
def begin(alpha=False,exp=.35):
    kit2.MC.clear();kit2.RIGS.clear();s=reset(W,Hh,SP,exp=exp);s.cycles.adaptive_threshold=.05;s.render.film_transparent=alpha;s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';world('#6d5a66',.35);return s

def out(n):render(OUT+n+'.png');print('P',n,flush=True)
WOOD=lambda c='#a55c34',d='#7e4122',k=2.5:mat(c,.35,0,.5,col2=d,cs=k)
CASH=lambda:mat('#6fbf73',.7,0,0,.3,bump=.15,bscale=40)
def bundle(x,y,z,r=0,s=1,tilt=0):box(x,y,z,.42*s,.2*s,.11*s,CASH(),rot=(tilt,0,r),bev=.02);box(x,y,z,.1*s,.21*s,.118*s,mat('#fbf3df',.6),rot=(tilt,0,r),bev=.01)
def prism(P,F,m,b=.04):
    import bmesh;me=bpy.data.meshes.new('p');q=bmesh.new();v=[q.verts.new(p) for p in P];[q.faces.new([v[i] for i in f]) for f in F];bmesh.ops.recalc_face_normals(q,faces=q.faces);q.to_mesh(me);o=bpy.data.objects.new('p',me);bpy.context.collection.objects.link(o);o.data.materials.append(m);d=o.modifiers.new('b','BEVEL');d.width=b;d.segments=3;return o
def key(x=0,p=300,c1='#ffd2a0',c2='#ff9a6a',c3='#8fd0ff'):
    light('AREA',(x-2.6,-3.8,4.2),(x,0,1.4),p,c1,1.6);light('AREA',(x+3.6,-2,3),(x,0,1.4),p*.42,c2,1.4);light('AREA',(x,2,4.4),(x,0,1.6),p*.35,c3,2)
def eye(x,y,z,r=.07):ball(x,y,z,r,mat('#ffffff',.1,0,1));ball(x*1.0,y-r*.72,z,r*.5,mat('#0b0809',.1,0,1))
def std(z=1.38,f=2.4,a=False):cam((0,-7.4,1.9),(0,0,z),42,focus=(0,0,1.3),f=f if not a else 22)
def do(n):
    a=n.endswith('_f')
    if n in('van_b','van_f'):
        begin(a,.35)
        if not a:
            V=mat('#3f6f8f',.5,0,.4);V2=mat('#335b77',.5,0,.4);box(0,2.0,1.9,9,.2,5,V,bev=.02);box(0,0,-.1,9,5,.2,mat('#2b2f3a',.7,bump=.4,bscale=40));box(0,1,4.0,9,4,.2,V2)
            for x in(-3.6,-2.3,2.3,3.6):box(x,1.86,1.9,.16,.1,4.2,V2,bev=.04)
            PB=mat('#c99a5c',.8,bump=.1);box(-2.95,1.84,2.1,1.1,.06,1.3,PB,bev=.02);box(2.95,1.84,2.1,1.1,.06,1.3,PB,bev=.02);MT=mat('#b9c2cf',.25,metal=.9);RD=mat('#d8433a',.4,0,.5)
            rod((-3.2,1.76,1.75),(-3.2,1.76,2.45),.04,RD);torus(-3.2,1.76,2.52,.08,.03,MT,rot=(1.57,0,0));rod((-2.85,1.76,1.8),(-2.85,1.76,2.4),.035,WOOD());box(-2.85,1.74,2.45,.3,.1,.13,MT,bev=.03);torus(2.75,1.76,2.2,.24,.045,mat('#e0a92e',.7,bump=.5,bscale=60),rot=(1.57,0,0));rod((3.2,1.76,1.7),(3.2,1.76,2.5),.03,MT);box(3.2,1.74,2.55,.16,.06,.22,RD,bev=.03)
            BK=mat('#1d1f2a',.3,0,.5);box(0,1.25,2.78,2.5,.7,1.62,BK,bev=.14);box(0,.89,2.8,2.14,.04,1.28,mat('#ffb9a0',.5,emit=.75),bev=.05);[rod((s*.5,1.25,3.5),(s*.9,1.25,4.2),.04,MT) for s in(-1,1)];[ball(1.06,.9,2.18+i*.0,.04,mat(c,.3,emit=1),seg=16) for i,c in ((0,'#5fe07a'),)]
            light('AREA',(0,.6,2.7),(0,-3,1),60,'#ff9a86',1.5);key(0,230,'#ffd2a0','#7fb0ff','#ff9ae0')
        else:
            key(0,230,'#ffd2a0','#7fb0ff','#ff9ae0');box(0,-1.15,.28,5.4,.9,.56,mat('#2c3140',.6,0,.2),bev=.07);box(0,-1.15,.6,5.7,1.05,.1,mat('#3a4156',.5,0,.3),bev=.04);box(-.3,-1.3,.665,1.5,.72,.014,mat('#f4ead0',.9),rot=(0,0,.06),bev=.004)
            tube([(-.85,-1.4,.68),(-.5,-1.2,.68),(-.2,-1.45,.68),(.1,-1.2,.68)],.014,mat('#d8433a',.6));[rod((.18+s*.07,-1.2-.07,.685),(.18-s*.07,-1.2+.07,.685),.014,mat('#d8433a',.6)) for s in(-1,1)]
            for i,x in enumerate((1.1,1.38,1.68)):box(x,-1.25+.05*(i%2),.7,.3,.28,.07,mat('#f2dcae',.8,.1),rot=(0,0,.2*i),bev=.03);box(x,-1.25+.05*(i%2),.755,.31,.29,.03,mat(('#7fb33c','#f0c23a','#e2604a')[i],.5),rot=(0,0,.2*i+.1),bev=.01);box(x,-1.25+.05*(i%2),.8,.3,.28,.06,mat('#f2dcae',.8,.1),rot=(0,0,.2*i),bev=.03)
            cyl(-1.75,-1.3,.76,.08,.5,mat('#e0a92e',.35,0,.5),rot=(1.57,0,1.2),bev=.02);cyl(-1.5,-1.39,.76,.12,.12,mat('#e0a92e',.35,0,.5),rot=(1.57,0,1.2),bev=.02)
        std(1.75,a=a);return out(n)
    if n in('bank_b','bank_f'):
        begin(a,.3);CR=mat('#f1e2c0',.35,.05,.4);MB=mat('#d9b98a',.25,0,.6,col2='#c49f6c',cs=.8);GO=mat('#f0b93a',.25,metal=.9);RW=WOOD('#8f5a30','#6b3f1f')
        if not a:
            box(0,3,2.4,14,.2,6,mat('#3e6b6a',.85,bump=.1,bscale=40));box(0,0,-.1,14,8,.2,MB);box(0,2.85,2.95,4.6,.3,.62,RW,bev=.06);text('FIRST BANK OF MONEY',(0,2.6,2.95),.265,GO,ex=.02)
            for x in(-3.4,-1.75,1.75,3.4):cyl(x,2.3,1.75,.25,3.3,CR);torus(x,2.3,.2,.28,.1,CR);box(x,2.3,3.4,.72,.72,.2,CR,bev=.05);torus(x,2.3,3.24,.27,.06,GO)
            torus(0,2.7,1.4,.95,.14,mat('#8d99ad',.3,metal=.9),rot=(1.57,0,0));cyl(0,2.75,1.5,.92,.16,mat('#a9b5cb',.3,metal=.85),rot=(1.57,0,0));[rod((0,2.6,1.5),(.5*math.cos(t),2.6,1.5+.5*math.sin(t)),.045,GO) for t in(.5,2.6,4.7)];ball(0,2.58,1.5,.13,GO);[ball(.8*math.cos(i*.524),2.66,1.5+.8*math.sin(i*.524),.045,mat('#5c6880',.3,metal=.9),seg=16) for i in range(12)]
            for x in(-2.58,2.58):box(x,2.86,2.0,.9,.06,1.7,mat('#0f1a3a',.4,emit=.25),bev=.03);ball(x+.15,2.8,2.35,.12,mat('#fff1c0',.5,emit=2.5));box(x,2.8,2.0,.05,.04,1.7,RW);box(x,2.8,2.0,.9,.04,.05,RW)
            lathe([(0,0),(.25,0),(.2,.4),(.24,.45),(0,.45)],mat('#c96a3c',.6),loc=(-3.9,1.1,0));[setattr(lathe([(0,0),(.12,.3),(.1,.7),(0,1.1)],mat('#3f9a52',.5,.2,.2),loc=(-3.9,1.1,.4),s=(1,.2,1)),'rotation_euler',(.5*math.cos(k*.9),.5*math.sin(k*.9),k*.9)) for k in range(7)]
        else:
            box(2.0,-.7,.55,3.4,.8,1.1,RW,bev=.05);box(2.0,-.75,1.14,3.6,1.0,.12,MB,bev=.04);[box(.75+i*.84,-1.13,.55,.66,.05,.8,WOOD('#a86e3c','#85532a'),bev=.03) for i in range(4)]
            cyl(1.1,-.9,1.33,.12,.26,mat('#fbfaf4',.2,0,.8),bev=.02);torus(1.24,-.9,1.33,.07,.022,mat('#fbfaf4',.2,0,.8),rot=(1.57,0,0));[torus(3.05+d,-.9+e,1.27+k*.09,.11,.055,mat(c,.3,.1,.4)) for d,e,k,c in((0,0,0,'#ff8ac0'),(.25,.05,0,'#7a4a2a'),(.12,-.02,1,'#ffcf5a'))];cyl(2.9,-.9,1.215,.0,.0,GO);box(3.15,-.9,1.22,.7,.5,.03,mat('#f7efe0',.7),bev=.01)
        key(-.3,300,'#ffe0b0','#ff9a6a','#8fd0ff');light('SPOT',(1.8,-2.4,5),(1.8,0,1.3),300,'#fff0d0',.3,spot=.6);std(1.55,a=a);return out(n)
    if n in('vent_b','vent_f'):
        begin(a,.3);ME=mat('#7e8798',.35,metal=.85);RW=WOOD('#8f5a30','#6b3f1f')
        if not a:
            box(0,2,1.2,14,.2,6,mat('#3e6b6a',.85,bump=.1,bscale=40));box(0,0,-.1,14,8,.2,mat('#d9b98a',.25,0,.6,col2='#c49f6c',cs=.8));box(0,1.85,.4,14,.1,.9,RW,bev=.03)
            box(0,1.0,3.28,8.6,1.6,1.34,mat('#15171f',.6,metal=.4),bev=.02);[box(-4+i*.8,.25,3.28,.05,.1,1.2,mat('#2a2e3a',.5,metal=.6)) for i in range(11)];box(3.9,.2,3.28,.5,.06,1.0,mat('#7ff0a0',.4,emit=1.2),bev=.04)
            for x in(-3,3):cyl(x,1.6,1.0,.2,3.2,mat('#f1e2c0',.35,.05,.4));
            box(-1.9,1.8,1.55,.8,.06,1.0,mat('#e8b04a',.5),bev=.03);box(-1.9,1.75,1.55,.64,.04,.84,mat('#3b8fb0',.5),bev=.01);box(2.0,1.8,1.5,.7,.06,.7,mat('#fbf3df',.5),bev=.03);text('DAYS SINCE\nLAST ROBBERY\n0',(2.0,1.74,1.56),.105,mat('#c4313c',.5),ex=.005)
        else:
            for z in(2.6,3.98):box(0,.1,z,8.9,.4,.15,ME,bev=.04);[cyl(-4.2+i*.6,-.12,z,.035,.04,mat('#4a5160',.4,metal=.8),rot=(1.57,0,0)) for i in range(15)]
            for x in(-1.9,1.9):rod((x,.3,4.0),(x,.3,4.8),.05,ME);box(x,-.05,3.29,.07,.1,1.3,ME,bev=.02)
        light('AREA',(0,-2.2,4.2),(0,.8,3.3),90,'#a8c8ff',3);key(0,260,'#ffe0b0','#ff9a6a','#8fd0ff');cam((0,-8.4,2.2),(0,0,2.1),40,focus=(0,0,2),f=5 if not a else 22);return out(n)
    if n in('vault_b','dial'):
        begin(n=='dial',.3);ME=mat('#8d99ad',.3,metal=.9);GO=mat('#f0b93a',.2,metal=.95)
        if n=='dial':
            for t in(.52,2.62,4.71):rod((0,0,0),(.8*math.cos(t),0,.8*math.sin(t)),.07,GO);ball(.8*math.cos(t),0,.8*math.sin(t),.12,GO)
            torus(0,0,0,.52,.055,GO,rot=(1.57,0,0));cyl(0,0,0,.24,.2,GO,rot=(1.57,0,0),bev=.05);ball(0,-.1,0,.13,mat('#e8402f',.2,.2,.9));light('AREA',(-2,-3,2.4),(0,0,0),170,'#ffe0b8',1.4);light('AREA',(2.4,-2,-1),(0,0,0),60,'#8fb8ff',1.4);world('#8a7d8c',.6);cam((0,-7,0),(0,0,0),100,focus=(0,0,0),f=22);return out(n)
        box(0,2,2.2,14,.2,6,mat('#3c4a63',.6,metal=.3,bump=.15,bscale=12));[box(0,1.88,z,14,.05,.07,mat('#2c384e',.6,metal=.3)) for z in(.9,2.3,3.7)];box(0,0,-.1,14,8,.2,mat('#2e3648',.25,0,.5));X=1.25
        cyl(X,1.75,1.75,1.72,.4,mat('#5c6880',.35,metal=.9),rot=(1.57,0,0),bev=.06);cyl(X,1.5,1.75,1.5,.35,mat('#a9b5cb',.28,metal=.9),rot=(1.57,0,0),bev=.08);cyl(X,1.3,1.75,1.0,.2,mat('#8d99ad',.3,metal=.9),rot=(1.57,0,0),bev=.05);torus(X,1.3,1.75,1.25,.05,GO,rot=(1.57,0,0));[cyl(X+1.36*math.cos(i*.524),1.3,1.75+1.36*math.sin(i*.524),.07,.1,mat('#5c6880',.3,metal=.9),rot=(1.57,0,0),bev=.02) for i in range(12)]
        [cyl(X-1.75,1.5,z,.16,.5,ME,bev=.04) for z in(.9,2.6)];box(-2.6,1.84,3.05,1.5,.06,.5,mat('#ffcf5a',.5),bev=.03);text('PLEASE DO NOT',(-2.6,1.79,3.05),.16,mat('#2a1a10',.5),ex=.004);light('SPOT',(X-.6,-3,5),(X,1.3,1.8),520,'#fff0d0',.3,spot=.6);key(-1.2,240);std(1.45);return out(n)
    if n in('loot_b','loot_f'):
        begin(a,.35);GO=mat('#ffc53a',.18,metal=.95);R_=random.Random(5)
        def pile(x0,x1,y0,y1,hh,k):
            for i in range(k):x=R_.uniform(x0,x1);y=R_.uniform(y0,y1);bundle(x,y,.06+R_.random()*hh*(1-abs((x-(x0+x1)/2)/(x1-x0))*1.5),R_.uniform(-1.4,1.4),1.15,R_.uniform(-.3,.3))
        if not a:
            box(0,3,2.2,14,.2,6,mat('#3c4a63',.5,metal=.5));box(0,0,-.1,14,8,.2,mat('#2e3648',.2,0,.6));
            for r in range(5):
                for i in range(9-r):prism([(x+(-3.2+i*.8+r*.4),y+2,z+r*.3) for x,y,z in((-.36,-.2,0),(.36,-.2,0),(.36,.2,0),(-.36,.2,0),(-.28,-.13,.26),(.28,-.13,.26),(.28,.13,.26),(-.28,.13,.26))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],GO,.03)
            [box(s*3.6,1.6,1.6,1.5,.9,3.2,mat('#5c6880',.35,metal=.8),bev=.04) for s in(-1,1)];[[box(s*3.6,1.12,.35+z*.52,1.3,.05,.44,mat('#8d99ad',.3,metal=.85),bev=.03) for z in range(6)] for s in(-1,1)];pile(-2.6,2.6,.6,1.5,1.0,60)
        else:pile(-3.6,3.6,-1.5,-.6,.95,120);[cyl(R_.uniform(-3.4,3.4),R_.uniform(-1.7,-1.0),.75+R_.random()*.1,.11,.035,GO,rot=(R_.uniform(-.5,.5),R_.uniform(-.5,.5),0),bev=.01) for _ in range(26)]
        light('AREA',(0,.6,.9),(0,-1,2),70,'#ffc860',2);key(0,300,'#ffd890','#ffb050','#8fd0ff');std(1.6,a=a);return out(n)
    if n in('house_b','house_f'):
        begin(a,.33)
        if not a:
            box(0,2.4,2.4,14,.2,6,mat('#e58a72',.9,bump=.06,bscale=40));box(0,0,-.1,14,8,.2,WOOD('#9a5a36','#74401f',1.5));FL=mat('#f7d9c0',.8);FC=mat('#ffcf5a',.7)
            for i in range(15):
                for j in range(5):x=-4.9+i*.7+(j%2)*.35;z=.9+j*.72;[ball(x+.09*math.cos(t),2.29,z+.09*math.sin(t),.065,FL,s=(1,.25,1),seg=14) for t in(0,1.257,2.513,3.77,5.03)];ball(x,2.27,z,.045,FC,s=(1,.4,1),seg=12)
            SF=mat('#5d8f6a',.95,0,0,.9,bump=.45,bscale=90,kind='vor');SF2=mat('#6ba37a',.95,0,0,.9,bump=.45,bscale=90,kind='vor');box(0,1.2,1.1,7.6,.75,1.5,SF,bev=.3);box(0,.5,.45,7.6,1.5,.75,SF,bev=.2);[box(-2.5+i*2.5,.4,.9,2.44,1.3,.28,SF2,bev=.12) for i in range(3)];[box(s*3.75,.5,.85,.62,1.6,1.15,SF,bev=.27) for s in(-1,1)]
            [ (cyl(x,.86,1.87,.34,.02,mat('#fffaf0',.9,0,0,.5),s=(1,.7,1)) if 0 else box(x,.86,1.72,.6,.02,.4,mat('#fffaf0',.9,bump=.6,bscale=50,kind='vor'),rot=(.1,0,0),bev=.02)) for x in(-2.5,0,2.5)]
            for x,z,w,h,c in((-2.3,3.3,.8,.95,'#7fb0d8'),(2.9,3.35,1.0,.75,'#f0c23a'),(1.75,3.45,.55,.65,'#d86a8a')):box(x,2.26,z,w,.08,h,mat('#c9963c',.3,metal=.6),bev=.04);box(x,2.21,z,w-.18,.04,h-.18,mat(c,.6),bev=.01)
            cyl(-4.5,1.6,1.3,.05,2.6,mat('#c9963c',.3,metal=.8));lathe([(.28,.0),(.36,-.3),(.52,-.65)],mat('#ffe3b0',.6,.4,emit=2),loc=(-4.5,1.6,3.1));light('POINT',(-4.5,1.2,2.7),(0,0,0),120,'#ffc070',.25);box(.15,2.26,3.35,1.3,.1,1.1,mat('#8a4a2e',.35,0,.4),bev=.05);box(.15,2.2,3.35,1.06,.04,.86,mat('#f5c9a0',.7),bev=.01)
        else:
            box(0,-1.3,.52,4.4,1.1,.12,WOOD(),bev=.06);[cyl(s*1.9,-1.3+t*.35,.24,.06,.5,WOOD('#7d3f24','#5a2a18')) for s in(-1,1) for t in(-1,1)];R_=random.Random(8)
            for i in range(26):bundle(R_.uniform(-.9,.9),-1.35+R_.uniform(-.28,.28),.64+.11*(i//9),R_.uniform(-.5,.5),1.05)
            lathe([(0,0),(.14,.02),(.2,.14),(.16,.27),(.06,.3),(0,.34)],mat('#f4b8c8',.15,0,.9),loc=(1.5,-1.3,.58));tube([(1.66,-1.3,.68),(1.8,-1.3,.74),(1.86,-1.3,.86)],.03,mat('#f4b8c8',.15,0,.9));[torus(-1.55+i*.02,-1.3,.62+i*.06,.1,.035,mat('#d99a52',.7,.1)) for i in range(4)]
        key(0,290);std(1.75,a=a);return out(n)
    if n in('tv_b','tv_f'):
        begin(a,.3)
        if not a:
            box(0,2.4,2,14,.2,7,mat('#1d3f86',.6));[box(-4.5+i*1.5,2.2,2,.5,.1,7,mat('#2a58b8' if i%2 else '#234a9c',.4,emit=.12),rot=(0,.35,0)) for i in range(8)];box(0,0,-.1,14,8,.2,mat('#16264f',.15,0,.7));torus(1.9,2.0,2.3,.85,.05,mat('#ffcf5a',.3,emit=.8),rot=(1.57,0,0));ball(1.9,2.0,2.3,.75,mat('#3aa0d8',.4,0,.5));[ball(1.9+x,1.42,2.3+z,.28,mat('#5fc06a',.6),s=(1.2,.3,.8)) for x,z in((-.2,.2),(.25,-.2))]
        else:box(0,-.9,.5,5.4,.9,1.0,mat('#c4313c',.35,0,.5),bev=.12);box(0,-.9,1.04,5.8,1.1,.12,mat('#f4f6fb',.2,0,.8),bev=.05);text('NEWS',(0,-1.37,.5),.52,mat('#ffffff',.4),ex=.02);[box(-1.1+i*.03,-.95,1.12+i*.01,.5,.36,.01,mat('#fbf6ea',.8),rot=(0,0,.06*i),bev=.002) for i in range(5)];cyl(1.3,-.9,1.22,.1,.24,mat('#3b7bff',.25,0,.7),bev=.02)
        key(0,300,'#ffffff','#8fb8ff','#ff9ab0');std(1.45,a=a);return out(n)
    if n in('laundry_b','laundry_f'):
        begin(a,.32);ENAM=mat('#d7e0e6',.25,0,.6);GL=mat('#16303c',.05,0,1);CH=mat('#b9c2cf',.2,metal=.95)
        if not a:
            box(0,2.6,2.4,14,.2,6,mat('#2f4a55',.85,bump=.1,bscale=40));box(0,0,-.1,14,8,.2,mat('#c9c2b0',.2,0,.7,col2='#7d8a86',cs=3))
            for r in range(2):
                for i in range(7):
                    x=-4.2+i*1.4;z=.68+r*1.36;box(x,2.05,z,1.3,1.0,1.3,ENAM,bev=.06);torus(x,1.5,z-.05,.4,.06,CH,rot=(1.57,0,0));cyl(x,1.52,z-.05,.38,.05,GL,rot=(1.57,0,0));box(x,1.53,z+.5,1.1,.03,.16,mat('#39505c',.4),bev=.01);[cyl(x+.3+k*.14,1.5,z+.5,.04,.04,mat(('#ff6a4a','#7fe07f')[k],.3,emit=1.2),rot=(1.57,0,0)) for k in(0,1)]
                    if (i*3+r)%4==1:[ball(x+math.cos(t)*.17,1.56,z-.05+math.sin(t)*.17,.15,mat(c,.9),s=(1,.3,.8)) for t,c in((.4,'#d8433a'),(2.4,'#e8d28a'),(4.3,'#5b7fd0'))]
            PK=mat('#ff5fa8',.3,emit=7);box(0,2.3,3.16,4.6,.1,.74,mat('#1a1420',.6),bev=.04);text('LAUNDROMAT',(0,2.16,3.16),.52,PK,ex=.02);[rod((s*2.15,2.18,2.9),(s*2.15,2.18,3.42),.02,mat('#5fe0ff',.3,emit=7)) for s in(-1,1)];light('AREA',(0,1.6,3.4),(0,-.6,1),120,'#ff6fb4',2.6)
        else:
            CT=mat('#5a4038',.4,0,.4);box(0,-.9,.5,6.6,.9,1.0,CT,bev=.05);box(0,-.95,1.05,6.9,1.15,.12,mat('#8fa6a0',.25,0,.7),bev=.05);[bundle(1.5+(i%3)*.16-.1*(i//3),-1.05+.04*(i%2),1.17+.11*(i//3),.2*(i%3)-.2,1.05) for i in range(8)]
            lathe([(.16,0),(.15,.05),(.1,.12),(0,.14)],mat('#f0b93a',.2,metal=.9),loc=(-.95,-1.15,1.11));ball(-.95,-1.15,1.27,.025,mat('#f0b93a',.2,metal=.9));SO=mat('#e7e2d5',.9,0,0,.9,bump=.8,bscale=70,kind='vor');tube([(-1.9,-1.1,1.16),(-1.65,-1.12,1.17),(-1.45,-1.2,1.17),(-1.42,-1.42,1.17)],.075,SO);box(2.5,-1.0,1.27,.5,.4,.32,mat('#2a2f3a',.4),bev=.05);box(2.5,-1.22,1.3,.36,.03,.14,mat('#7fe07f',.3,emit=.8),bev=.01)
        light('AREA',(-2.6,-3.8,4.2),(0,0,1.4),230,'#d9f4ff',1.6);light('AREA',(3.6,-2,3),(0,0,1.4),150,'#ff6fb4',1.4);light('AREA',(0,2,4.4),(0,0,1.6),110,'#7fb8ff',2);std(1.62,a=a);return out(n)
    if n in('motel_b','motel_f'):
        begin(a,.34);BC=mat('#6d3f5e',.95,0,0,.9,bump=.4,bscale=60,col2='#b06a3a',cs=6)
        if not a:
            box(0,2.4,2.4,14,.2,6,mat('#6f7a4e',.9,bump=.1,bscale=40,col2='#646f46',cs=5));box(0,0,-.1,14,8,.2,mat('#7a5444',.95,0,0,.5,bump=.4,bscale=60));box(0,2.2,1.35,7.4,.25,1.7,WOOD('#6b3f28','#4a2a1a'),bev=.1);box(0,1.0,.55,7.2,2.2,.7,BC,bev=.2)
            [box(x,1.85,1.15,1.6,.35,.75,mat('#e8e2d2',.9,0,0,.6),rot=(-.25,0,0),bev=.2) for x in(-2.4,-.7,.9,2.5)]
            box(2.95,2.26,3.0,1.9,.08,1.5,mat('#1a1018',.5),bev=.03);text('MOTEL',(2.95,2.2,3.0),.5,mat('#ff3d3d',.3,emit=8),ex=.01);[box(2.95,2.12,2.36+i*.16,1.84,.03,.045,mat('#cfc6b4',.7),rot=(.5,0,0)) for i in range(9)];light('AREA',(2.95,1.9,3),(0,-.6,1.2),90,'#ff4a4a',1.2)
            box(-2.4,2.26,3.15,1.4,.08,1.0,mat('#8a6a3a',.4,metal=.4),rot=(0,.07,0),bev=.03);box(-2.4,2.2,3.15,1.2,.04,.8,mat('#4f86a8',.7,col2='#8fc0a0',cs=1.5),rot=(0,.07,0))
            cyl(-4.3,1.7,1.1,.06,.9,mat('#c9963c',.3,metal=.8));lathe([(.24,.0),(.32,-.3),(.46,-.55)],mat('#ffdc9a',.6,.4,emit=2.2),loc=(-4.3,1.7,2.0));light('POINT',(-4.2,1.2,1.7),(0,0,0),110,'#ffc070',.25)
        else:
            box(0,-.9,.42,8.4,1.0,.85,BC,bev=.24);R_=random.Random(8);[bundle(R_.uniform(-1.5,1.5),-.95+R_.uniform(-.3,.25),.9+.1*(i//12),R_.uniform(-.7,.7),1.0) for i in range(34)];box(-2.5,-1.0,.92,.95,.95,.12,mat('#b98a56',.8),rot=(0,0,.25),bev=.02);cyl(-2.5,-1.0,1.0,.38,.05,mat('#e0a040',.6,.1),bev=.02);[cyl(-2.5+math.cos(t)*.2,-1.0+math.sin(t)*.2,1.03,.07,.02,mat('#b8352a',.5)) for t in(.5,2.2,4.1)];[cyl(2.3+i*.24,-1.0-.06*i,1.02,.075,.28,mat(c,.25,metal=.7),bev=.02) for i,c in enumerate(('#c9312f','#d9dde4'))]
        key(0,240,'#ffd9a8','#ff6a5a','#7fa0ff');std(1.72,a=a);return out(n)
    if n in('boat_b','boat_f'):
        begin(a,.2);world('#8fd8ff',1.0)
        if not a:
            box(0,6,-.35,60,24,.2,mat('#2aa8c8',.08,0,.6,bump=.5,bscale=3));[[ball(x+d*s,14,z+abs(d)*-.12,.9*s*(1.2-abs(d)*.5),mat('#ffffff',.9,emit=.35),s=(1.3,1,.75)) for d in(-.9,-.3,.3,.9)] for x,z,s in((-7,6,1),(5.5,7,1.2),(11,5.2,.8))];cyl(6.5,11,0,2.2,.8,mat('#f2dca0',.9));[tube([(6.5,11,.3),(6.7,11,1.4),(7.2,11,2.5)],.14,WOOD('#a5713c','#7e4f22'))];[setattr(lathe([(0,0),(.2,.5),(.1,1.2),(0,1.5)],mat('#3fae52',.5,.1),loc=(7.2,11,2.5),s=(1,.2,1)),'rotation_euler',(1.2*math.cos(k),1.35*math.sin(k),k)) for k in range(6)]
        else:
            W_=mat('#fbfaf4',.2,0,.8);prism([(-3.6,-1.3,.2),(3.3,-1.3,.2),(4.4,-1.3,1.15),(-3.9,-1.3,1.05),(-3.6,.6,.2),(3.3,.6,.2),(4.4,-.2,1.15),(-3.9,.6,1.05)],[(0,1,2,3),(4,7,6,5),(0,3,7,4),(1,5,6,2),(0,4,5,1)],W_,.08);box(.1,-1.36,.98,8.0,.06,.14,mat('#d8433a',.3,0,.6),rot=(0,-.012,0),bev=.03);text('THANK YOU DARLINGS',(-.1,-1.38,.6),.34,mat('#1d4f86',.4),ex=.01);[torus(x,-1.4,.62,.17,.05,mat('#f0b93a',.25,metal=.9),rot=(1.57,0,0)) for x in(-3.0,2.9)];[ball(-4.2+i*.55,-1.5,.12+.03*(i%2),.22,mat('#e8fbff',.3,emit=.25),s=(1.4,1,.5)) for i in range(16)]
        l=bpy.data.lights.new('s','SUN');l.energy=3.2;l.angle=.03;l.color=(1,.93,.8);o=bpy.data.objects.new('s',l);bpy.context.collection.objects.link(o);o.rotation_euler=(.75,-.35,.4);std(1.55,a=a);return out(n)
    if n.startswith('r_'):
        begin(True,.4);world('#7d78b0',.7);k=n[2:];B_=mat('#101218',.5,0,.2);wheel=lambda x,y,z,r=.3,w=.22:(cyl(x,y,z,r,w,B_,rot=(0,1.57,0),bev=.06),cyl(x,y,z,r*.5,w+.02,mat('#a9b5cb',.3,metal=.8),rot=(0,1.57,0),bev=.02));RL=lambda x,y,z,w=.2,h=.26:box(x,y,z,w,.06,h,mat('#ff3a2d',.2,emit=1.6),bev=.03);c=(0,-8,1.9),(0,0,.95);L=60
        if k=='van':
            Y=mat('#f5c02e',.25,.05,.8);Y2=mat('#d99e18',.3,0,.6);GL=mat('#131a33',.05,0,1);box(0,0,1.3,2.3,1.6,1.9,Y,bev=.28);box(0,-.1,.55,2.36,1.5,.5,Y2,bev=.12);box(0,-.84,1.3,.04,.04,1.8,mat('#a97c10',.5));[box(s*.52,-.79,1.75,.82,.06,.62,GL,bev=.12) for s in(-1,1)];box(0,-.86,1.12,1.5,.05,.46,mat('#ffffff',.5),bev=.04);text("LINDA'S\nCATERING",(0,-.9,1.12),.19,mat('#b3205a',.5),ex=.004);[RL(s*1.0,-.82,.78) for s in(-1,1)];box(0,-.92,.42,2.3,.16,.2,mat('#3a3f4d',.35,metal=.7),bev=.06);[wheel(s*.88,-.45,.3) for s in(-1,1)];tube([(.55,-.9,.3),(.55,-1.02,.3)],.06,mat('#8d99ad',.3,metal=.9));ball(-.5,-.7,1.55,.2,mat('#f0b795',.4,.3),s=(1,.6,1)) if 0 else None
        if k=='cop':
            W_=mat('#f6f7fb',.2,0,.9);NV=mat('#1d3f86',.25,0,.8);box(0,0,.62,2.5,2.4,.55,W_,bev=.2);box(0,-.02,.62,1.5,2.44,.5,NV,bev=.18);box(0,.3,1.12,1.8,1.3,.62,NV,bev=.24);box(0,-.33,1.14,1.56,.1,.42,mat('#a9d3ee',.05,0,1),rot=(-.3,0,0),bev=.08);[ball(s*.95,-1.2,.68,.17,mat('#fff3c0',.1,emit=3.5),s=(1,.4,1)) for s in(-1,1)];box(-.28,.2,1.5,.42,.3,.16,mat('#ff2a2a',.1,emit=4),bev=.06);box(.28,.2,1.5,.42,.3,.16,mat('#2a6bff',.1,emit=4),bev=.06);[wheel(s*1.05,-.75,.3) for s in(-1,1)];box(0,-1.24,.42,2.3,.12,.16,mat('#3a3f4d',.35,metal=.7),bev=.05);text('POLICE',(0,-1.28,.68),.26,mat('#ffffff',.4),ex=.01)
            tube([(-.5,-.62,1.33),(-.3,-.66,1.27),(-.12,-.66,1.22)],.02,B_)
        if k=='cow':
            W_=mat('#f6f1e6',.7,.1,0,.6,bump=.3,bscale=60);BKs=mat('#2b2530',.7,0,0,.6);ball(0,.3,1.0,.7,W_,s=(1,1.1,.82));[ball(x,y,z,r,BKs,s=(1,.5,1)) for x,y,z,r in((-.5,-.25,1.2,.26),(.55,-.15,.85,.24),(.25,-.38,1.45,.2))];[cyl(s*.42,-.05,.35,.13,.7,W_,bev=.04) for s in(-1,1)];[cyl(s*.42,-.05,.07,.14,.14,BKs,bev=.03) for s in(-1,1)];ball(0,-.45,1.5,.42,W_,s=(1,.9,1.05));ball(0,-.72,1.3,.3,mat('#f0a8a0',.4,.4,.2),s=(1.15,.75,.75));[ball(s*.1,-.95,1.32,.035,mat('#7d3f46',.5),seg=12) for s in(-1,1)];[eye(s*.17,-.78,1.66,.11) for s in(-1,1)];[ball(s*.55,-.4,1.68,.2,BKs,s=(1.1,.35,.55),rot=(0,s*.3,0)) for s in(-1,1)];[tube([(s*.24,-.42,1.88),(s*.34,-.42,2.02),(s*.3,-.42,2.14)],.06,mat('#e6d3ae',.5),taper=[1.2,.9,.4]) for s in(-1,1)];torus(0,-.5,1.12,.28,.05,mat('#d8433a',.5),s=(1,.8,1));ball(0,-.8,1.0,.1,mat('#f0b93a',.2,metal=.9))
        if k=='truck':
            BL=mat('#3f86b5',.35,0,.6);box(0,0,1.75,2.5,1.8,2.5,BL,bev=.1);box(0,-.9,1.85,2.2,.06,2.0,mat('#62a9d4',.35,0,.5),bev=.05);box(0,-.95,1.85,.05,.04,2.0,mat('#2c5069',.5));text('HOW AM I\nDRIVING?',(0,-.96,2.3),.36,mat('#ffffff',.5),ex=.01);text('BADLY',(0,-.96,1.45),.3,mat('#ffcf5a',.5),ex=.01);box(0,-.9,.42,2.5,.2,.24,mat('#2a3440',.4,metal=.5),bev=.05);[RL(s*1.05,-1.0,.46,.3,.16) for s in(-1,1)];[wheel(s*.85,-.5,.34,.34,.34) for s in(-1,1)];c=(0,-10.5,1.9),(0,0,1.5)
        if k=='sofa':
            P=mat('#d8487e',.9,0,0,.9,bump=.45,bscale=80,kind='vor');P2=mat('#ef6b9c',.9,0,0,.9,bump=.45,bscale=80,kind='vor');box(0,.35,.9,2.5,.5,1.1,P,bev=.22);box(0,-.1,.4,2.5,1.1,.5,P,bev=.15);[box(s*.52,-.2,.72,1.0,1.0,.24,P2,bev=.1) for s in(-1,1)];[box(s*1.3,-.1,.65,.42,1.2,.85,P,bev=.19) for s in(-1,1)];[cyl(s*1.1,-.5,.08,.06,.18,WOOD()) for s in(-1,1)];box(.55,.0,1.05,.5,.16,.42,mat('#ffcf5a',.9,0,0,.7),rot=(-.3,.2,0),bev=.1)
        if k=='toilet':
            BL=mat('#2f74c0',.45,0,.3);BD=mat('#245c9a',.5);box(0,0,1.25,1.5,1.4,2.3,BL,bev=.08);box(0,-.7,1.2,1.15,.06,1.95,mat('#3f8ad8',.4,0,.4),bev=.04);[box(0,-.74,.55+i*.16,.9,.03,.05,BD,bev=.01) for i in range(4)];lathe([(1.0,0),(.95,.12),(.5,.3),(0,.34)],mat('#e9eef4',.5,.2),loc=(0,0,2.4),s=(.85,.8,1));box(.36,-.75,1.3,.16,.05,.1,mat('#d8352c',.3,emit=.6),bev=.02);text('OCCUPIED',(0,-.75,1.75),.19,mat('#ffffff',.5),ex=.01);cyl(-.95,.1,1.3,.05,2.4,mat('#8d99ad',.4,metal=.7));c=(0,-9,1.8),(0,0,1.35);L=64
        if k=='scooters':
            DK=mat('#23262f',.5);GR=mat('#8d99ad',.35,metal=.7)
            for x,y,r,lean,cc in((-.95,.5,.9,.12,'#39d27a'),(.0,-.1,1.25,-.5,'#ff8a2a'),(.95,.4,.7,.3,'#39d27a')):
                E=bpy.data.objects.new('S',None);bpy.context.collection.objects.link(E);M_=mat(cc,.3,0,.6)
                box(0,.05,.26,.34,1.35,.13,DK,bev=.05).parent=E;box(0,.05,.34,.26,1.1,.03,M_,bev=.01).parent=E;rod((0,-.66,.24),(0,-.84,1.7),.075,M_,E);rod((-.42,-.84,1.7),(.42,-.84,1.7),.06,DK,E);box(0,-.9,1.55,.2,.08,.26,M_,bev=.03).parent=E
                for yy in(-.72,.78):torus(0,yy,.2,.17,.075,DK,rot=(0,1.57,0)).parent=E;cyl(0,yy,.2,.1,.1,GR,rot=(0,1.57,0)).parent=E
                E.location=(x,y,.02);E.rotation_euler=(0,lean,r)
        if k=='mattress':
            MA=mat('#e6dfd0',.9,0,0,.6,bump=.3,bscale=14,col2='#d5c9b4',cs=1.2);box(0,0,.95,2.5,.5,1.7,MA,rot=(0,.16,0),bev=.2);[box(-.95+i*.38,-.27,.95,.07,.03,1.66,mat('#8fa6c8',.8),rot=(0,.16,0),bev=.01) for i in range(6)];[ball(x,-.27,z,.2,mat('#b59a5a',.95),s=(1.4,.06,.9)) for x,z in((.5,1.2),(.72,1.02))];box(-.3,-.3,.5,.62,.02,.34,mat('#fbf3df',.8),rot=(0,.1,0));text('FREE',(-.3,-.325,.5),.2,mat('#c4313c',.6),ex=.003)
        if k=='cones':
            O=mat('#ff7a1f',.4,.1,.4);WH_=mat('#ffffff',.4)
            for x,y in((-.85,.1),(0,-.25),(.85,.1)):box(x,y,.05,.72,.72,.1,O,bev=.04);lathe([(.3,0),(.24,.32),(.14,.8),(.07,1.05),(0,1.07)],O,loc=(x,y,.08));lathe([(.252,.34),(.19,.62)],WH_,loc=(x,y,.08),s=(1.03,1.03,1));None
        if k=='donut':
            torus(0,0,1.1,.72,.38,mat('#dd9a4e',.6,.15,.1),rot=(1.57,0,0));torus(0,-.09,1.1,.72,.345,mat('#ff8ac0',.15,.25,.9),rot=(1.57,0,0));R_=random.Random(2);
            for i in range(34):t=R_.random()*6.283;r=.72+R_.uniform(-.2,.2);rod((r*math.cos(t),-.44+abs(r-.72)*.55,1.1+r*math.sin(t)),(r*math.cos(t)+R_.uniform(-.07,.07),-.445+abs(r-.72)*.55,1.1+r*math.sin(t)+R_.uniform(-.07,.07)),.024,mat(R_.choice(('#fff6c9','#6fd0ff','#ffe05a','#8ff0a4')),.3))
        if k=='lamp':
            cyl(0,0,2.1,.07,4.2,mat('#3a4156',.4,metal=.7));tube([(0,0,4.15),(.15,0,4.4),(.6,0,4.45),(.9,0,4.35)],.06,mat('#3a4156',.4,metal=.7));lathe([(.0,.1),(.2,.0),(.3,-.12)],mat('#2b3142',.4),loc=(.95,0,4.35));ball(.95,0,4.22,.16,mat('#ffe3a0',.2,emit=7));c=(.3,-19,2.3),(.3,0,2.35);L=70
        if k=='tree':
            cyl(0,0,.6,.16,1.2,WOOD());R_=random.Random(3);[ball(R_.uniform(-.55,.55),R_.uniform(-.3,.3),1.7+R_.uniform(-.4,.9),R_.uniform(.4,.65),mat('#2f7f5a',.85,.1,0,.7,bump=.6,bscale=14)) for _ in range(11)];c=(0,-12,1.6),(0,0,1.5);L=68
        light('AREA',(-3,-4.5,4),(0,0,1),420,'#ffe0b8',1.6);light('AREA',(3.6,-2.5,2.6),(0,0,1),170,'#c79aff',1.6);light('AREA',(0,2.6,3.8),(0,0,1.2),160,'#7fb0ff',2);cam(c[0],c[1],L,focus=(0,0,1),f=22);return out(n)
    if n=='city':
        begin(True,.35);world('#5a4a90',.6);R_=random.Random(7);x=-9.4;i=0
        while x<9.3:
            w=R_.uniform(.7,1.3);h=R_.uniform(1.2,3.6);c=R_.choice(('#4a3f86','#3d4f94','#5a3f80','#37477f'));box(x+w/2,0,h/2,w*.94,.8,h,mat(c,.6),bev=.05)
            for a in range(int(w/.24)):
                for b in range(int(h/.34)):
                    if R_.random()<.55:box(x+.14+a*.24,-.42,.3+b*.34,.12,.03,.17,mat(R_.choice(('#ffd27a','#ffe9b0','#ffb35a')),.4,emit=1.5),bev=.01)
            if i%3==0:cyl(x+w/2,0,h+.22,.03,.45,mat('#2b2f4a',.5));ball(x+w/2,0,h+.46,.05,mat('#ff4a3a',.3,emit=5))
            x+=w;i+=1
        light('AREA',(-5,-6,6),(0,0,1),700,'#ffb0d0',4);light('AREA',(6,-5,4),(2,0,1),420,'#7fb0ff',4);cam((0,-26,1.6),(0,0,1.9),50,focus=(0,0,1),f=22);return out(n)
L=['van_b','van_f','bank_b','bank_f','vent_b','vent_f','vault_b','dial','loot_b','loot_f','house_b','house_f','tv_b','tv_f','boat_b','boat_f','r_van','r_cop','r_cow','r_truck','r_sofa','r_cones','r_donut','r_lamp','r_tree','city']
for n in (L if N==['all'] else N):
    from PIL import Image
    f=OUT+n+'.png'
    if os.path.exists(f) and Image.open(f).size==(W,Hh) and '--force' not in sys.argv:continue
    try:do(n)
    except Exception as e:import traceback;traceback.print_exc()
print('ALL')
