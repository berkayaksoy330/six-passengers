CAT={'lid':[],'pup':[]}
WD=mat('#7d3f24',.4,0,.4,col2='#5a2a18',cs=2);WD2=mat('#a55c34',.35,0,.5,col2='#7e4122',cs=2.5);GO=mat('#f0b93a',.25,metal=.9);WL=mat('#2f6b5e',.85,bump=.12,bscale=50)
box(0,2.6,2.4,11,.2,5.4,WL,bev=.01);box(0,0,-.1,11,8,.2,mat('#8a5a3c',.35,0,.4,col2='#6b4029',cs=1.5),bev=.01)
for i in range(7):box(-4.5+i*1.5,2.46,.95,1.3,.12,1.7,WD,bev=.05);box(-4.5+i*1.5,2.38,.95,.95,.06,1.3,WD2,bev=.05)
box(0,2.42,1.9,11,.2,.14,WD2,bev=.03)
for x in(-3.9,3.9):cyl(x,2.2,2.5,.3,5,mat('#efe3cc',.5,0,.2));torus(x,2.2,.15,.34,.1,GO)
# bench
bx=1.15;box(bx,1.1,.8,2.9,1.1,1.6,WD,bev=.08);box(bx,1.05,1.64,3.15,1.35,.16,WD2,bev=.06);box(bx,.52,.8,2.3,.1,1.1,WD2,bev=.06)
ball(bx,.46,.72,.13,GO,s=(1.15,.4,1));[ball(bx+a,.46,.72+b,.07,GO,s=(1,.5,1.15)) for a,b in((-.2,.12),(-.07,.22),(.07,.22),(.2,.12))]
# the judge
F=mat('#e8862f',.75,.1,0,.9,bump=.5,bscale=70);F2=mat('#fbe6c8',.75,.1,0,.9,bump=.5,bscale=70);ST=mat('#b4551a',.8,0,0,.8,bump=.5,bscale=70);RB=mat('#17141d',.75,0,.1,.7);WG=mat('#f6f2e8',.7,.1,0,.6,bump=.5,bscale=16,kind='wave')
J=bpy.data.objects.new('J',None);bpy.context.collection.objects.link(J);J.location=(bx,1.35,1.55);J.rotation_euler=(0,0,-.3);J.scale=(1.18,)*3
lathe([(0,0),(.56,0),(.58,.2),(.5,.55),(.3,.82),(0,.9)],RB,J);lathe([(0,0),(.06,0),(.13,-.3),(.1,-.36),(0,-.37)],mat('#fdfaf2',.7,0,0,.4),J,loc=(0,-.46,.66),s=(1,.35,1))
hd=bpy.data.objects.new('jh',None);bpy.context.collection.objects.link(hd);hd.parent=J;hd.location=(0,-.05,1.2);CAT['hd']=hd;CAT['J']=J
ball(0,0,0,.5,F,hd,s=(1.12,.92,.9),seg=72);ball(0,-.36,-.15,.2,F2,hd,s=(1.25,.75,.85));[ball(s_*.1,-.49,-.13,.105,F2,hd,s=(1.1,.7,.9)) for s_ in(-1,1)];ball(0,-.58,-.05,.05,mat('#d9646a',.25,.4,.6),hd,s=(1.25,.7,.85))
for s_ in(-1,1):
    lathe([(0,.34),(.06,.26),(.15,.06),(.17,0)],F,hd,loc=(s_*.36,0,.34),s=(1,.55,1));lathe([(0,.27),(.05,.2),(.1,.05),(.11,0)],mat('#f0a6a0',.6,.5),hd,loc=(s_*.36,-.05,.34),s=(1,.4,1))
    ball(s_*.22,-.37,.09,.135,mat('#d9e86a',.1,.1,1),hd,s=(1,.6,.95),seg=48);CAT['pup'].append((s_,ball(s_*.215,-.448,.09,.06,mat('#0b0809',.06,0,1),hd,s=(.55,.35,1.5))));b=ball(s_*.22,-.37,.1,.145,F,hd,s=(1.02,.66,1),seg=48);import bmesh;q=bmesh.new();q.from_mesh(b.data);bmesh.ops.delete(q,geom=[v for v in q.verts if v.co.z<.055],context='VERTS');q.to_mesh(b.data);q.free();b.rotation_euler=(.12,-s_*.28,0);CAT['lid'].append((s_,b))
    for k in range(3):rod((s_*.2,-.52,-.12+k*.035),(s_*.62,-.5,-.2+k*.1),.006,mat('#ffffff',.4),hd)
    for k in range(4):torus(s_*(.53+.012*k),-.04,.16-k*.17,.085,.06,WG,hd,rot=(0,math.pi/2,0))
    for k in range(2):tube([(s_*.5,-.24+k*.02,.0-k*.12),(s_*.44,-.32,.0-k*.12),(s_*.38,-.37,.01-k*.12),(s_*.33,-.4,.02-k*.12)],.022,ST,hd,taper=[1.3,1.1,.8,.3])
