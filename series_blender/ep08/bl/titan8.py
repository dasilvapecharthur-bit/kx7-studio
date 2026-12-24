# the one who carries the town : a gentle colossus of stone and moss. square like everybody here, made of rounded blocks
import sys;_A=sys.argv[1:];sys.argv=[sys.argv[0]]
_f=open('/home/claude/bl/folk7.py').read()
exec(_f[_f.index("import sys;ONLY"):_f.index("class Folk:")])
import numpy as np,json,bmesh
from mathutils import noise
from mathutils.bvhtree import BVHTree
def blk(bm,p,s,r=(0,0,0),b=.25):
    q=bmesh.new();bmesh.ops.create_cube(q,size=1);bmesh.ops.scale(q,vec=s,verts=q.verts);bmesh.ops.bevel(q,geom=q.edges[:],offset=min(s)*b,segments=5,profile=.5,affect='EDGES');bmesh.ops.transform(q,matrix=Matrix.Translation(p)@Euler(r).to_matrix().to_4x4(),verts=q.verts);m=bpy.data.meshes.new('t');q.to_mesh(m);q.free();bm.from_mesh(m)
def fuse(bm,vox,sm=6,disp=None):
    me=bpy.data.meshes.new('fu');bm.to_mesh(me);bm.free();o=ob(me,None);a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;b=o.modifiers.new('s','SMOOTH');b.factor=.5;b.iterations=sm;bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());nm=bpy.data.meshes.new_from_object(e);o.modifiers.clear();o.data=nm
    if disp:
        n=len(nm.vertices);co=np.empty(n*3,np.float32);nm.vertices.foreach_get('co',co);no=np.empty(n*3,np.float32);nm.vertex_normals.foreach_get('vector',no);co=co.reshape(-1,3);no=no.reshape(-1,3)
        d=np.array([disp(V(p),V(q)) for p,q in zip(co,no)],np.float32);nm.vertices.foreach_set('co',(co+no*d[:,None]).ravel());nm.update()
    nm.shade_smooth();return o
fb=lambda p,o=4:sum(noise.noise(p*(2.03**i)+V((i*7.1,0,0)))*.5**i for i in range(o))
def plates(p,s):# cracked stone plates : distance to the cell border
    d,_=noise.voronoi(p*s+V((fb(p*s*.7,2)*.35,)*3));return d[1]-d[0]
def rock(k=1.,sc=1.):
    def f(p,n):
        a=min(1,plates(p*.0+p,.095*sc)*3.2);b=min(1,plates(p,.27*sc)*3.);return k*(1.5*(a**.6-1)+.55*(b**.6-1)+1.1*fb(p*.10*sc,4))
    return f
def export(name,parts):
    # parts : name -> object ; one ambient occlusion for all
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.render.bake.target='VERTEX_COLORS';w=s.world or bpy.data.worlds.new('w');s.world=w;w.light_settings.distance=26
    f=open(f'/home/claude/fast/{name}.bin','wb');inf={}
    for k,o in parts.items():
        m=o.data;m.materials.clear();m.materials.append(mat('#ffffff'));m.color_attributes.new('ao','FLOAT_COLOR','POINT');bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='AO')
        n=len(m.vertices);A=np.empty(n*4,np.float32);m.color_attributes[0].data.foreach_get('color',A);A=A.reshape(-1,4)[:,0];P=np.empty(n*3,np.float32);m.vertices.foreach_get('co',P);N=np.empty(n*3,np.float32);m.vertex_normals.foreach_get('vector',N);M=np.array(o.matrix_world);P=P.reshape(-1,3)@M[:3,:3].T+M[:3,3];N=N.reshape(-1,3)@M[:3,:3].T;m.calc_loop_triangles();T=np.empty(len(m.loop_triangles)*3,np.int32);m.loop_triangles.foreach_get('vertices',T)
        inf[k]=dict(n=n,t=len(T),off=f.tell());P.astype(np.float32).tofile(f);N.astype(np.float32).tofile(f);A.astype(np.float32).tofile(f);T.astype(np.uint32).tofile(f);print(name,k,n,flush=True)
    json.dump(inf,open(f'/home/claude/fast/{name}.json','w'))
