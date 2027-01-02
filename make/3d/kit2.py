import bpy,math,random,sys
from mathutils import Vector,Euler,Matrix
R=random.Random(4)
def reset(w,h,samples,exp=0,look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=samples;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.adaptive_threshold=.02;c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.view_settings.view_transform='AgX'
    try:s.view_settings.look=look
    except Exception as e:print(e)
    s.view_settings.exposure=exp;W=bpy.data.worlds.new('w');s.world=W;W.use_nodes=True;return s
def world(col,st):
    b=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='BACKGROUND'];n=b[0] if b else None
    if n:n.inputs[0].default_value=(*lin(col),1);n.inputs[1].default_value=st
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)];return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v]
MC={}
def mat(col,rough=.5,sss=0,coat=0,sheen=0,bump=0,bscale=60,emit=0,metal=0,trans=0,kind='noise',alpha=1,col2=None,cs=6):
    k=(col,rough,sss,coat,sheen,bump,bscale,emit,metal,trans,kind,col2,cs)
    if k in MC and MC[k].name in bpy.data.materials:return MC[k]
    m=bpy.data.materials.new('m');m.use_nodes=True;N=m.node_tree;p=[n for n in N.nodes if n.type=='BSDF_PRINCIPLED'][0];I=p.inputs;I['Base Color'].default_value=(*lin(col),1);I['Roughness'].default_value=rough
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(1,.35,.2);I['Subsurface Scale'].default_value=.08
    if coat:I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12
    if sheen:I['Sheen Weight'].default_value=sheen;I['Sheen Roughness'].default_value=.4
    if emit:I['Emission Color'].default_value=(*lin(col),1);I['Emission Strength'].default_value=emit
    if metal:I['Metallic'].default_value=metal
    if trans:I['Transmission Weight'].default_value=trans
    if bump or col2:
        tc=N.nodes.new('ShaderNodeTexCoord')
    if bump:
        t=N.nodes.new('ShaderNodeTexNoise' if kind=='noise' else 'ShaderNodeTexWave' if kind=='wave' else 'ShaderNodeTexVoronoi');t.inputs['Scale'].default_value=bscale
        if kind=='wave':t.inputs['Distortion'].default_value=3;t.inputs['Detail'].default_value=3
        b=N.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.02;N.links.new(tc.outputs['Object'],t.inputs['Vector']);N.links.new(t.outputs['Distance'] if kind=='vor' else t.outputs[0] if kind!='wave' else t.outputs['Factor'] if 'Factor' in t.outputs else t.outputs[1],b.inputs['Height']);N.links.new(b.outputs[0],I['Normal'])
    if col2:
        w=N.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=cs;w.inputs['Distortion'].default_value=7;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=1.2;r=N.nodes.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*lin(col),1);r.inputs[7].default_value=(*lin(col2),1);N.links.new(tc.outputs['Object'],w.inputs['Vector']);N.links.new(w.outputs['Factor'] if 'Factor' in w.outputs else w.outputs[1],r.inputs[0]);N.links.new(r.outputs[2],I['Base Color'])
    MC[k]=m;return m
def fin(o,m,par=None,smooth=True):
    if m:o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    if par:o.parent=par
    return o
def ball(x,y,z,r,m,par=None,s=(1,1,1),rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=s;return fin(o,m,par)
def box(x,y,z,sx,sy,sz,m,par=None,bev=.03,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);b=o.modifiers.new('b','BEVEL');b.width=min(bev,sx*.45,sy*.45,sz*.45);b.segments=5;return fin(o,m,par)
def cyl(x,y,z,r,h,m,par=None,r2=None,bev=.015,rot=(0,0,0),v=64):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z),rotation=rot);o=bpy.context.object;b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE';b.angle_limit=.6;fin(o,m,par);return o
def torus(x,y,z,R1,r,m,par=None,rot=(0,0,0),s=(1,1,1)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R1,minor_radius=r,major_segments=72,minor_segments=20,location=(x,y,z),rotation=rot);o=bpy.context.object;o.scale=s;return fin(o,m,par)
def tube(pts,r,m,par=None,taper=None,cyc=False):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.use_fill_caps=True;c.resolution_u=16;s=c.splines.new('NURBS');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=(taper[i] if taper else 1)
    s.use_endpoint_u=True;s.order_u=min(4,len(pts));s.use_cyclic_u=cyc;o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def rod(p,q,r,m,par=None):
    o=tube([p,tuple((Vector(p)*2+Vector(q))/3),tuple((Vector(p)+Vector(q)*2)/3),q],r,m,par);ball(*p,r,m,par,seg=24);ball(*q,r,m,par,seg=24);return o
