"""players by candle light: n<look>_neutral / scared / talk / fake"""
from looks import *;import re
NL=True
s=open('looks.py').read()
def night(w,h,spp,ow,cz):
    s=studio(w,h,spp,ow,cz)
    for o in [o for o in bpy.data.objects if o.type=='LIGHT']:bpy.data.objects.remove(o,do_unlink=True)
    world('#1c3060',.28);s.view_settings.exposure=.5
    light('AREA',(0,-2.6,.1),(0,0,1.3),95,'#ff9a3c',.9);light('AREA',(-2.4,2.0,2.6),(0,0,1.4),130,'#6f9aff',1.2);light('AREA',(2.4,2.0,2.8),(0,0,1.4),150,'#6f9aff',1.2);light('AREA',(-2.5,-3,3.2),(0,0,1.2),16,'#6f94e8',1.6)
def fake(G,i):
    h=G['h'];L=LOOK[i];SK=mat('#a9bcd8',.42,.2,.12,bump=.05,bscale=90);PK=mat('#5b4a8a',.6,.2)
    for s_ in(-1,1):ball(s_*.66,.02,.16,.33,SK,h,s=(.95,.28,1.25),rot=(0,s_*.3,0));ball(s_*.68,-.05,.16,.23,PK,h,s=(.85,.26,1.2),rot=(0,s_*.3,0))
    ball(0,-.33,-.25,.24,mat('#14060a',.4),h,s=(1.15,.5,.55));TE=mat('#f4ecd8',.25,.2,.5)
    for k in range(9):a=(k-4)/4;[ball(a*.21,-.455+abs(a)*.085,-.25+d*(.07-abs(a)*.03),.032,TE,h,s=(.75,.6,1.25),seg=16) for d in(-1,1)]
    for o in G['mouth']:o.scale=(.001,)*3
    for _,_,_,_,_,_,o in G['iris']:pass
night(560,560,16,2.4,1.15)
def shot(n):
    if os.path.exists(f'spr/{n}.png'):return
    render(f'/home/claude/studio/spr/{n}.png');print('S',n,flush=True)
for i in range(8):
    clear();G=make(i);eyes(G,0,.1);lids(G,.05);brow(G,.03,.2);mouth(G,1.1,.3);shot(f'n{i}_neutral');mouth(G,1.15,1.3);shot(f'n{i}_talk')
    clear();G=make(i,'scared','up');eyes(G,0,.75);lids(G,-.05);brow(G,.06,-.05);mouth(G,1.05,1.2);shot(f'n{i}_scared')
    clear();G=make(i,'scared','up',skin='#a9bcd8');eyes(G,0,0);lids(G,1.15);brow(G,0,.3);fake(G,i);shot(f'n{i}_fake')
print('ALL')
