from looks import *
"""players crawling in the vent, two frames each, heads the right way up -> spr/c<look>_0/1.png"""
studio(720,400,16,3.0,.62,.72)
for i in range(8):
    for k in(0,1):
        clear();G=make(i,'scared','up');e=G['e'];h=G['h'];a=1.5-.12*k;e.rotation_euler=(0,a,0);e.location=(-.35+.04*k,0,.44+.03*k);h.rotation_euler=(.06,-a+(.07 if k else -.07),0);eyes(G,.75 if k else .5,.15);lids(G,-.03);brow(G,.05,-.05);mouth(G,.9,.8);render(f'/home/claude/studio/spr/c{i}_{k}.png')
print('CR')
