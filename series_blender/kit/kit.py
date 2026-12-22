# Blender kit (Cycles CPU) for "In This Town" : bevelled blocky cast, rich sets, cinema light
import bpy,bmesh,math,random,os
from mathutils import Vector as V,Matrix,Euler,noise
pi=math.pi;sin=math.sin;cos=math.cos
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);global _m,_g;_m={};_g={}
_m={};_g={}
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)+(1,)
def mat(c,k='plaster',**o):
    key=(c,k,tuple(sorted(o.items())))
    if key in _m:return _m[key]
    m=bpy.data.materials.new(k+c);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n.get('Principled BSDF');S=lambda a,v:(b.inputs[a].default_value.__class__ and setattr(b.inputs[a],'default_value',v)) if a in b.inputs else None
    if k=='emit':S('Base Color',(0,0,0,1));S('Emission Color',lin(c));S('Emission Strength',o.get('s',4));_m[key]=m;return m
    P=dict(plaster=(.75,3.0,.14,.10,14),wood=(.55,2.2,.30,.20,10),stone=(.62,1.6,.30,.35,8),paint=(.38,2.5,.08,.05,20),fabric=(.88,5,.10,.12,90),skin=(.46,2,.04,.015,30),hair=(.42,3,.18,.10,30),metal=(.24,3,.16,.05,18),gold=(.22,3,.20,.05,16),leather=(.45,4,.18,.18,40),roof=(.60,1.3,.28,.25,9),scale=(.36,.5,.25,.3,3))[k]
    S('Roughness',o.get('r',P[0]));g=n.new('ShaderNodeNewGeometry');tc=n.new('ShaderNodeTexCoord');ob=n.new('ShaderNodeObjectInfo')
    ns=n.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=P[1];ns.inputs['Detail'].default_value=6;src=g.outputs['Position'] if k not in('skin','fabric','hair','leather') else tc.outputs['Object'];l.new(src,ns.inputs['Vector'])
    if k=='wood':
        mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,.7);l.new(src,mp.inputs['Vector']);l.new(mp.outputs[0],ns.inputs['Vector']);ns.inputs['Scale'].default_value=1.4
    mr=n.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=.7;mr.inputs['To Min'].default_value=1-P[2]*1.6;mr.inputs['To Max'].default_value=1+P[2];l.new(ns.outputs[0],mr.inputs['Value'])
    rm=n.new('ShaderNodeMapRange');v=o.get('var',.10);rm.inputs['To Min'].default_value=1-v;rm.inputs['To Max'].default_value=1+v;l.new(ob.outputs['Random'],rm.inputs['Value']);mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';l.new(mr.outputs[0],mu.inputs[0]);l.new(rm.outputs[0],mu.inputs[1])
    hs=n.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=lin(c);l.new(mu.outputs[0],hs.inputs['Value']);out=hs.outputs[0]
    if k in('plaster','paint','wood','stone','roof') : # worn light edges
        be=n.new('ShaderNodeBevel');be.samples=4;be.inputs['Radius'].default_value=.05;dt=n.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';l.new(be.outputs[0],dt.inputs[0]);l.new(g.outputs['Normal'],dt.inputs[1]);e=n.new('ShaderNodeMapRange');e.inputs['From Min'].default_value=.995;e.inputs['From Max'].default_value=.90;e.inputs['To Max'].default_value=.35;l.new(dt.outputs['Value'],e.inputs['Value']);mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(e.outputs[0],mx.inputs[0]);l.new(out,mx.inputs[6]);mx.inputs[7].default_value=(.75,.66,.52,1);out=mx.outputs[2]
    l.new(out,b.inputs['Base Color']);fn=n.new('ShaderNodeTexNoise');fn.inputs['Scale'].default_value=P[4];fn.inputs['Detail'].default_value=5;l.new(src,fn.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=P[3];bp.inputs['Distance'].default_value=.06;l.new(fn.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    if k in('metal','gold'):S('Metallic',1.)
    if k=='skin':S('Subsurface Weight',.18);S('Subsurface Radius',(.5,.2,.1));S('Subsurface Scale',.25)
    if k=='fabric':S('Sheen Weight',.35);S('Sheen Roughness',.4)
    if k in('paint','leather'):S('Coat Weight',.25);S('Coat Roughness',.2)
    if o.get('emi'):S('Emission Color',lin(c));S('Emission Strength',o['emi'])
    _m[key]=m;return m
COL=None
def link(ob,par=None):
    bpy.context.scene.collection.objects.link(ob)
    if par:ob.parent=par
    return ob
def E(p=(0,0,0),r=(0,0,0),par=None,s=1):
    o=bpy.data.objects.new('e',None);o.location=p;o.rotation_euler=r;o.scale=(s,)*3 if not isinstance(s,tuple) else s;return link(o,par)
def mesh(name,v,f,smooth=True):
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f);m.update()
    if smooth:m.shade_smooth()
    return m
def ob(me,m,p=(0,0,0),r=(0,0,0),par=None,s=(1,1,1)):
    o=bpy.data.objects.new(me.name,me);o.location=p;o.rotation_euler=r;o.scale=s if isinstance(s,(tuple,list)) else (s,)*3
    if m is not None:
        if not me.materials:me.materials.append(None)
        o.material_slots[0].link='OBJECT';o.material_slots[0].material=m
    return link(o,par)
def rb(w,d,h,b=.08,seg=3):
    k=('b',round(w,3),round(d,3),round(h,3),round(b,3),seg)
    if k in _g:return _g[k]
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(w,d,h),verts=bm.verts);b=min(b,w*.49,d*.49,h*.49);bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES',clamp_overlap=True);m=bpy.data.meshes.new('b');bm.to_mesh(m);bm.free();m.shade_smooth();_g[k]=m;return m
def box(p,s,m,b=.08,r=(0,0,0),par=None,seg=3):return ob(rb(*s,b,seg),m,p,r,par)
def cyl(p,r1,r2,h,m,r=(0,0,0),par=None,n=32,b=.03):
    k=('c',round(r1,3),round(r2,3),round(h,3),n,b)
    if k not in _g:
        bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r1,radius2=max(r2,.001),depth=h)
        if b:bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.9],offset=min(b,r1*.4,h*.4),segments=2,affect='EDGES',clamp_overlap=True)
        me=bpy.data.meshes.new('c');bm.to_mesh(me);bm.free();me.shade_smooth();_g[k]=me
    return ob(_g[k],m,p,r,par)
