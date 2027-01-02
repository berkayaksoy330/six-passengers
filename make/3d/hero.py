import sys;W,Hh,SP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
from looks import *
kit2.MC.clear();s=reset(W,Hh,SP,exp=.42);s.cycles.adaptive_threshold=.05;world('#3a2a66',.35)
WL=mat('#4b2f8f',.9,bump=.1,bscale=40);box(0,2.6,2.2,16,.2,6,WL);box(0,0,-.1,16,9,.2,mat('#7a4a2e',.35,0,.4,col2='#5c3420',cs=1.5));cyl(.3,-.9,.02,3.9,.05,mat('#f0a24a',.95,0,0,.9,bump=.7,bscale=60,kind='vor'))
SF=mat('#1f8f86',.9,0,0,.9,bump=.45,bscale=90,kind='vor');SF2=mat('#25a59a',.9,0,0,.9,bump=.45,bscale=90,kind='vor')
box(.35,1.0,1.05,6.9,.75,1.5,SF,bev=.3);box(.35,.35,.45,6.9,1.5,.75,SF,bev=.22)
for i in range(3):box(-1.85+i*2.2,.25,.92,2.15,1.3,.3,SF2,bev=.13)
for x in(-3.3,4.0):box(x,.35,.85,.62,1.6,1.15,SF,bev=.27)
def put(i,x,y,z=.72,mood='scared',arms='down',rot=0,sc=.92):
    G=make(i,mood,arms,rot);G['e'].location=(x,y,z);G['e'].scale=(sc,)*3;return G
L=put(0,-2.45,-.05,rot=1.02);eyes(L,0,.05);lids(L,-.03);brow(L,.05,0);mouth(L,.9,1.0);nose(L,2.2,.2)
a=put(4,-1.02,.35,rot=-.25,arms='up');eyes(a,-.45,-.35);lids(a,-.05);brow(a,.06,-.05);mouth(a,1,1.3)
b=put(1,.25,.2,mood='happy',rot=-.35,arms='cross')
d=put(6,1.5,.15,rot=-.5,arms='up');eyes(d,-.5,-.15);lids(d,-.05);brow(d,.06,0);mouth(d,1.1,1.5)
e=put(2,2.75,.1,mood='angry',rot=-.55,arms='cross')
# lamp, plant, pictures
GO=mat('#f0b93a',.25,metal=.9);cyl(-4.7,1.4,1.3,.05,2.6,GO);cyl(-4.7,1.4,.05,.4,.08,GO);lathe([(.28,.0),(.36,-.3),(.5,-.7)],mat('#ffdf9a',.6,.4,emit=2.2),loc=(-4.7,1.4,3.25));light('POINT',(-4.7,1.1,2.9),(0,0,0),150,'#ffc070',.25)
cyl(5.1,1.3,.35,.34,.7,mat('#e0633a',.6));RR=random.Random(4);[lathe([(0,0),(.16,.3),(.13,.8),(0,1.25)],mat('#3f9a52',.5,.2,.2),loc=(5.1,1.3,.65),s=(1,.22,1)) for _ in range(1)]
for k in range(9):o=lathe([(0,0),(.16,.3),(.13,.8),(0,1.25)],mat('#3f9a52',.5,.2,.2),loc=(5.1,1.3,.65),s=(1,.2,1));o.rotation_euler=(.55*math.cos(k*.7)+.05,.6*math.sin(k*.7),k*.7)
for x,z,c,w,h in((1.3,3.35,'#ffcf5a',1.1,.8),(2.9,3.55,'#ff7d68',.8,1.0),(-.5,3.5,'#6fb8ff',.85,.85)):box(x,2.46,z,w,.06,h,mat('#f7efe0',.5),bev=.03);box(x,2.42,z,w-.2,.04,h-.2,mat(c,.6),bev=.01)
# table with popcorn and phones
box(.4,-1.75,.5,3.2,1.0,.12,mat('#a55c34',.35,0,.5,col2='#7e4122',cs=2.5),bev=.06);[cyl(.4+sx*1.35,-1.75+sy*.35,.22,.06,.45,mat('#7d3f24',.4)) for sx in(-1,1) for sy in(-1,1)]
lathe([(.0,0),(.26,.0),(.4,.34),(.37,.34),(.0,.1)],mat('#e5484d',.3,0,.6),loc=(.4,-1.75,.57));PC=mat('#fff3cf',.8,.2);[ball(.4+RR.uniform(-.3,.3),-1.75+RR.uniform(-.3,.3),.9+RR.uniform(-.03,.12),RR.uniform(.05,.085),PC,seg=14) for _ in range(46)];[ball(.4+RR.uniform(-1.2,1.2),-1.75+RR.uniform(-.4,.4),.6,.05,PC,seg=12) for _ in range(9)]
for x,r,c in((-.65,.3,'#9ad8ff'),(1.5,-.4,'#ffb0d0')):box(x,-1.8,.58,.26,.46,.035,mat('#16151f',.2,0,.8),rot=(0,0,r),bev=.03);box(x,-1.8,.6,.21,.4,.008,mat(c,.3,emit=1.4),rot=(0,0,r),bev=.01)
light('AREA',(-1.5,-5.2,3.2),(0,.2,1.6),330,'#a9c8ff',2.4);light('AREA',(4,-3.6,4.2),(.6,.2,1.6),250,'#ffb98a',1.6);light('SPOT',(-3.4,-3.6,4.6),(-1.4,0,1.9),360,'#fff0d0',.3,spot=.6);light('AREA',(0,2.2,5),(0,.6,2),150,'#ff9ae0',2)
cam((.25,-9.4,2.5),(.25,.1,1.75),44,focus=(-1,-.1,1.9),f=3.4);render(OUT)