# ---- head : centre 0, face towards -y, 78 wide, 62 high. eyes at (+-24,-33,4), radius 11.5
EY=(24.5,-35,4.);ER=15.
def head():
    b=bmesh.new()
    blk(b,(0,4,8),(84,66,50),b=.30);blk(b,(0,-14,-14),(78,58,34),(.04,0,0),.36);blk(b,(0,-30,-20),(66,44,24),(.06,0,0),.42);blk(b,(0,-44,-13),(30,20,15),(.10,0,0),.42) # skull, cheeks, muzzle, nose
    blk(b,(0,10,33),(66,54,16),(-.05,0,0),.36);[blk(b,(q*26,-30,23.5),(34,18,10),(.10,q*.05,q*-.12),.42) for q in(-1,1)] # brow
    # long slabs like ears
    for q in(-1,1):blk(b,(q*47,8,8),(15,26,20),(0,q*.35,0),.36);blk(b,(q*55,10,-12),(12,24,34),(0,q*-.16,0),.36);blk(b,(q*57,11,-32),(10,18,20),(0,q*-.02,0),.40)
    r=random.Random(4)
    for x,y,h,w in((-24,14,9,13),(-8,22,14,12),(9,20,11,14),(24,16,8,12),(0,34,9,16),(-20,32,7,12),(20,33,8,12)):blk(b,(x,y,40+h/2-4),(w,w*.9,h),(r.uniform(-.14,.05),r.uniform(-.12,.12),r.uniform(-.3,.3)),.30)
    # sockets
    hd=fuse(b,.95,12)
    me=hd.data;n=len(me.vertices);co=np.empty(n*3,np.float32);me.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    for q in(-1,1):
        c=np.array([q*EY[0],EY[1]+2.0,EY[2]]);v=co-c;L=np.linalg.norm(v*np.array([1,1,1.]),axis=1);R0=ER+1.6;k=L<R0
        k2=(L<R0+9)&~k;ring=np.exp(-((L-R0-2.5)/3.2)**2)*(co[:,1]<-14)
        co[k]=c+v[k]/np.maximum(L[k],1e-3)[:,None]*R0*np.where(v[k][:,1:2]<0,1,1);co[k,1]=np.maximum(co[k,1],c[1]+np.sqrt(np.maximum(R0**2-(v[k][:,0]**2+v[k][:,2]**2),0)))
        co[:,1]-=ring*1.9
    # mouth line : a long soft groove
    x=co[:,0];z=co[:,2];mz=-24.5+5.2*(np.abs(x)/34)**2.0;g=np.exp(-((z-mz)/1.25)**2)*(co[:,1]<-18)*np.clip(1.15-(np.abs(x)/35)**6,0,1);co[:,1]+=g*3.4
    for q in(-1,1):d=np.sqrt(((x-q*8.5)/1.0)**2+((z+9.5)/.62)**2);co[:,1]+=np.exp(-(d/2.6)**2)*3.0*(co[:,1]<-42) # nostrils
    me.vertices.foreach_set('co',co.ravel());me.update();n0=np.empty(n*3,np.float32);me.vertex_normals.foreach_get('vector',n0);n0=n0.reshape(-1,3);F=rock(.95)
    sf=np.ones(n)
    for q in(-1,1):L=np.linalg.norm(co-np.array([q*EY[0],EY[1],EY[2]]),axis=1);sf*=np.clip((L-ER-1)/9,.10,1)
    sf*=np.where((np.abs(z-mz)<3)&(co[:,1]<-18),.4,1)
    d=np.array([F(V(p),None) for p in co],np.float32)*sf;co+=n0*d[:,None];me.vertices.foreach_set('co',co.ravel());me.update();return hd
def lid(up):# a shell just over the eye, rotates around x
    v=[];f=[];nu,nv=40,14
    for lay,R_ in((0,ER+1.9),(1,ER+.35)):
        for j in range(nv+1):
            e=(j/nv)*pi*.56
            for i in range(nu+1):
                a=-pi*.56+i/nu*pi*1.12;x=R_*sin(a);y=-R_*cos(a);p=V((x,y*cos(e),(1 if up else -1)*-y*sin(e)));rr=1+(.03*fb(p*.35,3) if lay==0 else 0);v.append(tuple(p*rr))
    W=nu+1;o=W*(nv+1)
    for j in range(nv):
        for i in range(nu):q=[j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i];f+=[tuple(q if up else q[::-1]),tuple((o+z for z in (q[::-1] if up else q)))]
    for i in range(nu):q=[i,o+i,o+i+1,i+1];f.append(tuple(q if up else q[::-1]))
    return ob(mesh('lid',v,f),None)
def eye():
    v=[];f=[];n,m=64,28
    for j in range(m+1):
        e=j/m*pi*.62
        for i in range(n):a=2*pi*i/n;v.append((ER*sin(e)*cos(a),-ER*cos(e),ER*sin(e)*sin(a)))
    for j in range(m):
        for i in range(n):f.append((j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n))
    f=[q[::-1] for q in f];return ob(mesh('eye',v,f),None)
def neck():# along z from 0 to 220, plates on top (+y)
    b=bmesh.new();n=15
    for i in range(n):t=i/(n-1);w=50+46*t**1.4;blk(b,(0,0,t*220),(w,w*.82,23),(0,0,0),.34);blk(b,(0,w*.38,t*220+4),(w*.42,w*.20,17),(.25,0,0),.3)
    return fuse(b,2.6,5,rock(1.9,.62))
def body():
    b=bmesh.new()
    blk(b,(0,10,-168),(372,452,92),b=.44);blk(b,(0,20,-128),(330,390,60),b=.44);blk(b,(0,10,-205),(280,360,70),b=.4)
    r=random.Random(9)
    for i in range(34):a=i*2*pi/34;R1=196+r.uniform(-6,10);blk(b,(R1*cos(a)*.93,12+R1*1.10*sin(a),-122+r.uniform(-10,8)),(r.uniform(26,46),r.uniform(26,44),r.uniform(22,50)),(r.uniform(-.25,.25),r.uniform(-.25,.25),a),.22)
    blk(b,(0,-206,-168),(120,90,76),(.0,0,0),.4);blk(b,(0,250,-178),(110,130,46),(.12,0,0),.42);blk(b,(0,330,-188),(62,110,26),(.14,0,0),.42)
    return fuse(b,5.2,5,rock(4.2,.30))
def fin():# spreads towards +x, hinge at 0
    b=bmesh.new()
    for i in range(9):t=i/8;blk(b,(18+t*190,26*t*t+10*t,-3*t),(40,112*(1-.62*t**1.6),26*(1-.72*t)+3),(0,0,.16*t),.36)
    for i in range(5):blk(b,(30+i*36,-38+i*6.5+i*i*1.2,8-i*1.4),(26,16,12),(.1,0,.2),.25)
    return fuse(b,3.6,6,rock(2.4,.40))
reset();T0=__import__('time').time()
export('titan',dict(head=head(),lidu=lid(1),lidd=lid(0),eye=eye(),neck=neck(),body=body(),fin=fin()));print('ok',round(__import__('time').time()-T0))
