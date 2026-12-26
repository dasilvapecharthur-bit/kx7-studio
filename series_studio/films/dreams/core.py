import bpy,bmesh,math,numpy as np,random,os
from math import sin,cos,pi,sqrt,atan2,exp
from mathutils import Vector as V,Matrix,Quaternion
TX=os.path.dirname(os.path.abspath(__file__))+'/tex/'
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in c)
IM={}
def img(n,nc=True):
    if n not in IM:
        IM[n]=bpy.data.images.load(TX+n+'.png');
        if nc:IM[n].colorspace_settings.name='Non-Color'
    return IM[n]
MT={}
def mat(c,tex=None,ro=None,sc=1.,ns=1.,metal=0.,sheen=0.,sss=0.,emit=0.,coat=0.,var=0.,c2=None,name=None):
    """c hex colour, tex library name, sc repeats per unit"""
    k=(c,tex,ro,sc,ns,metal,sheen,sss,emit,coat,var,c2)
    if k in MT:return MT[k]
    m=bpy.data.materials.new(name or f'{tex}{c}');m.use_nodes=True;nt=m.node_tree;b=nt.nodes['Principled BSDF'];L=nt.links.new;N=nt.nodes.new
    col=lin(c);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=ro if ro is not None else .7;b.inputs['Metallic'].default_value=metal
    if sheen:b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.5
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.15
    if emit:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=emit
    if tex:
        uv=N('ShaderNodeUVMap');uv.uv_map='UV';mp=N('ShaderNodeVectorMath');mp.operation='SCALE';mp.inputs['Scale'].default_value=sc;L(uv.outputs[0],mp.inputs[0]);src=mp.outputs[0]
        a=N('ShaderNodeTexImage');a.image=img(tex+'_a',False);a.image.colorspace_settings.name='Non-Color';L(src,a.inputs[0])
        mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1.;mx.inputs[6].default_value=(*col,1);L(a.outputs[0],mx.inputs[7]);out=mx.outputs[2]
        if var or c2:
            oi=N('ShaderNodeObjectInfo');m2=N('ShaderNodeMix');m2.data_type='RGBA';m2.inputs[6].default_value=(*col,1);m2.inputs[7].default_value=(*lin(c2 or c),1);L(oi.outputs['Random'],m2.inputs[0]);L(m2.outputs[2],mx.inputs[6])
        L(out,b.inputs['Base Color'])
        nn=N('ShaderNodeTexImage');nn.image=img(tex+'_n');L(src,nn.inputs[0]);nm=N('ShaderNodeNormalMap');nm.uv_map='UV';nm.inputs['Strength'].default_value=ns;L(nn.outputs[0],nm.inputs['Color']);L(nm.outputs[0],b.inputs['Normal'])
        if ro is None:
            rr=N('ShaderNodeTexImage');rr.image=img(tex+'_r');L(src,rr.inputs[0]);L(rr.outputs[0],b.inputs['Roughness'])
    MT[k]=m;return m
def sg(x,p):return math.copysign(abs(x)**p,x)
# ---------- parts : (verts Nx3, faces list, uv per loop list)
def rbox(sx,sy,sz,r=.06,seg=3,uv=1.,cut=1):
    """rounded box centred on 0, uv in world units by face direction"""
    r=min(r,sx/2*.98,sy/2*.98,sz/2*.98);V_=[];F=[];U=[]
    for ax in range(3):
        for s in(-1,1):
            d=[sx,sy,sz];a,b=[(1,2),(0,2),(0,1)][ax];
            def ln(L):
                i=L/2-r;t=[-L/2+r*(1-cos(k/seg*pi/4)/cos(pi/4)*0-1+k/seg) for k in range(seg)];
                e=[-i-r*math.tan(pi/4*(1-k/seg)) for k in range(seg)];return e+list(np.linspace(-i,i,cut+1))+[-x for x in e[::-1]]
            A,B=ln(d[a]),ln(d[b]);o=len(V_)
            for y in B:
                for x in A:
                    p=[0,0,0];p[a]=x;p[b]=y;p[ax]=s*d[ax]/2;q=[max(-d[k]/2+r,min(d[k]/2-r,p[k])) for k in range(3)];v=np.array(p)-np.array(q);l=np.linalg.norm(v);V_.append(np.array(q)+v/l*r if l>1e-9 else np.array(p))
            n=len(A)
            for j in range(len(B)-1):
                for i in range(n-1):
                    f=[o+j*n+i,o+j*n+i+1,o+(j+1)*n+i+1,o+(j+1)*n+i];u=[(A[i],B[j]),(A[i+1],B[j]),(A[i+1],B[j+1]),(A[i],B[j+1])]
                    fl=(s>0)==(ax==1)
                    if fl:f=f[::-1];u=u[::-1]
                    F.append(f);U.append([(p*uv,q*uv) for p,q in u])
    return np.array(V_),F,U
