from looks import *
"""npc.py name[,name]  -> spr/<name>_<mood>.png for people who are not players"""
NP={'clerk':dict(skin='#f3cdb4',hair='#dcd8e2',cut='quiff',top='#2a2636',glasses=True,hood=False),'granny':dict(skin='#f4cfb6',hair='#cfc3ea',cut='curly',top='#c7588f',glasses=True,hood=False),'gary':dict(skin='#dfa888',hair='#4a3426',cut='none',top='#2f4468',hood=False),'denise':dict(skin='#e0ab88',hair='#a8331f',cut='bob',top='#c08a45',hood=False),'anchor':dict(skin='#f0bd9a',hair='#e6bd5c',cut='bob',top='#7a2f9a',hood=False),'evelyn':dict(skin='#e9d3c6',hair='#3a2f3a',cut='bob',top='#5d6a58',hood=False)}
def extra(n,G):
    if n=='clerk':
        R_=mat('#c4313c',.5,0,.2);[ball(s*.1,-.33,.84,.1,R_,G['e'],s=(1,.5,.75)) for s in(-1,1)];ball(0,-.37,.84,.045,R_,G['e']);[lathe([(0,0),(.1,0),(.03,.16),(0,.17)],mat('#fbfaf6',.7),G['e'],loc=(s*.1,-.22,.86),s=(1,.5,1)) for s in(-1,1)]
    if n=='granny':
        for i in range(15):a=i/15*6.283;ball(math.cos(a)*.235,.03+math.sin(a)*.25-.02,.88-.05*math.sin(a+1.57*0)*-1*.6,.042,mat('#fff6ea',.1,.3,1),G['e'],seg=20)
        box(0,-.4,.35,.5,.06,.55,mat('#f6efe2',.9,bump=.4,bscale=60),bev=.04).parent=G['e']
    if n=='denise':
        GO=mat('#f2bd45',.18,metal=.95);SP=mat('#2a170f',.9);RR=random.Random(3)
        for i in range(60):
            a=RR.uniform(0,6.283);z=RR.uniform(.06,.74);r=.445-.02*(z>.5)-max(0,z-.5)*.45;o=torus(math.cos(a)*r,math.sin(a)*r,z,.035*RR.uniform(.7,1.2),.013,SP,rot=(1.57,0,a+1.57));o.parent=G['e']
        for i in range(26):a=i/26*6.283;ball(math.cos(a)*.3,.02+math.sin(a)*.28,.86+RR.uniform(-.02,.03),.085,mat('#3a241a',.95,0,0,.9,bump=.8,bscale=60),G['e'],seg=16)
        [setattr(torus(sg*.5,-.12,-.3,.1,.018,GO,rot=(1.57,0,.5*sg)),'parent',G['h']) for sg in(-1,1)];[ball(math.cos(a)*.2,-.36-.02*math.sin(a),.72+.1*math.cos(a*1)*0-.09*math.sin(a)*-1,.026,GO,G['e'],seg=12) for a in[i*.35+3.3 for i in range(8)]]
    if n=='gary':
        CP=mat('#1f2f4c',.7,0,.1,.5);cyl(0,.02,.33,.5,.16,CP,G['h'],bev=.03);ball(0,.03,.43,.52,CP,G['h'],s=(1,.98,.42));o=cyl(0,-.4,.27,.36,.045,mat('#0e1626',.15,0,1),G['h'],bev=.02);o.scale=(1,.72,1);o.rotation_euler=(.22,0,0);box(0,-.5,.4,.13,.03,.13,mat('#f0b93a',.2,metal=.95),bev=.03).parent=G['h']
        [ball(sg*.2,-.43,-.03,.1,mat('#a8707a',.5,.3),G['h'],s=(1.15,.3,.35)) for sg in(-1,1)]
        box(.17,-.37,.62,.16,.05,.18,mat('#f0b93a',.25,metal=.9),bev=.03).parent=G['e'];box(0,-.33,.7,.07,.04,.3,mat('#14161f',.6),bev=.02).parent=G['e']
studio(560,560,18,2.4,1.15)
for n in sys.argv[1].split(','):
    clear();P=dict(NP[n]);t=P.pop('top');hd=P.pop('hood');who(0,0,0,top=t,mood='scared',arms='down',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G)
    eyes(G,0,-.05);lids(G,{'evelyn':.12,'denise':.52,'gary':.42}.get(n,.3));brow(G,.03,.3 if n!='evelyn' else 0);mouth(G,1.15,.28);render(f'/home/claude/studio/spr/{n}_neutral.png');mouth(G,1.1,1.25);lids(G,{'denise':.42,'gary':.34}.get(n,.16));render(f'/home/claude/studio/spr/{n}_talk.png')
    clear();P['mood']='angry';who(0,0,0,top=t,arms='cross',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_angry.png');clear();P['mood']='happy';who(0,0,0,top=t,arms='down',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_smile.png');clear();P['mood']='happy';who(0,0,0,top=t,arms='up',hood=hd,**P);extra(n,kit2.RIGS[-1]);render(f'/home/claude/studio/spr/{n}_cheer.png')
    if n=='gary':
        clear();P['mood']='scared';who(0,0,0,top=t,arms='down',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G);eyes(G,.1,-.55);lids(G,.33);brow(G,.02,-.15);mouth(G,.8,.35);render('/home/claude/studio/spr/gary_sad.png');clear();who(0,0,0,top=t,arms='down',hood=hd,rot=math.pi,**P);render('/home/claude/studio/spr/gary_back.png')
        def phone(G):
            box(.02,-.62,.66,.2,.035,.36,mat('#15171f',.3),rot=(-.5,0,0),bev=.03).parent=G['e'];box(.02,-.597,.668,.17,.01,.31,mat('#bfe4ff',.4,emit=5),rot=(-.5,0,0),bev=.01).parent=G['e'];L=light('POINT',(.02,-.75,.98),(0,0,0),9,'#bfe4ff',.15)
        for nm,ex in(('gary_phone',(0,-.85,.55,.4)),('gary_typing',(0,-.85,.3,1.1))):
            clear();P['mood']='scared';who(0,0,0,top=t,arms='cross',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G);eyes(G,0,-.85);lids(G,.4 if nm=='gary_phone' else .2);brow(G,.03,-.1);mouth(G,.9,ex[3]);phone(G);render(f'/home/claude/studio/spr/{nm}.png')
        clear();P['mood']='scared';who(0,0,0,top=t,arms='cross',hood=hd,**P);G=kit2.RIGS[-1];extra(n,G);eyes(G,0,.9);lids(G,-.03);brow(G,.1,0);mouth(G,.7,1.1);phone(G);render('/home/claude/studio/spr/gary_up.png')
    print('N',n,flush=True)