def sph(p,s,m,r=(0,0,0),par=None,sub=3):
    k=('s',sub)
    if k not in _g:
        bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);me=bpy.data.meshes.new('s');bm.to_mesh(me);bm.free();me.shade_smooth();_g[k]=me
    return ob(_g[k],m,p,r,par,s if isinstance(s,tuple) else (s,)*3)
def tor(p,R,r_,m,r=(0,0,0),par=None,s=(1,1,1),n=40,q=14):
    k=('t',round(R,3),round(r_,3),n)
    if k not in _g:
        v=[((R+r_*cos(b*2*pi/q))*cos(a*2*pi/n),(R+r_*cos(b*2*pi/q))*sin(a*2*pi/n),r_*sin(b*2*pi/q)) for a in range(n) for b in range(q)];f=[(a*q+b,((a+1)%n)*q+b,((a+1)%n)*q+(b+1)%q,a*q+(b+1)%q) for a in range(n) for b in range(q)];_g[k]=mesh('t',v,f)
    return ob(_g[k],m,p,r,par,s)
def lathe(pr,m,p=(0,0,0),r=(0,0,0),par=None,n=64):
    v=[(a*cos(i*2*pi/n),a*sin(i*2*pi/n),z) for a,z in pr for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)];return ob(mesh('l',v,f),m,p,r,par)