def loft(R,nu=40,e=7.,cap=(1,1),uv=1.,sub=3):
    """rings (z,cx,cy,rx,ry[,e])"""
    R=[list(q)+([e] if len(q)<6 else []) for q in R];n=len(R);T=[i+j/sub for i in range(n-1) for j in range(sub)]+[n-1];R=np.array(R,float);V_=[];rows=[]
    for t in T:
        i=min(int(t),n-2);u=t-i;p0,p1,p2,p3=R[max(i-1,0)],R[i],R[i+1],R[min(i+2,n-1)];q=.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3);lo,hi=np.minimum(p1,p2),np.maximum(p1,p2);q=np.clip(q,lo,hi);rows.append(q)
    per=0;U1=[]
    for q in rows:
        z,cx,cy,rx,ry,ee=q
        for i in range(nu):a=2*pi*(i+.5)/nu;V_.append((cx+rx*sg(cos(a),2/ee),cy+ry*sg(sin(a),2/ee),z))
    V_=np.array(V_);q=rows[len(rows)//2];ring=V_[len(rows)//2*nu:(len(rows)//2+1)*nu];d=np.linalg.norm(np.roll(ring,-1,0)-ring,axis=1);cu=np.concatenate([[0],np.cumsum(d)]);F=[];U=[]
    ln=[0]
    for a,b in zip(rows,rows[1:]):ln.append(ln[-1]+sqrt((a[0]-b[0])**2+(a[3]-b[3])**2+(a[1]-b[1])**2+(a[2]-b[2])**2))
    up=rows[-1][0]>=rows[0][0]
    for j in range(len(rows)-1):
        for i in range(nu):
            k=(i+1)%nu;f=[j*nu+i,j*nu+k,(j+1)*nu+k,(j+1)*nu+i];u=[(cu[i],ln[j]),(cu[i+1],ln[j]),(cu[i+1],ln[j+1]),(cu[i],ln[j+1])]
            if not up:f=f[::-1];u=u[::-1]
            F.append(f);U.append([(a*uv,b*uv) for a,b in u])
    for c,j in((cap[0],0),(cap[1],len(rows)-1)):
        if c:
            f=[j*nu+i for i in range(nu)];f=f if (j>0)==up else f[::-1];F.append(f);U.append([(V_[i][0]*uv,V_[i][1]*uv) for i in f])
    return V_,F,U
def ball(r,seg=16,ring=10,s=(1,1,1)):
    R=[(-cos(pi*j/ring),sin(pi*j/ring)) for j in range(ring+1)];v=[(r*max(w,.001)*cos(2*pi*i/seg)*s[0],r*max(w,.001)*sin(2*pi*i/seg)*s[1],r*z*s[2]) for z,w in R for i in range(seg)]
    F=[[j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i] for j in range(ring) for i in range(seg)];U=[[(i/seg,j/ring),((i+1)/seg,j/ring),((i+1)/seg,(j+1)/ring),(i/seg,(j+1)/ring)] for j in range(ring) for i in range(seg)];return np.array(v),F,U
def tube(P,R_,nb=8,flat=1.,cen=None,res=4,uv=1.,groove=0.,cap=1):
    P=[V(p) for p in P];n=len(P);pts=[];rad=[]
    for i in range(n-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
        for j in range(res):u=j/res;pts.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3));w=u*u*(3-2*u);rad.append(R_[i]*(1-w)+R_[i+1]*w)
    pts.append(P[-1]);rad.append(R_[-1]);v=[];o=V((.13,.31,.95));L=0;ls=[]
    for i,(p,r) in enumerate(zip(pts,rad)):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();h=(p-V(cen)) if cen is not None else o;h=h-t*h.dot(t);h=h.normalized() if h.length>1e-4 else t.orthogonal().normalized();o=h;s=t.cross(h);L+=(p-pts[i-1]).length if i else 0;ls.append(L)
        for k in range(nb):a=2*pi*k/nb;g=1-groove*(k%2);v.append(p+s*(r*cos(a)*g)+h*(r*flat*sin(a)*g))
    m=len(pts);F=[];U=[];w=2*pi*max(rad)
    for j in range(m-1):
        for i in range(nb):F.append([j*nb+i,j*nb+(i+1)%nb,(j+1)*nb+(i+1)%nb,(j+1)*nb+i]);U.append([(ls[j]*uv,i/nb*w*uv),(ls[j]*uv,(i+1)/nb*w*uv),(ls[j+1]*uv,(i+1)/nb*w*uv),(ls[j+1]*uv,i/nb*w*uv)])
    if cap:
        for f in(list(range(nb))[::-1],list(range((m-1)*nb,m*nb))):F.append(f);U.append([(0,0)]*nb)
    return np.array([tuple(x) for x in v]),F,U
