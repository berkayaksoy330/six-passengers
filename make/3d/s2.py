import sys;sys.path.insert(0,'/home/claude/studio');from kit import *;import time
w,h,n=[int(a) for a in sys.argv[1:4]];t=time.time();s=reset(w,h,n,exp=.55);world('#1c3060',.22)
WP=mat('#3d4a5c',.9,bump=.2,bscale=30);TR=mat('#6a5240',.6,0,.2);FL=mat('#6b4630',.4,0,.3,col2='#4a2e1e',cs=1.6)
box(0,1.5,-.1,7,10,.2,FL,bev=.01)
# corridor behind them with a door of moonlight
for s_ in(-1,1):
    box(s_*2.55,2.6,1.9,2.9,.2,4,WP,bev=.01);box(s_*2.55,2.48,.5,2.9,.06,1,TR,bev=.02);box(s_*1.14,2.6,1.55,.14,.34,3.1,TR,bev=.03);box(s_*1.2,4.6,1.9,.2,4,4,WP,bev=.01)
box(0,2.6,3.5,2.3,.2,.9,WP,bev=.01);box(0,2.56,3.08,2.5,.36,.16,TR,bev=.03);box(0,6.5,2.2,3,.1,5,mat('#7fa6e0',.5,emit=.16),bev=.01)
for x,z,a in((-2.0,2.35,.06),(-2.85,2.0,-.04),(2.1,2.25,-.09)):box(x,2.46,z,.62,.06,.78,mat('#a87a3c',.35,0,.5),rot=(0,a,0),bev=.03);box(x,2.42,z,.48,.04,.64,mat('#232a36',.5),rot=(0,a,0),bev=.01);ball(x,2.40,z-.02,.15,mat('#8d8578',.7),s=(1,.3,1.2))
# it
SKN=mat('#cfc4b4',.5,.4,bump=.3,bscale=14);ox,oy=.12,3.5
lathe([(0,0),(.16,0),(.2,.6),(.17,1.2),(.27,1.75),(.22,2.1),(.1,2.25),(0,2.27)],SKN,loc=(ox,oy,0))
for s_ in(-1,1):
    tube([(ox+s_*.2,oy,2.02),(ox+s_*.62,oy-.1,1.75),(ox+s_*.72,oy-.42,1.15),(ox+s_*.86,oy-.86,1.52),(ox+s_*.93,oy-.95,1.72)],.06,SKN,taper=[1.3,1,.9,.8,.9])
    for k in range(4):tube([(ox+s_*.93,oy-.95,1.70),(ox+s_*(.99+.02*k),oy-1.0,1.78+k*.07),(ox+s_*(.93+.02*k),oy-1.1,1.80+k*.1),(ox+s_*(.86+.02*k),oy-1.16,1.77+k*.11)],.026,SKN,taper=[1,1,.9,.5])