def tube(P,R,m,par=None,res=8,bev=6,p=(0,0,0),r=(0,0,0)):
    c=bpy.data.curves.new('cu','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=bev;c.resolution_u=res;c.use_fill_caps=True;s=c.splines.new('NURBS');s.points.add(len(P)-1);s.use_endpoint_u=True;s.order_u=4
    for q,a,w in zip(s.points,P,R):q.co=(*a,1);q.radius=w
    o=bpy.data.objects.new('cu',c);o.location=p;o.rotation_euler=r;c.materials.append(m);return link(o,par)
def text(s,p,size,m,r=(pi/2,0,0),par=None,ext=.04):
    c=bpy.data.curves.new('tx','FONT');c.body=s;c.size=size;c.extrude=ext;c.bevel_depth=.012;c.align_x='CENTER';c.align_y='CENTER';f='/home/claude/lake/cap.ttf';c.font=bpy.data.fonts.load(f,check_existing=True);o=bpy.data.objects.new('tx',c);o.location=p;o.rotation_euler=r;c.materials.append(m);return link(o,par)
# ---------- faces (own style : almond eyes with lids, drawn at 4x)
def face(path,skin='#e0a074',look=(0,0),eye='calm',mouth='smile',brow=0.,iris='#5a3a22',sweat=0):
    from PIL import Image,ImageDraw
    N=2048;im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im);u=N/100;ink=(38,20,16,255)
    def poly(P,c):d.polygon([(x*u,y*u) for x,y in P],fill=c)
    def ln(P,w,c=ink):
        P=[(x*u,y*u) for x,y in P];d.line(P,fill=c,width=int(w*u),joint='curve')
        for x,y in(P[0],P[-1]):d.ellipse((x-w*u/2,y-w*u/2,x+w*u/2,y+w*u/2),fill=c)
    op=dict(calm=.82,wide=1.35,half=.48,closed=0,scared=1.45)[eye]
    for s in(-1,1):
        X,Y=50+s*19,46;W_,H_=11.5,8.6*op;up=[(X+W_*cos(a)*1.0,Y-(H_*sin(a)**.8)*(1.0+.10*s*cos(a))) for a in[pi*i/40 for i in range(41)]];dn=[(X+W_*cos(a),Y+H_*.72*sin(a)) for a in[pi*i/40 for i in range(41)]]
        if eye=='closed':ln([(X-W_+2*W_*i/20,Y+4*sin(pi*i/20)) for i in range(21)],2.4);continue
        poly(up+dn[::-1],(252,249,242,255));msk=Image.new('L',(N,N),0);ImageDraw.Draw(msk).polygon([(x*u,y*u) for x,y in up+dn[::-1]],fill=255);ly=Image.new('RGBA',(N,N),(0,0,0,0));q=ImageDraw.Draw(ly);ix,iy=X+look[0]*4.2,Y-look[1]*3;R=6.2 if eye!='scared' else 4.0
        c=tuple(int(iris[i:i+2],16) for i in(1,3,5))
        q.ellipse(((ix-R)*u,(iy-R)*u,(ix+R)*u,(iy+R)*u),fill=tuple(int(z*.55) for z in c)+(255,));q.ellipse(((ix-R*.82)*u,(iy-R*.82)*u,(ix+R*.82)*u,(iy+R*.82)*u),fill=c+(255,));q.pieslice(((ix-R*.8)*u,(iy-R*.8)*u,(ix+R*.8)*u,(iy+R*.8)*u),20,160,fill=tuple(min(255,int(z*1.45+18)) for z in c)+(255,));q.ellipse(((ix-R*.45)*u,(iy-R*.45)*u,(ix+R*.45)*u,(iy+R*.45)*u),fill=(14,8,8,255));q.ellipse(((ix+R*.12)*u,(iy-R*.68)*u,(ix+R*.62)*u,(iy-R*.18)*u),fill=(255,255,255,255));q.ellipse(((ix-R*.55)*u,(iy+R*.25)*u,(ix-R*.28)*u,(iy+R*.52)*u),fill=(255,255,255,190))
        for i in range(12):q.line([((X-14)*u,(Y-H_*1.05+i*.22)*u),((X+14)*u,(Y-H_*1.05+i*.22)*u)],fill=(60,30,30,max(0,60-i*5)),width=int(.25*u))
        im.paste(Image.composite(Image.alpha_composite(im,ly),im,msk));d=ImageDraw.Draw(im);ln(up,2.5);ln(dn[8:-8],.9,(38,20,16,170));o=up[0] if s>0 else up[-1];ln([o,(o[0]+s*2.6,o[1]-2.2)],1.8)
        by=Y-H_-8.2;ln([(X-s*9.5+s*19*i/14,by+brow*4.5*(1-2*i/14)*(1)-3.0*sin(pi*i/14)) for i in range(15)],3.7)
    if mouth=='smile':ln([(39+22*i/20,71+4.6*sin(pi*i/20)) for i in range(21)],2.2)
    elif mouth=='flat':ln([(42,73),(58,73)],2.2)
    elif mouth=='smirk':ln([(42+18*i/20,74-3.4*(i/20)**2+1.5*sin(pi*i/20)) for i in range(21)],2.2)
    elif mouth in('open','shout','o'):
        w,h=dict(open=(11,11),shout=(14,19),o=(6,8))[mouth];P=[(50+w*cos(a),69+(h*sin(a) if sin(a)>0 else h*.22*sin(a))) for a in[2*pi*i/60 for i in range(60)]];poly(P,(58,14,18,255));msk=Image.new('L',(N,N),0);ImageDraw.Draw(msk).polygon([(x*u,y*u) for x,y in P],fill=255);ly=Image.new('RGBA',(N,N),(0,0,0,0));q=ImageDraw.Draw(ly);q.ellipse(((50-w*.7)*u,(69+h*.45)*u,(50+w*.7)*u,(69+h*1.5)*u),fill=(214,84,88,255));q.rectangle(((50-w)*u,(69-h*.3)*u,(50+w)*u,(69+h*.16)*u),fill=(252,249,242,255));im.paste(Image.composite(Image.alpha_composite(im,ly),im,msk));d=ImageDraw.Draw(im);ln(P+[P[0]],1.5)
    im=im.resize((1024,1024),Image.LANCZOS);im.save(path);return path