def lathe(prof,m,par=None,loc=(0,0,0),s=(1,1,1),seg=56):
    me=bpy.data.meshes.new('l');V=[];F=[];n=len(prof)
    for i in range(seg):
        a=i/seg*math.tau
        for r,z in prof:V.append((math.cos(a)*r,math.sin(a)*r,z))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1):F.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    me.from_pydata(V,[],F);o=bpy.data.objects.new('l',me);bpy.context.collection.objects.link(o);o.location=loc;o.scale=s
    b=o.modifiers.new('w','WELD');b.merge_threshold=.0005;d=o.modifiers.new('s','SUBSURF');d.levels=d.render_levels=2;return fin(o,m,par)
def meta(pts,m,par=None,res=.035,thr=.25):
    mb=bpy.data.metaballs.new('mb');mb.resolution=mb.render_resolution=res;mb.threshold=thr;o=bpy.data.objects.new('mb%d'%R.randrange(10**9),mb);bpy.context.collection.objects.link(o)
    for x,y,z,r in pts:e=mb.elements.new();e.co=(x,y,z);e.radius=r
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));bpy.data.objects.remove(o);n=bpy.data.objects.new('hair',me);bpy.context.collection.objects.link(n);me.materials.clear();d=n.modifiers.new('s','SMOOTH');d.iterations=6;d.factor=.5;return fin(n,m,par)
def light(kind,loc,to,power,col,size=1,spot=1,blend=.6):
    l=bpy.data.lights.new('l',kind);l.energy=power;l.color=lin(col);o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA':l.size=size
    else:l.shadow_soft_size=size
    if kind=='SPOT':l.spot_size=spot;l.spot_blend=blend
    return o
def cam(loc,to,lens=50,focus=None,f=2.8):
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if focus is not None:c.dof.use_dof=True;c.dof.focus_distance=(Vector(focus)-Vector(loc)).length;c.dof.aperture_fstop=f
    return o
def fog(loc,size,dens,col='#ffffff'):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.scale=size;m=bpy.data.materials.new('v');m.use_nodes=True;N=m.node_tree;[N.nodes.remove(n) for n in list(N.nodes) if n.type=='BSDF_PRINCIPLED'];v=N.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=dens;v.inputs['Color'].default_value=(*lin(col),1);v.inputs['Anisotropy'].default_value=.35;out=[n for n in N.nodes if n.type=='OUTPUT_MATERIAL'][0];N.links.new(v.outputs[0],out.inputs['Volume']);o.data.materials.append(m);return o
def text(t,loc,size,m,rot=(math.pi/2,0,0),ex=.01,par=None):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=size;c.extrude=ex;c.bevel_depth=ex*.4;c.align_x='CENTER';c.align_y='CENTER'
    import glob
    for g in ('/usr/share/fonts/**/DejaVuSans-Bold.ttf','/usr/share/fonts/**/*Bold.ttf'):
        f=glob.glob(g,recursive=True)
        if f:c.font=bpy.data.fonts.load(f[0]);break
    o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;c.materials.append(m)
    if par:o.parent=par
    return o
