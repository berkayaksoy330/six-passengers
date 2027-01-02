import sys;sys.path.insert(0,'/home/claude/studio');from kit import *;import time
w,h,n=[int(a) for a in sys.argv[1:4]];t=time.time();s=reset(w,h,n,exp=.35);world('#1a2450',.12)
# room
WALL=mat('#4f7f86',.9,bump=.15,bscale=40);TR=mat('#e6dcc6',.55);WD=mat('#9a5f36',.42,0,.3,col2='#6e3f20',cs=2.2);WD2=mat('#c08a54',.5,0,.2,col2='#a06a3a',cs=3);CAB=mat('#d9a05a',.5,0,.25)
box(0,2.2,1.6,9,.2,4.4,WALL,bev=.01);box(0,0,-.1,9,6,.2,mat('#7a5136',.45,0,.3,col2='#5d3a25',cs=1.4),bev=.01);box(0,2.06,.14,9,.1,.28,TR)
for i in range(13):box(-4.2+i*.7,2.08,.75,.05,.04,1.1,TR,bev=.015)
box(0,2.07,1.34,9,.09,.09,TR)
# window
box(-2.35,2.1,2.35,1.75,.05,1.5,mat('#16264f',.15,0,1,emit=.5),bev=.01);[box(x,2.04,z,sx,.14,sz,TR) for x,z,sx,sz in((-2.35,3.12,1.95,.13),(-2.35,1.58,2.05,.15),(-3.25,2.35,.13,1.6),(-1.45,2.35,.13,1.6),(-2.35,2.35,.07,1.5),(-2.35,2.4,1.75,.07))]
RD=mat('#cfe2ff',.05,0,1,emit=.25)
for i in range(70):ball(-3.18+R.random()*1.66,2.045,1.66+R.random()*1.4,R.uniform(.008,.02),RD,s=(.8,.5,R.uniform(1,2.4)),seg=12)
for x in(-3.45,-1.25):
    tube([(x,1.94,3.3),(x+.05,1.9,2.6),(x-.06,1.92,2.0),(x+.04,1.94,1.4)],.16,mat('#c9473f',.9,0,0,.7,bump=.3,bscale=80))