for i in range(7):a=-1.2+i*.4;torus(math.sin(a)*.34,-.08+abs(a)*.05,.36+math.cos(a)*.13,.07,.06,WG,hd,rot=(0,math.pi/2,0))
ball(0,.08,.2,.47,WG,hd,s=(1.05,.9,.85));tube([(-.07,-.55,-.19),(-.03,-.575,-.235),(0,-.57,-.2),(.03,-.575,-.235),(.07,-.55,-.19)],.011,mat('#5a2a1a',.5),hd)
bpy.context.view_layer.update();N0=set(bpy.data.objects)
pa=(bx-.72,.62,1.9);tube([(bx-.45,1.15,2.15),(bx-.75,.95,2.15),(bx-.8,.72,2.02),pa],.15,RB);ball(*pa,.13,F);[ball(pa[0]+d,pa[1]-.1,pa[2]-.02,.05,F) for d in(-.07,0,.07)]
GV=mat('#8a4a26',.3,0,.7,col2='#5f2e16',cs=5);rod((pa[0]+.02,pa[1]-.02,pa[2]-.02),(pa[0]-.5,pa[1]-.2,pa[2]+.34),.035,GV);cyl(pa[0]-.55,pa[1]-.22,pa[2]+.38,.125,.36,GV,rot=(.5,.62,0),bev=.03);torus(pa[0]-.55,pa[1]-.22,pa[2]+.38,.125,.018,GO,rot=(.5,.62,0))
AR=bpy.data.objects.new('arm',None);bpy.context.collection.objects.link(AR);AR.location=(bx-.45,1.15,2.15);bpy.context.view_layer.update()
for o in set(bpy.data.objects)-N0-{AR}:
    if o.parent is None:o.parent=AR;o.matrix_parent_inverse=AR.matrix_world.inverted()
CAT['arm']=AR
cyl(bx-1.2,.55,1.75,.19,.07,GV,bev=.03)
# the accused, and the nose that gives him away
box(-1.75,-.1,.42,1.75,1.0,.84,WD,bev=.07);box(-1.75,-.15,.88,1.95,1.15,.12,WD2,bev=.05);[box(-2.35+i*.3,-.63,.42,.12,.08,.66,WD2,bev=.03) for i in range(5)]
who(-1.85,.1,.62,rot=ROT,skin='#f0b795',hair='#6b3a1e',cut='quiff',top='#f0e9dc',nose=.2,mood='scared',look=(.25,.5),arms='down',hood=False)
STR=mat('#1b1e2b',.85,0,0,.6)
for k,(r,z) in enumerate(((.445,.3),(.415,.47),(.345,.66))):torus(-1.85,.1,.62+z,r,.045,STR,s=(1,1,.9))
# evidence
box(-.28,-.95,.38,.9,.6,.76,WD2,bev=.05);FS=mat('#3fa7c4',.2,0,.9,bump=.5,bscale=24,kind='vor');ball(-.3,-.98,.9,.24,FS,s=(1.35,.5,.62));lathe([(0,0),(.06,.02),(.15,.16),(.02,.13)],FS,loc=(.02,-.98,.9),s=(1,.3,1)).rotation_euler=(0,1.57,0);ball(-.5,-1.09,.95,.055,mat('#ffffff',.1,0,1));FE=ball(-.515,-1.135,.95,.03,mat('#0b0809',.1,0,1));HT=mat('#26222e',.5,0,.3,.5);cyl(-.42,-.98,1.07,.16,.025,HT);cyl(-.42,-.98,1.16,.1,.18,HT);torus(-.42,-.98,1.1,.1,.014,mat('#d9473d',.5))
box(.0,-1.24,.84,.3,.02,.16,mat('#fbf6ea',.7),rot=(-.3,0,0),bev=.004);text('EXHIBIT A',(.0,-1.256,.845),.045,mat('#a3251f',.5),rot=(math.pi/2-.3,0,0),ex=.001)

light('AREA',(-3.4,-3.8,4.6),(-.6,.2,1.5),330,'#ffd2a0',1.6);light('SPOT',(-1.6,-1.6,5.4),(-1.8,.1,1.5),420,'#fff0d0',.25,spot=.62,blend=.5);light('AREA',(4.4,-1.5,3.4),(1,1,2),150,'#ff9a6a',1.4);light('AREA',(0,2.2,4.9),(.3,.8,2),120,'#8fd0ff',2);light('SPOT',(2.6,-2,5.2),(bx,1.2,2.7),260,'#ffe6c0',.3,spot=.6)