RIGS=[]
# ---------- the cast: big heads, big eyes, and noses that give you away ----------
def who(x,y,z=0,rot=0,skin='#e9a987',hair='#2a1a1c',cut='curly',top='#2f8f7a',nose=.2,mood='scared',look=(0,0),sc=1,tilt=0,arms='table',lip='#5a1620',hood=True,nod=0,fleck=False,glasses=False):
    e=bpy.data.objects.new('who',None);bpy.context.collection.objects.link(e);e.location=(x,y,z);e.rotation_euler=(0,0,rot);e.scale=(sc,)*3
    SK=mat(skin,.42,.28,.12,bump=.05,bscale=90);HR=mat(hair,.5,0,.15,.4,bump=.5 if cut!='curly' else .35,bscale=9 if cut!='curly' else 34,kind='wave' if cut!='curly' else 'noise');CL=mat(top,.85,0,0,.8,bump=.55,bscale=130,kind='vor');W=mat('#fbf7f0',.12,.1,.8);BK=mat('#0c0709',.08,0,1)
    lathe([(0,0),(.3,.0),(.4,.05),(.43,.25),(.4,.5),(.32,.72),(.22,.86),(.13,.94),(0,.96)],CL,e)
    if hood:
        torus(0,.03,.86,.235,.085,CL,e,rot=(.22,0,0),s=(1,1.05,.95))
        for s in(-1,1):rod((s*.085,-.262,.80),(s*.105,-.40,.55),.0125,mat('#efe6d8',.7),e);ball(s*.105,-.405,.53,.02,mat('#d9b25a',.3,metal=.8),e,seg=20)
    h=bpy.data.objects.new('head',None);bpy.context.collection.objects.link(h);h.parent=e;h.location=(0,0,1.34);h.rotation_euler=(nod,tilt,0)
    A=[ball(0,0,0,.5,None,None,s=(1,.9,.94),seg=64),ball(0,-.06,-.17,.42,None,None,s=(1.04,.88,.74),seg=56)];bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in A];bpy.context.view_layer.objects.active=A[0];bpy.ops.object.join();H0=A[0];bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);q=H0.modifiers.new('r','REMESH');q.mode='VOXEL';q.voxel_size=.018;q.use_smooth_shade=True;q=H0.modifiers.new('s','SMOOTH');q.iterations=28;q.factor=.6;fin(H0,SK,h)
    for s in(-1,1):ball(s*.49,.02,-.05,.11,SK,h,s=(.5,.9,1.15));ball(s*.525,-.015,-.05,.065,mat(skin,.5,.5),h,s=(.4,.8,1))
    # nose, the signature
    RG={'e':e,'h':h,'iris':[],'lids':[],'brow':[],'mouth':[]};e['x']=0;RIGS.append(RG)
    NS=mat(skin,.36,.45,.25);L=nose;RG['nose']=tube([(0,-.40,-.08),(0,-.43-L*.33,-.08),(0,-.43-L*.66,-.075+L*.03),(0,-.43-L,-.065+L*.09)],.085,NS,h,taper=[1.15,1,.95,1.02]);ball(0,-.43-L,-.065+L*.09,.092,mat(skin,.34,.6,.3),h);RG['tip']=bpy.context.object
    ew={'scared':1.1,'smug':.95,'calm':1,'angry':1,'happy':1}[mood]
    for s in(-1,1):
        cx,cy,cz=s*.185,-.365,.1;r=.158*ew;ball(cx,cy,cz,r,W,h,s=(1,.72,1.08),seg=56);gx,gz=look;d=Vector((gx*.55+s*-.05,-1,gz*.55)).normalized();pr={'scared':.30,'smug':.46,'calm':.44,'angry':.38,'happy':.47}[mood]
        for rr,mm,off in((pr+.17,mat({'#2a1a1c':'#5a3418'}.get(hair,'#3d6f8f'),.15,0,1),.80),(pr,BK,.90)):
            q=d.to_track_quat('-Y','Z').to_euler();RG['iris'].append((s,cx,cy,cz,r,off,ball(cx+d.x*r*off,cy+d.y*r*.72*off,cz+d.z*r*1.08*off,r*rr,mm,h,s=(1,.3,1),rot=q,seg=36)))
        # lids
        lo={'scared':-.62,'smug':.12,'calm':-.28,'angry':-.12,'happy':-.4}[mood];bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r*1.07,location=(cx,cy,cz));o=bpy.context.object;import bmesh;b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<-.3*r],context='VERTS');b.to_mesh(o.data);b.free();o.scale=(1,.74,1.08);lo-=.3;o.rotation_euler=(lo,0,{'angry':0,'scared':0}.get(mood,0));o.modifiers.new('s','SOLIDIFY').thickness=.014;fin(o,SK,h);RG['lids'].append(o)
        if mood=='angry':o.rotation_euler=(lo,s*.35,0)
        bz={'scared':.34,'smug':.27,'calm':.29,'angry':.235,'happy':.34}[mood];a={'scared':-.1,'smug':.02 if s>0 else .09,'calm':0,'angry':.09,'happy':-.02}[mood];be=bpy.data.objects.new('b',None);bpy.context.collection.objects.link(be);be.parent=h;be.location=(s*.18,-.42,bz);RG['brow'].append((s,be,bz));rod((s*-.1,-.035,-a*.9),(s*.105,.035,a*.6),.031,HR,be)
    if mood=='scared':RG['mouth']=[ball(0,-.445,-.315,.068,mat(lip,.3),h,s=(1.15,.45,.95)),ball(0,-.452,-.345,.045,mat('#d0606a',.4,.3),h,s=(1.1,.4,.6))]
    elif mood=='smug':tube([(-.13,-.435,-.27),(-.03,-.465,-.315),(.08,-.455,-.305),(.17,-.41,-.235)],.014,mat(lip,.5),h)
    elif mood=='happy':tube([(-.2,-.385,-.2),(-.11,-.45,-.315),(.11,-.45,-.315),(.2,-.385,-.2)],.02,mat(lip,.4),h)
    elif mood=='angry':tube([(-.12,-.43,-.315),(-.04,-.455,-.275),(.04,-.455,-.275),(.12,-.43,-.315)],.015,mat(lip,.5),h)
    else:tube([(-.1,-.44,-.28),(-.03,-.46,-.3),(.03,-.46,-.3),(.1,-.44,-.28)],.013,mat(lip,.5),h)
    for s in(-1,1):ball(s*.315,-.262,-.125,.1,mat('#e0705c',.6,.5),h,s=(1,.62,.66)) if not glasses else None
    if glasses:
        for s in(-1,1):torus(s*.19,-.49,.09,.165,.017,mat('#1b1620',.2,0,1),h,rot=(math.pi/2,0,0));rod((s*.35,-.47,.1),(s*.5,-.05,.05),.013,mat('#1b1620',.2),h)
        rod((-.03,-.505,.1),(.03,-.505,.1),.013,mat('#1b1620',.2),h)
    if cut=='curly':
        R=random.Random(7);P=[]
        for i in range(70):
            a=R.uniform(-.2,math.pi+.2);b=R.uniform(.05,1.45);r=.5;px,py,pz=math.cos(a)*math.cos(b)*r,math.sin(a)*math.cos(b)*r*.95+.06,math.sin(b)*r+.06;P.append((px*1.08,py,pz,R.uniform(.15,.2)))
        for i in range(9):t=-1+i/4;P.append((t*.4,-.27+abs(t)*.16,.37-abs(t)*.13+R.uniform(-.02,.03),.15))
        P+=[(sg*x,y,z,.17) for sg in(-1,1) for x,y,z in((.47,-.08,.2),(.52,.05,.08),(.44,-.12,.36),(.5,.16,-.06),(.3,-.2,.47))]
        for px,py,pz,r in P:ball(px,py,pz,r*.78,HR,h,seg=22)
        ball(0,.06,.08,.5,HR,h,s=(1,.95,.95))
    elif cut=='quiff':
        meta([(0,.1,.22,.62),(-.28,.05,.25,.4),(.28,.05,.25,.4),(0,-.18,.42,.38),(.14,-.3,.5,.34),(.27,-.3,.52,.26),(-.14,-.2,.45,.34),(.05,-.37,.56,.24),(.33,-.22,.44,.25),(-.32,-.08,.3,.28),(.18,-.42,.62,.17),(-.43,.0,.06,.2),(.43,.0,.06,.2)],HR,h,thr=.55)
    elif cut=='bob':
        P=[(0,.12,.16,.72),(0,-.15,.38,.42),(-.2,-.24,.34,.33),(.2,-.24,.34,.33),(-.33,-.18,.24,.28),(.33,-.18,.24,.28)]
        for s in(-1,1):P+=[(s*.45,.02,.05,.34),(s*.5,-.02,-.14,.33),(s*.52,-.06,-.32,.32),(s*.47,-.14,-.43,.22),(s*.42,.2,-.25,.36)]
        meta(P+[(0,.35,-.2,.5),(0,.33,-.35,.42)],HR,h,thr=.55)
    elif cut=='pony':
        P=[(0,.1,.2,.68),(0,-.2,.38,.36),(-.25,-.14,.34,.33),(.25,-.14,.34,.33),(-.42,0,.1,.22),(.42,0,.1,.22)];meta(P,HR,h,thr=.55);meta([(.1,.45,.5,.3),(.22,.62,.45,.3),(.33,.72,.28,.28),(.38,.74,.08,.22),(.36,.7,-.1,.14)],HR,h,thr=.5);torus(.08,.38,.47,.1,.035,mat('#e5484d',.5),h,rot=(1.0,.3,0))
    elif cut=='beanie':
        B=mat(top,.9,0,0,.8,bump=.9,bscale=22,kind='wave');lathe([(.0,.56),(.2,.53),(.38,.4),(.48,.2),(.505,.05)],B,h,loc=(0,.03,.07),s=(1,.95,1));torus(0,.02,.15,.475,.075,B,h,s=(1.0,.94,1.05),rot=(.1,0,0));ball(0,.04,.68,.13,B,h)
    HD=SK
    def hand(px,py,pz):
        ball(px,py,pz,.095,HD,e,s=(1,1.05,.85))
        for k in(-1,0,1):ball(px+k*.052,py-.075,pz-.01,.038,HD,e,seg=20)
    for s in(-1,1):
        if arms=='table':P=[(s*.3,.02,.68),(s*.52,-.1,.5),(s*.47,-.42,.42),(s*.26,-.62,.5)]
        elif arms=='up':P=[(s*.3,0,.68),(s*.56,-.12,.6),(s*.56,-.32,.82),(s*.42,-.42,.98)]
        elif arms=='cross':P=[(s*.3,0,.68),(s*.52,-.14,.5),(s*.28,-.42,.46),(s*-.12,-.46,.5)]
        else:P=[(s*.24,0,.64),(s*.47,-.02,.52),(s*.5,-.06,.3),(s*.46,-.1,.16)]
        tube(P,.105,CL,e,taper=[1.1,1.05,.95,.92]);torus(*[a for a in P[-1]],.085,.03,CL,e,rot=((Vector(P[-1])-Vector(P[-2])).to_track_quat('Z','Y').to_euler()));d=(Vector(P[-1])-Vector(P[-2])).normalized()*.08;q=Vector(P[-1])+d;hand(*q)
    return e
def post(a,b,bloom=.55,vig=.35,grain=3,warm=None):
    from PIL import Image,ImageFilter,ImageChops,ImageEnhance
    import numpy as np
    i=Image.open(a).convert('RGB');A=np.asarray(i).astype(float)/255;h,w=A.shape[:2];l=A.max(2,keepdims=True);br=Image.fromarray((np.clip((A-.62)/.38,0,1)*A*255).astype('uint8'));G=sum(np.asarray(br.filter(ImageFilter.GaussianBlur(w/d))).astype(float)/255 for d in(120,45,18))/2.2;O=1-(1-A)*(1-np.clip(G*bloom,0,1));y,x=np.mgrid[0:h,0:w];d=np.hypot((x-w/2)/(w*.62),(y-h/2)/(h*.72));O*=(1-vig*np.clip(d-.35,0,1)**1.5)[...,None];O+=np.random.default_rng(1).normal(0,grain/255,(h,w,1));Image.fromarray((np.clip(O,0,1)*255).astype('uint8')).save(b,quality=95)
def render(path):
    s=bpy.context.scene;s.render.filepath=path;s.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)