pot=mat('#c8643c',.7);cyl(-2.9,1.9,1.76,.1,.2,pot,r2=.13)
for i in range(9):a=i*.7;tube([(-2.9,1.9,1.84),(-2.9+.08*math.cos(a),1.9+.06*math.sin(a),2.0),(-2.9+.2*math.cos(a),1.88+.1*math.sin(a),2.1),(-2.9+.27*math.cos(a),1.86+.13*math.sin(a),2.0)],.02,mat('#3f9a58',.5),taper=[.6,1.3,1.2,.2])
# cupboards, fridge, shelf
for i in range(3):box(1.75+i*.78,1.88,2.95,.74,.5,.85,CAB,bev=.05);box(1.75+i*.78,1.61,2.95,.56,.03,.66,mat('#e6b272',.5,0,.25),bev=.03);ball(1.98+i*.78,1.57,2.68,.035,mat('#f2d48a',.25,metal=.9))
box(2.5,1.85,.5,2.6,.62,1.0,CAB,bev=.05);box(2.5,1.8,1.05,2.75,.78,.09,mat('#f1e7d3',.25,0,.5));kt=mat('#d9473d',.18,0,1);lathe([(0,0),(.17,0),(.2,.05),(.19,.2),(.1,.29),(0,.3)],kt,loc=(1.75,1.65,1.1));ball(1.75,1.65,1.42,.035,kt);tube([(1.62,1.65,1.34),(1.62,1.65,1.55),(1.88,1.65,1.55),(1.88,1.65,1.34)],.018,mat('#2a1a1c',.3))
for i,(c,hh) in enumerate((('#e8d9b8',.3),('#5aa59a',.24),('#e8a13c',.2))):cyl(2.35+i*.26,1.68,1.1+hh/2,.1,hh,mat(c,.3,0,.8));cyl(2.35+i*.26,1.68,1.12+hh,.105,.05,mat('#9a5f36',.5))
# the house: one glowing eye
RED=mat('#ff3a22',.3,emit=2.6);cyl(.72,2.05,2.72,.56,.14,mat('#0d0b10',.12,0,1),rot=(math.pi/2,0,0),bev=.05);torus(.72,1.965,2.72,.52,.035,mat('#2b2630',.2,metal=.8),rot=(math.pi/2,0,0))
P=[(.72+.4*math.cos(a),1.94,2.72+.4*math.sin(a)) for a in [math.radians(80-i*12) for i in range(27)]];tube(P,.032,RED);text('94',(.72,1.95,2.71),.36,mat('#ff4a2c',.3,emit=2.8))
# pendant
cyl(-.25,.35,3.9,.012,1.6,mat('#14100f',.5));lathe([(.03,.3),(.08,.28),(.16,.2),(.34,.05),(.36,0),(.34,.01)],mat('#e0532f',.3,0,.8),loc=(-.25,.35,3.02));ball(-.25,.35,3.04,.1,mat('#ffb070',.3,emit=5))
# table
box(0,-.55,.86,4.4,1.25,.11,WD,bev=.05);[box(x,y,.4,.14,.14,.84,WD) for x in(-2,2) for y in(-1,-.1)]
PL=mat('#f6efe2',.18,0,.9)
for x,y in((-1.2,-.88),(.25,-.92),(1.3,-.86)):lathe([(0,0),(.16,0),(.2,.012),(.27,.045),(.275,.05),(.2,.03),(0,.022)],PL,loc=(x,y,.918));torus(x,y,.96,.262,.006,mat('#d9574a',.3))
DU=mat('#f2dcb0',.45,.35,.2)
for x,y in((-1.28,-.9),(-1.12,-.84),(-1.2,-.98)):lathe([(0,0),(.075,.005),(.085,.04),(.05,.085),(.012,.11),(0,.1)],DU,loc=(x,y,.945))
RO=mat('#d98a3a',.4,0,.4,bump=.3,bscale=30)
for i in range(4):rod((.12+i*.075,-1.0,.965+(.06 if i in(1,2) else 0)),(.17+i*.075,-.82,.965+(.06 if i in(1,2) else 0)),.034,RO)
for i in range(16):a=i*1.9;tube([(1.3+.1*math.cos(a),-.86+.1*math.sin(a),.95),(1.3+.14*math.cos(a+1),-.86+.12*math.sin(a+1),1.0+i*.004),(1.3+.1*math.cos(a+2),-.86+.1*math.sin(a+2),.99),(1.3+.04*math.cos(a+3),-.86+.05*math.sin(a+3),1.03)],.012,mat('#f0c060',.35,.2,.3))
GL=mat('#dff2ff',.02,trans=.95)
for x,y,c in((-.62,-.72,'#f0a030'),(.78,-.75,'#c8344a'),(1.78,-.7,'#f0a030')):lathe([(.07,0),(.075,.01),(.088,.24),(.08,.24),(.068,.02),(0,.02)],GL,loc=(x,y,.918));lathe([(0,.025),(.066,.025),(.077,.15),(0,.15)],mat(c,.08,trans=.6),loc=(x,y,.918))
# cast
who(-.05,.25,.25,rot=.05,skin='#a5623c',hair='#2a1a1c',cut='curly',top='#1f9c85',nose=.17,mood='scared',look=(.35,.55),tilt=.05)
who(-1.42,.2,.18,rot=.62,skin='#f0b795',hair='#8a5228',cut='quiff',top='#3d5fc0',nose=.8,mood='smug',look=(.9,.1),arms='cross')
who(1.38,.22,.16,rot=-.28,skin='#f5cdb4',hair='#1c1a2a',cut='bob',top='#e8a02c',nose=.14,mood='scared',look=(-.5,.6),arms='up',glasses=False,tilt=-.08)
# light
light('AREA',(.72,1.75,2.72),(.0,-.6,1.2),95,'#ff3a24',.8);light('AREA',(-4.2,-1.6,3.2),(-.4,.2,1.2),150,'#5a86ff',1.6);light('AREA',(2.6,-4,3.4),(0,0,1.3),110,'#ffb48a',1.5);light('POINT',(-.25,.35,2.86),(0,0,0),38,'#ffa050',.1);light('AREA',(-2.35,1.9,2.4),(-1.2,-1,1),45,'#6f9cff',1.2)
cam((.1,-6.6,2.25),(.02,0,1.86),48,focus=(0,-.3,1.5),f=1.6);render('/home/claude/studio/s1_raw.png');post('s1_raw.png','s1.png');print('time',round(time.time()-t))
