import sys,os;sys.path.insert(0,'/home/claude/studio');import kit2
from kit2 import *
COL=['#e5484d','#22a06b','#3b7bff','#f2a024','#9a55e0','#16a9bd','#ec5fa8','#8d9a2c']
LOOK=[dict(skin='#f0b795',hair='#8a4a22',cut='quiff'),dict(skin='#9a5a36',hair='#21161c',cut='curly'),dict(skin='#d99a6c',hair='#33241c',cut='beanie'),dict(skin='#f7cfb8',hair='#d2571e',cut='pony'),dict(skin='#edb48e',hair='#1b1a2b',cut='bob',glasses=True),dict(skin='#f5c9ab',hair='#e6bd5c',cut='curly'),dict(skin='#7a4428',hair='#ff8ac0',cut='quiff'),dict(skin='#c98a5e',hair='#2a1a1c',cut='beanie',glasses=True)]
def clear():
    for o in list(bpy.data.objects):
        if o.type not in('LIGHT','CAMERA'):bpy.data.objects.remove(o,do_unlink=True)
    for c in (bpy.data.meshes,bpy.data.curves,bpy.data.metaballs):
        for d in list(c):
            if d.users==0:c.remove(d)
    kit2.RIGS.clear()
def eyes(G,x,z):
    for sd,cx,cy,cz,r,off,o in G['iris']:
        d=Vector((x*.55+sd*.03,-1,z*.55)).normalized();o.location=(cx+d.x*r*off,cy+d.y*r*.72*off,cz+d.z*r*1.08*off);o.rotation_euler=d.to_track_quat('-Y','Z').to_euler()
def lids(G,v):
    for o in G['lids']:o.rotation_euler=(-.92+v*1.55,0,0)
def brow(G,dz,a=0):
    for sd,o,b in G['brow']:o.location.z=b+dz;o.rotation_euler=(0,sd*a,0)
def mouth(G,w,h):
    a,b=G['mouth'];a.scale=(1.15*w,.45,.95*h);b.scale=(1.1*w,.4,.6*h);b.location.z=-.315-.03*h
def nose(G,L,up=.12,wob=0):
    A=Vector((0,-.40,-.08));P=[A,A+Vector((0,-L/3,up*L*.1)),A+Vector((0,-L*2/3,up*L*.45+wob*.1)),A+Vector((0,-L,up*L+wob*.25))];N=G['nose'].data.splines[0].points
    for i,p in enumerate(P):N[i].co=(*p,1);N[i].radius=[1.15,1-.05*L,.95-.04*L,1.02][i]
    G['tip'].location=P[3]
def make(i,mood='scared',arms='down',rot=0,**k):
    L=dict(LOOK[i]);L.update(k);who(0,0,0,rot=rot,top=COL[i],mood=mood,arms=arms,hood=True,**L);return kit2.RIGS[-1]
def studio(w,h,spp,ow,cz,cx=0):
    kit2.MC.clear();s=reset(w,h,spp,exp=.45);s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.adaptive_threshold=.05;s.render.use_persistent_data=False;world('#8a7d8c',.55)
    light('AREA',(-2.6,-3.6,3.9),(0,0,1.2),210,'#ffd9b0',1.3);light('AREA',(3.4,-1.2,2.6),(0,0,1.2),120,'#ff9f78',1.2);light('AREA',(-2.4,2.4,3),(0,0,1.3),150,'#7fb0ff',1.4);light('AREA',(1.5,2.6,3.2),(0,0,1.4),90,'#ffe0c0',1)
    c=bpy.data.cameras.new('c');c.type='ORTHO' if 0 else 'PERSP';o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);D=11;c.sensor_width=36;c.lens=36*D/ow;o.location=(cx,-D,cz+.55);o.rotation_euler=(Vector((cx,0,cz))-o.location).to_track_quat('-Z','Y').to_euler();s.camera=o;return s
