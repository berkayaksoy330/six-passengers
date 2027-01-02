from looks import *
studio(1600,420,12,10.6,1.2)
for i in range(8):
    G=make(i);eyes(G,0,0);lids(G,.22);mouth(G,1.1,.5);G['e'].location=(-4.55+i*1.3,0,0)
render('t_look.png')