HZ=2.58;ball(ox,oy-.06,HZ,.34,SKN,s=(.9,.9,1.16),seg=64)
for s_ in(-1,1):ball(ox+s_*.42,oy,HZ+.1,.25,SKN,s=(.95,.28,1.3),rot=(0,s_*.35,s_*.3));ball(ox+s_*.44,oy-.05,HZ+.1,.17,mat('#6e3c38',.6,.3),s=(.85,.26,1.25),rot=(0,s_*.35,s_*.3))
MO=mat('#14060a',.4);ball(ox,oy-.27,HZ-.16,.2,MO,s=(1.08,.5,.5))
TE=mat('#efe6cf',.25,.2,.5)
for i in range(9):a=(i-4)/4;[ball(ox+a*.17,oy-.385+abs(a)*.07,HZ-.16+d*(.055-abs(a)*.025),.026,TE,s=(.75,.6,1.25),seg=16) for d in(-1,1)]
for s_ in(-1,1):tube([(ox+s_*.07,oy-.36,HZ+.12),(ox+s_*.12,oy-.365,HZ+.10),(ox+s_*.17,oy-.34,HZ+.11),(ox+s_*.21,oy-.3,HZ+.14)],.012,mat('#8a7768',.7))
# candles
WX=mat('#f0e2c0',.4,.7);FLM=mat('#ffb040',.3,emit=28)
def candle(x,y,hh,on=1,r=.085):
    cyl(x,y,.03,r*2.1,.05,mat('#b08a3c',.25,metal=.9),bev=.02);cyl(x,y,.05+hh/2,r,hh,WX,bev=.03);[ball(x+r*math.cos(a),y+r*math.sin(a),.05+hh*q,.022,WX,s=(1,1,2.4),seg=16) for a,q in((-1.2,.8),(-2.2,.7),(.3,.75),(-1.7,.55))]
    rod((x,y,.05+hh),(x+.008,y,.11+hh),.008,mat('#1a1210',.8))
    if on:lathe([(0,0),(.03,.02),(.038,.06),(.02,.13),(0,.19)],FLM,loc=(x,y,.09+hh));light('POINT',(x,y-.02,.2+hh),(0,0,0),26,'#ff9a3c',.05)
    else:tube([(x,y,.12+hh),(x+.05,y,.25+hh),(x-.05,y,.4+hh),(x+.06,y,.6+hh)],.01,mat('#9aa4b4',.9),taper=[.5,1,1.4,.3])
candle(-.34,-1.5,.34);candle(.06,-1.62,.24);candle(.42,-1.48,.42,0)
# the friends, one blanket
who(-.98,-.35,-.28,rot=.25,skin='#f0b795',hair='#c98b3a',cut='quiff',top='#4a62c0',nose=.2,mood='scared',look=(.75,.35),arms='up',tilt=.1)
who(-.1,-.15,-.22,rot=-.02,skin='#8a5232',hair='#17121a',cut='curly',top='#d6483e',nose=.16,mood='scared',look=(.1,.75),arms='up')
who(.86,-.33,-.3,rot=-.22,skin='#f5cdb4',hair='#7a2c1c',cut='pony',top='#2f9a72',nose=.15,mood='scared',look=(-.7,.4),arms='up',tilt=-.1)
BL=mat('#8a4a6a',.95,0,0,.9,bump=.8,bscale=26,kind='wave')
tube([(-1.75,-.35,.25),(-1.5,.12,.72),(-.95,.25,.72),(-.1,.36,.74),(.85,.22,.72),(1.38,.05,.68),(1.62,-.45,.22)],.2,BL,taper=[1.3,1.05,1,1,1,1.05,1.3]);tube([(-1.75,-.6,.05),(-1.0,-.95,.12),(0,-.9,.16),(.9,-.98,.12),(1.7,-.65,.05)],.24,BL,taper=[1.1,1,1,1,1.1])
# a phone that should not be glowing
box(1.22,-1.38,.045,.24,.46,.035,mat('#15151c',.2,0,1),rot=(0,0,.5),bev=.03);box(1.22,-1.38,.066,.2,.4,.006,mat('#39e07a',.3,emit=4),rot=(0,0,.5),bev=.004);light('POINT',(1.2,-1.4,.3),(0,0,0),7,'#39e07a',.12)
light('AREA',(ox,6.2,2.4),(0,0,1.4),170,'#7aa4ff',2.2);light('AREA',(0,3.0,3.2),(ox,oy-.2,2.3),16,'#a8c4ff',.6);light('AREA',(-3.6,-2.6,3),(0,0,1),26,'#4a6fd0',2);light('AREA',(0,-2.3,.5),(ox,oy,2.5),42,'#ff9a50',.5)
fog((0,2.2,2),(7,9,4.2),.035,'#b8c8e8')
cam((-.1,-7.9,1.5),(-.02,0,1.36),50,focus=(-.1,-.55,1.1),f=1.8);render('/home/claude/studio/s2_raw.png');post('s2_raw.png','s2.png',bloom=.6);print('time',round(time.time()-t))
