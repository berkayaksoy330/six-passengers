from looks import *
"""npc.py name[,name]  -> spr/<name>_<mood>.png for people who are not players"""
NP={'clerk':dict(skin='#f3cdb4',hair='#dcd8e2',cut='quiff',top='#2a2636',glasses=True,hood=False),'granny':dict(skin='#f4cfb6',hair='#cfc3ea',cut='curly',top='#c7588f',glasses=True,hood=False),'gary':dict(skin='#e6ac86',hair='#5a3a22',cut='beanie',top='#33507d',hood=False),'anchor':dict(skin='#f0bd9a',hair='#e6bd5c',cut='bob',top='#7a2f9a',hood=False),'evelyn':dict(skin='#e9d3c6',hair='#3a2f3a',cut='bob',top='#5d6a58',hood=False)}
def extra(n,G):
    if n=='clerk':
        R_=mat('#c4313c',.5,0,.2);[ball(s*.1,-.33,.84,.1,R_,G['e'],s=(1,.5,.75)) for s in(-1,1)];ball(0,-.37,.84,.045,R_,G['e']);[lathe([(0,0),(.1,0),(.03,.16),(0,.17)],mat('#fbfaf6',.7),G['e'],loc=(s*.1,-.22,.86),s=(1,.5,1)) for s in(-1,1)]
    if n=='granny':
        for i in range(15):a=i/15*6.283;ball(math.cos(a)*.235,.03+math.sin(a)*.25-.02,.88-.05*math.sin(a+1.57*0)*-1*.6,.042,mat('#fff6ea',.1,.3,1),G['e'],seg=20)
        box(0,-.4,.35,.5,.06,.55,mat('#f6efe2',.9,bump=.4,bscale=60),bev=.04).parent=G['e']
    if n=='gary':
        box(.17,-.37,.62,.16,.05,.18,mat('#f0b93a',.25,metal=.9),bev=.03).parent=G['e'];box(0,-.33,.7,.07,.04,.3,mat('#14161f',.6),bev=.02).parent=G['e']
studio(560,560,18,2.4,1.15)
for n in sys.argv[1].split(','):
    clear();P=dict(NP[n]);t=P.pop('top');hd=P.pop('hood');who(0,0,0,top=t,mood='scared',arms='down',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G)
    eyes(G,0,-.05);lids(G,.3 if n!='evelyn' else .12);brow(G,.03,.3 if n!='evelyn' else 0);mouth(G,1.15,.28);render(f'/home/claude/studio/spr/{n}_neutral.png');mouth(G,1.1,1.25);lids(G,.16);render(f'/home/claude/studio/spr/{n}_talk.png')
    clear();P['mood']='angry';who(0,0,0,top=t,arms='cross',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_angry.png');clear();P['mood']='happy';who(0,0,0,top=t,arms='down',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_smile.png');clear();P['mood']='happy';who(0,0,0,top=t,arms='up',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_cheer.png')
    if n=='gary':
        clear();P['mood']='scared';who(0,0,0,top=t,arms='down',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G);eyes(G,.1,-.55);lids(G,.33);brow(G,.02,-.15);mouth(G,.8,.35);render('/home/claude/studio/spr/gary_sad.png');clear();who(0,0,0,top=t,arms='down',hood=hd,rot=math.pi,**P);render('/home/claude/studio/spr/gary_back.png')
    print('N',n,flush=True)
