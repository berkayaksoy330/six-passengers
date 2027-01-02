from looks import *;import time
W=sys.argv[1] if len(sys.argv)>1 else 'all';os.makedirs('spr',exist_ok=True);T=int(sys.argv[2]) if len(sys.argv)>2 else 0
def shot(n):
    if os.path.exists(f'spr/{n}.png'):return
    render(f'/home/claude/studio/spr/{n}.png');print('S',n,flush=True)
EX={'neutral':lambda G:(eyes(G,0,0),lids(G,.1),brow(G,.02,.33),mouth(G,1.25,.25)),'talk':lambda G:(eyes(G,0,0),lids(G,.02),brow(G,.05,.3),mouth(G,1.25,1.35)),'sad':lambda G:(eyes(G,.1,-.55),lids(G,.33),brow(G,.02,-.15),mouth(G,.8,.35),setattr(G['h'],'rotation_euler',(.14,.05,0)))}
studio(560,560,18,2.4,1.15)
for i in range(8):
    if W!='all' and str(i) not in W:continue
    clear();G=make(i)
    for n,f in EX.items():f(G);shot(f'{i}_{n}')
    clear();G=make(i,'scared','up');eyes(G,.25,.5);lids(G,-.03);brow(G,.05,-.05);mouth(G,1.05,1.15);shot(f'{i}_scared')
    clear();make(i,'happy');shot(f'{i}_smile');clear();make(i,'happy','up');shot(f'{i}_cheer');clear();make(i,'angry','cross');shot(f'{i}_angry')
studio(800,560,18,3.43,1.15,.72)
for i in range(8):
    if W!='all' and str(i) not in W:continue
    clear();G=make(i,rot=.98);eyes(G,0,-.1);lids(G,-.02);brow(G,.05,0);mouth(G,.9,.7)
    for k,L in enumerate((.2,.36,.58,.84,1.14,1.46,1.8)):nose(G,L);eyes(G,0,-.12-.05*k);mouth(G,.9,.7+.06*k);shot(f'{i}_nose{k}')
studio(1120,560,18,3.43*1120/800,1.15,.72+160/233.24)
for i in range(8):
    if W!='all' and str(i) not in W:continue
    clear();G=make(i,rot=.98);brow(G,.05,0)
    for k,L in ((7,2.3),(8,2.85)):nose(G,L);eyes(G,0,-.45);lids(G,-.02);mouth(G,.95,1.15);shot(f'{i}_nose{k}')
print('ALL')