def facemat(path):
    m=bpy.data.materials.new('face');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(path,check_existing=False);l.new(t.outputs[0],b.inputs['Base Color']);l.new(t.outputs[1],b.inputs['Alpha']);b.inputs['Roughness'].default_value=.32;return m
class Person:
    """origin at feet, faces -Y. 1 unit ~ 1/5.4 of a person"""
    def __init__(s,p=(0,0,0),rz=0,sc=1.,skin='#e0a074',coat='#2c4a72',trim='#d8a43c',pants='#4a3a34',boot='#5a3524',face_='f0.png',hair='#4a2616',**k):
        g=s.g=E(p,(0,0,rz),None,sc);C=mat(coat,'fabric',var=0);Tm=mat(trim,'gold',var=0);Pn=mat(pants,'fabric',var=0);Bt=mat(boot,'leather',var=0);Sk=mat(skin,'skin',var=0)
        s.body=E((0,0,2),(0,0,0),g);b=s.body;box((0,0,1.0),(1.98,1.06,2.0),C,.16,par=b,seg=5);box((0,-.02,.02),(2.1,1.2,.42),C,.12,par=b,seg=4);box((0,-.03,.42),(2.06,1.16,.22),mat('#3a2218','leather',var=0),.05,par=b);box((0,-.63,.42),(.42,.08,.34),Tm,.04,par=b)
        box((.0,-.55,1.15),(.10,.06,1.5),mat('#1c3252','fabric',var=0),.03,par=b)
        for i in range(4):
            for q in(-1,1):cyl((q*.42,-.56,.85+i*.34),.085,.085,.07,Tm,(pi/2,0,0),b,20,.02)
            tube([(-.42,-.575,.85+i*.34),(0,-.60,.82+i*.34),(.42,-.575,.85+i*.34)],[.022]*3,Tm,b)
        for q in(-1,1):box((q*.98,0,1.92),(.5,1.0,.14),Tm,.05,par=b)
        s.head=E((0,0,2.02),(0,0,0),b);h=s.head;box((0,0,.72),(1.42,1.30,1.36),Sk,.26,par=h,seg=7);s.fm=ob(mesh('f',[(-.66,0,-.66),(.66,0,-.66),(.66,0,.66),(-.66,0,.66)],[(0,1,2,3)]),facemat(face_),(0,-.657,.74),(0,0,0),h);uv=s.fm.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        box((0,-.70,.62),(.24,.20,.20),Sk,.09,par=h,seg=5)
        for q in(-1,1):box((q*.75,.02,.68),(.16,.32,.38),Sk,.07,par=h,seg=4)
        H=mat(hair,'hair',var=0);r=random.Random(4);sph((0,.10,1.20),(.80,.76,.50),H,par=h,sub=4)
        for i in range(64):
            a=r.uniform(-pi,pi);e=r.uniform(.05,1.45);n=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
            if n.y<-.35 and n.z<.55:continue
            q=V((n.x*.74,n.y*.70+.10,n.z*.46+1.20));d=(n*.9+V((.35,.10,.25))).normalized();L=r.uniform(.38,.62);side=V((r.uniform(-.3,.3),r.uniform(-.2,.2),.1));tube([q-n*.12,q+d*L*.45+side*.1,q+d*L*.8+V((.16,.05,.02))+side*.3,q+d*L+V((.30,.08,-.12))+side*.4],[.20,.19,.12,.012],H,h,6,5)
        for i in range(8):
            x=-.62+i*.177;tube([(x,-.45,1.36),(x+.04,-.72,1.42),(x+.14,-.80,1.26),(x+.22,-.76,1.08+.06*sin(i*2.1))],[.17,.17,.12,.012],H,h,6,5)
        G=mat('#6a4226','leather',var=0);tor((0,.03,1.16),.80,.075,G,(-.16,0,0),h,(1,.95,1))
        for q in(-1,1):tor((q*.33,-.80,1.36),.25,.075,Tm,(pi/2-.32,0,0),h);sph((q*.33,-.79,1.355),(.24,.07,.24),mat('#8fc6d8','paint',r=.04),(-.32,0,0),h)
        S=mat('#c23a2c','fabric',var=0);tor((0,0,2.06),.62,.21,S,(.06,0,0),b,(1.12,.9,1));tor((0,-.03,1.92),.66,.17,S,(-.05,.05,0),b,(1.12,.92,1));s.scarf=(S,b)
        s.arm=[];s.leg=[]
        for q in(-1,1):
            a=E((q*1.42,0,1.78),(0,0,0),b);box((0,0,-.46),(.86,.90,1.30),C,.17,par=a,seg=5);box((0,0,-1.10),(.98,1.02,.36),mat('#1c3252','fabric',var=0),.10,par=a,seg=4);box((0,0,-.95),(1.0,1.04,.07),Tm,.03,par=a);Gl=mat('#7a4a2a','leather',var=0);box((0,-.02,-1.52),(.70,.72,.54),Gl,.18,par=a,seg=5)
            for i in range(3):box((q*(-.0)+(i-1)*.22,-.16,-1.78),(.20,.40,.26),Gl,.09,par=a,seg=4)
            box((-q*.38,-.2,-1.52),(.20,.34,.24),Gl,.09,par=a,seg=4);s.arm.append(a)
            f=E((q*.52,0,2.0),(0,0,0),g);box((0,0,-.62),(.92,.94,1.30),Pn,.14,par=f,seg=4);box((0,0,-1.42),(1.0,1.02,.72),Bt,.14,par=f,seg=4);box((0,-.18,-1.80),(1.02,1.42,.40),Bt,.15,par=f,seg=5);box((0,-.18,-1.96),(1.08,1.48,.12),mat('#2a1a14','leather',var=0),.04,par=f);tor((0,0,-1.12),.52,.05,Tm,(0,0,0),f,(1,1,1));s.leg.append(f)
    def pose(s,al=(0,0),ar=(0,0),ll=0,lr=0,h=(0,0,0),b=(0,0,0)):
        s.arm[0].rotation_euler=(al[0],al[1],0);s.arm[1].rotation_euler=(ar[0],-ar[1],0);s.leg[0].rotation_euler=(ll,0,0);s.leg[1].rotation_euler=(lr,0,0);s.head.rotation_euler=h;s.body.rotation_euler=b;return s