def tr(part,loc=(0,0,0),rot=(0,0,0),s=1.):
    v,F,U=part;M=(Matrix.Rotation(rot[2],3,'Z')@Matrix.Rotation(rot[1],3,'Y')@Matrix.Rotation(rot[0],3,'X'));sc=np.array(s if hasattr(s,'__len__') else (s,)*3);return (v*sc)@np.array(M).T+np.array(loc),F,U
class MB:
    """gathers parts in one mesh. w : bone name, or function(verts)->{bone:weights}"""
    def __init__(s):s.v=[];s.f=[];s.u=[];s.m=[];s.ms=[];s.n=0;s.w=[]
    def add(s,part,m,w=None,loc=None,rot=(0,0,0),sc=1.):
        if loc is not None or rot!=(0,0,0) or sc!=1.:part=tr(part,loc or (0,0,0),rot,sc)
        v,F,U=part;v=np.asarray(v,float)
        if m not in s.ms:s.ms.append(m)
        i=s.ms.index(m);s.f+=[[k+s.n for k in f] for f in F];s.u+=U;s.m+=[i]*len(F);s.w.append((s.n,len(v),w(v) if callable(w) else {w:np.ones(len(v))} if w else {}));s.v.append(v);s.n+=len(v);return s
    def mesh(s,name='m',smooth=True,sharp=None):
        me=bpy.data.meshes.new(name);vv=np.concatenate(s.v);nl=[len(f) for f in s.f];me.vertices.add(len(vv));me.vertices.foreach_set('co',vv.astype(np.float32).ravel());li=np.concatenate([np.array(f) for f in s.f]);me.loops.add(len(li));me.loops.foreach_set('vertex_index',li.astype(np.int32));me.polygons.add(len(s.f));st=np.concatenate([[0],np.cumsum(nl)[:-1]]);me.polygons.foreach_set('loop_start',st.astype(np.int32))
        me.polygons.foreach_set('material_index',np.array(s.m,np.int32));me.polygons.foreach_set('use_smooth',np.full(len(s.f),smooth));uv=me.uv_layers.new(name='UV');uv.data.foreach_set('uv',np.array([c for f in s.u for c in f],np.float32).ravel())
        for m in s.ms:me.materials.append(m)
        me.update();me.validate()
        if sharp:me.set_sharp_from_angle(angle=sharp)
        return me
    def obj(s,name='o',smooth=True,sharp=None,col=None):
        o=bpy.data.objects.new(name,s.mesh(name,smooth,sharp));(col or bpy.context.scene.collection).objects.link(o)
        for a,n,w in s.w:
            for b,x in w.items():
                g=o.vertex_groups.get(b) or o.vertex_groups.new(name=b);q=np.round(np.asarray(x)*32).astype(int)
                for k in np.unique(q):
                    if k>0:g.add((np.nonzero(q==k)[0]+a).tolist(),k/32,'REPLACE')
        return o
def inst(me,loc,rot=(0,0,0),s=1.,name='i'):
    o=bpy.data.objects.new(name,me);o.location=loc;o.rotation_euler=rot;o.scale=s if hasattr(s,'__len__') else (s,)*3;bpy.context.scene.collection.objects.link(o);return o
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MT.clear();IM.clear();import addon_utils;addon_utils.enable('cycles',default_set=True);bpy.context.scene.render.engine='CYCLES'
def setup(w=720,h=1280,spp=10,mb=False):
    s=bpy.context.scene;s.render.resolution_x=w;s.render.resolution_y=h;s.render.fps=30;c=s.cycles;c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=1;c.use_light_tree=False;c.denoising_prefilter='FAST';c.transmission_bounces=2;c.transparent_max_bounces=4;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=3.;c.blur_glossy=1.;s.render.use_persistent_data=True;s.render.use_motion_blur=mb;s.render.motion_blur_shutter=.45;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';return s