def render(path,w=540,h=960,spp=48,cam=((0,-16,4),(0,0,4)),lens=35,fst=2.0,focus=12,roll=0,exp=0.):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=6;c.volume_bounces=0;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4;s.render.use_persistent_data=True
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.resolution_percentage=100;s.render.filepath=path;s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp
    cd=bpy.data.cameras.new('cam');co=link(bpy.data.objects.new('cam',cd));co.location=cam[0];co.rotation_euler=(V(cam[1])-V(cam[0])).to_track_quat('-Z','Y').to_euler();co.rotation_euler.rotate_axis('Z',roll);cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=lens;cd.dof.use_dof=True;cd.dof.focus_distance=focus;cd.dof.aperture_fstop=fst;cd.clip_end=4000;s.camera=co
    import time;t=time.time();bpy.ops.render.render(write_still=True);print('RENDER',round(time.time()-t,1),'s');return co
def world(elev=14,rot=0,strength=.16,sunc='#ffd2a0',sune=4.5,ang=2.2,top='#3f74b8',mid='#a9c4dc',low='#ffd9a8'):
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;bg=n['Background'];tc=n.new('ShaderNodeTexCoord');sx=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],sx.inputs[0]);cr=n.new('ShaderNodeValToRGB');l.new(sx.outputs[2],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=0;e[0].color=lin(low);e[1].position=.75;e[1].color=lin(top);q=e.new(.22);q.color=lin(mid);l.new(cr.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=strength
    d=bpy.data.lights.new('sun','SUN');d.energy=sune;d.angle=math.radians(ang);d.color=lin(sunc)[:3];o=link(bpy.data.objects.new('sun',d));a=math.radians(rot);el=math.radians(elev);o.rotation_euler=(-V((cos(a)*cos(el),sin(a)*cos(el),sin(el)))).to_track_quat('-Z','Y').to_euler();return o
def area(p,to,size,e,c='#ffffff'):
    d=bpy.data.lights.new('a','AREA');d.energy=e;d.size=size;d.color=lin(c)[:3];o=link(bpy.data.objects.new('a',d));o.location=p;o.rotation_euler=(V(to)-V(p)).to_track_quat('-Z','Y').to_euler();return o
