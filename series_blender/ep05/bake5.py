# bakes the Blender light of a set into vertex colours, then exports it for the fast engine
import sys,time;sys.path.insert(0,'/home/claude/bl')
import kit
_rb=kit.rb
kit.rb=lambda w,d,h,b=.08,seg=3:_rb(w,d,h,b,1 if max(w,d,h)<1.2 else 2)
_cy=kit.cyl
def cy(p,r1,r2,h,m,r=(0,0,0),par=None,n=32,b=.03):return _cy(p,r1,r2,h,m,r,par,min(n,20 if r1>.5 else 10),b if r1>.3 else 0)
kit.cyl=cy;_sp=kit.sph;kit.sph=lambda p,s,m,r=(0,0,0),par=None,sub=3:_sp(p,s,m,r,par,min(sub,2));_to=kit.tor;kit.tor=lambda p,R,r_,m,r=(0,0,0),par=None,s=(1,1,1),n=40,q=14:_to(p,R,r_,m,r,par,s,20,7);_tu=kit.tube;kit.tube=lambda P,R,m,par=None,res=8,bev=6,p=(0,0,0),r=(0,0,0):_tu(P,R,m,par,min(res,4),2,p,r)
import numpy as np,sky;sky.CSUB=2
from sky import *
def go(build,out,night,samples=64,maxe=3.4,ychunk=16):
    t=time.time();build()
    for cv in bpy.data.curves:
        if hasattr(cv,'body'):cv.resolution_u=2;cv.bevel_depth=0
    cl=bpy.data.materials.get('cl');cl and cl.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].__setattr__('default_value',0)
    s=bpy.context.scene;[m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].__setattr__('default_value',.22) for m in bpy.data.materials if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes and m.name.startswith(('metal','gold'))];bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    obs=[o for o in s.objects if o.type in('MESH','CURVE','FONT') and not o.name.startswith(('hz','cl'))];print('objets',len(obs),flush=True)
    mats=[];mi={};ch={}
    for o in obs:
        e=o.evaluated_get(dg);m=e.to_mesh();
        if m is None or not len(m.polygons):continue
        n=len(m.vertices);co=np.empty(n*3,np.float32);m.vertices.foreach_get('co',co);M=np.array(o.matrix_world);P=co.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        m.calc_loop_triangles();nt=len(m.loop_triangles);T=np.empty(nt*3,np.int32);m.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3)
        if np.linalg.det(M[:3,:3])<0:T=T[:,::-1]
        sm=np.empty(len(m.polygons),bool);m.polygons.foreach_get('use_smooth',sm);mt=o.material_slots[0].material if o.material_slots else None;k=mt.name if mt else ''
        if k not in mi:mi[k]=len(mats);mats.append(mt)
        flat=not sm[0];c='room' if P[:,0].mean()<-150 else 'pier' if P[:,1].mean()<-10.4 and P[:,1].mean()>-90 and abs(P[:,0]).mean()<30 else 'far' if P[:,1].mean()>66 or abs(P[:,0]).mean()>30 or P[:,1].mean()<-14 else int((P[:,1].mean()+16)//ychunk)
        if flat:P=P[T].reshape(-1,3);T=np.arange(len(P)).reshape(-1,3)
        # split long edges
        for it in range(5):
            lim=maxe*(10 if c=='far' else 1);A,B,C=P[T[:,0]],P[T[:,1]],P[T[:,2]];L=np.stack([np.linalg.norm(A-B,axis=1),np.linalg.norm(B-C,axis=1),np.linalg.norm(C-A,axis=1)],1);w=L.argmax(1);bad=L.max(1)>lim
            if not bad.any():break
            Tb=T[bad];wb=w[bad];r=np.arange(len(Tb));a=Tb[r,wb];b=Tb[r,(wb+1)%3];d=Tb[r,(wb+2)%3];key=np.sort(np.stack([a,b],1),1);u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.reshape(-1);o0=len(P);P=np.concatenate([P,(P[u[:,0]]+P[u[:,1]])/2]);md=o0+inv
            # neighbours sharing the edge must split too : handled by next loops only if long, cracks are invisible on flat faces
            T=np.concatenate([T[~bad],np.stack([a,md,d],1),np.stack([md,b,d],1)])
        ch.setdefault(c,[]).append((P.astype(np.float32),T,mi[k]));e.to_mesh_clear()
    [bpy.data.objects.remove(o) for o in obs];nv=0;new=[]
    for c,L in ch.items():
        off=0;Ps=[];Ts=[];Ms=[]
        for P,T,k in L:Ps.append(P);Ts.append(T+off);Ms.append(np.full(len(T),k,np.int32));off+=len(P)
        P=np.concatenate(Ps);T=np.concatenate(Ts);K=np.concatenate(Ms);m=bpy.data.meshes.new(f'ch{c}');m.vertices.add(len(P));m.vertices.foreach_set('co',P.ravel());m.loops.add(len(T)*3);m.loops.foreach_set('vertex_index',T.ravel().astype(np.int32));m.polygons.add(len(T));m.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype=np.int32));used=np.unique(K);rm=np.zeros(len(mats),np.int32);rm[used]=np.arange(len(used));[m.materials.append(mats[u]) for u in used];m.polygons.foreach_set('material_index',rm[K]);m.update(calc_edges=True);m.shade_smooth();o=bpy.data.objects.new(f'ch{c}',m);s.collection.objects.link(o);m.color_attributes.new('bk','FLOAT_COLOR','POINT');m.color_attributes.active_color_index=0;new.append((o,used));nv+=len(P)
    new.sort(key=lambda q:q[0].name=='chfar')
    print({o.name:len(o.data.vertices) for o,_ in new});print('sommets',nv,'t',round(time.time()-t),flush=True)
    s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=samples;c.use_denoising=False;c.max_bounces=5;c.diffuse_bounces=4;c.sample_clamp_indirect=3;c.caustics_reflective=c.caustics_refractive=False;c.use_adaptive_sampling=False;s.render.use_persistent_data=True;b=s.render.bake;b.target='VERTEX_COLORS';b.use_pass_direct=b.use_pass_indirect=b.use_pass_diffuse=b.use_pass_emit=True;b.use_pass_glossy=b.use_pass_transmission=False
    st={}
    for ps in(0,1):
     if ps:night()
     for o,used in new:
        if not ps and o.name=='chroom':st[o.name]=None;continue
        t1=time.time();bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='COMBINED');m=o.data;n=len(m.vertices)
        a=np.empty(n*4,np.float32);m.color_attributes[0].data.foreach_get('color',a);C=a.reshape(-1,4)[:,:3];P=np.empty(n*3,np.float32);m.vertices.foreach_get('co',P);N=np.empty(n*3,np.float32);m.vertex_normals.foreach_get('vector',N);T=np.empty(len(m.loops),np.int32);m.loops.foreach_get('vertex_index',T);K=np.empty(len(m.polygons),np.int32);m.polygons.foreach_get('material_index',K)
        
        if not ps:st[o.name]=C.astype(np.float16);print(o.name,n,'jour',round(time.time()-t1),flush=True);continue
        G=np.zeros(n,np.uint8);tb=np.array([{'metal':200,'gold':230,'paint':90}.get(next((q for q in('metal','gold','paint') if mats[u] and mats[u].name.startswith(q)),''),0) for u in used],np.uint8);G[T.reshape(-1,3)]=tb[K][:,None]
        with open(f'{out}/{o.name}.bin','wb') as f:np.array([n,len(T)],np.uint32).tofile(f);P.reshape(-1,3)[:,[0,2,1]].__mul__(np.array([1,1,-1],np.float32)).astype(np.float32).tofile(f);np.ascontiguousarray(st[o.name] if st[o.name] is not None else C.astype(np.float16)).tofile(f);np.ascontiguousarray(C).astype(np.float16).tofile(f);(N.reshape(-1,3)[:,[0,2,1]]*[127,127,-127]).astype(np.int8).tofile(f);G.tofile(f);f.write(b'\0'*((-f.tell())%4));T.astype(np.uint32).tofile(f)
        print(o.name,n,'bake',round(time.time()-t1),'s',flush=True)
    import json;json.dump([o.name for o,_ in new],open(f'{out}/set.json','w'))
def helm(p,s,par=None,lit=1):
    g=E(p,(0,0,R.uniform(-.4,.4)),par,s);O=paint('#d8602a');W=paint('#ece8de');tor((0,0,.16),.80,.16,O,par=g);sph((0,.12,.95),(.98,.92,.95),W,par=g);sph((0,-.16,.95),(.84,.86,.80),mat('#ffb45a','emit',s=1.6) if lit else mat('#152030','paint',r=.05),par=g);[cyl((q*.98,.05,.95),.26,.22,.2,O,(0,q*pi/2,0),g) for q in(-1,1)]
def extra():
    # ---- pier over the void
    for j in range(11):
        for i in(-1,0,1):
            y=-12.2-j*3.3;box((i*2.4,y,-.14),(2.3,3.18,.28),mat(['#6a6f78','#7b7f86','#5c616b','#80786c'][(i*3+j*5)%4],'metal',r=.42),.06,(R.uniform(-.006,.006),0,R.uniform(-.01,.01)))
            for q in range(3):
                for w in range(5):box((i*2.4-.7+q*.65+(w%2)*.3,y-1.2+w*.6,.015),(.30,.075,.05),St(),.02,(0,0,.78 if (q+w)%2 else -.78))
    for e in(-1,1):
        box((e*3.85,-28,-.05),(.5,36.5,.6),Dk(),.06);[box((e*3.85,-11+j*-1.4,.28),(.5,.72,.05),Yl() if j%2 else Dk(),.01) for j in range(26)]
        for j in range(12):sph((e*3.4,-11.5-j*3.2,.10),(.13,.13,.10),mat('#46d8ff','emit',s=14),sub=2)
        for j in range(9):box((e*3.4,-12.5-j*4.2,-3.2),(.22,.22,6.2),Dk(),.03);box((e*3.4,-14.6-j*4.2,-3.2),(.18,.18,7.3),Dk(),.03,(.61*(-1)**j,0,0));box((0,-12.5-j*4.2,-6.2),(7,.24,.24),Dk(),.03)
        box((e*3.4,-28,-6.2),(.3,35,.3),Dk(),.03)
    rail((3.85,-11,.2),(3.85,-45.5,.2),None,2.3);rail((-3.85,-11,.2),(-3.85,-17,.2),None,2.3)
    # round platform at the end
    v=[];f=[];cyl((0,-52,-.2),8.4,8.4,.5,mat('#6a6f78','metal',r=.42),n=48,b=.06);cyl((0,-52,-1.1),7.8,5.2,1.5,Dk(),(pi,0,0),n=40);cyl((0,-52,-4.5),1.6,.6,6,St(),(pi,0,0),n=20);[tor((0,-52,.06),r_,.06,m) for r_,m in((7.9,Yl()),(5.2,mat('#e9e2d2','paint')),(5.5,mat('#e9e2d2','paint')))]
    text('H',(0,-52,.07),4.6,paint('#e9e2d2'),(0,0,0),None,.01)
    for k in range(28):
        a=k*2*pi/28;sph((8.05*cos(a),-52+8.05*sin(a),.12),(.15,.15,.12),mat('#46d8ff','emit',s=14),sub=2)
        if not(pi*1.18<a<pi*1.82 or pi*.36<a<pi*.64):cyl((7.9*cos(a),-52+7.9*sin(a),1.15),.06,.06,2.3,Yl(),n=10,b=0)
    for a0,a1 in((-.18*pi,.36*pi),(.64*pi,1.18*pi)):
        for z in(2.3,1.25):P=[(7.9*cos(a0+(a1-a0)*i/12),-52+7.9*sin(a0+(a1-a0)*i/12),z) for i in range(13)];tube(P,[.06]*13,Yl(),None,3)
    # seven helmets of the ones who never came back, on posts, lit from inside
    N7=['OKORO','LINH','BASTIAN','MAREK','ZOE','IDRIS','REED']
    for i,nm in enumerate(N7):
        y=-19.5-i*3.7;cyl((-3.75,y,1.1),.12,.10,2.2,Dk(),n=14);cyl((-3.75,y,2.25),.62,.62,.14,St(),n=24);helm((-3.75,y,2.32),.62);box((-3.40,y,1.45),(.10,1.5,.62),mat('#d8a03c','gold'),.04);text(nm,(-3.33,y,1.45),.40,Dk(),(pi/2,0,pi/2),None,.02);[cyl((-3.45+R.uniform(-.1,.25),y+k*.3-.3,.18),.07,.07,.3+.1*k,paint('#f4efe2'),n=10,b=0) for k in range(3)];[sph((-3.45,y+k*.3-.3,.44+.05*k),(.05,.05,.10),mat('#ffb040','emit',s=20),sub=1) for k in range(3)]
        if i<6:tube([(-3.75,y,1.9),(-3.75,y-1.85,1.5),(-3.75,y-3.7,1.9)],[.045]*3,mat('#c23a2c','fabric'),None,4)
    # arrivals board
    g=E((5.9,-47.6,0),(0,0,-.95));[cyl((q*1.9,0,2.6),.14,.14,5.2,Dk(),par=g,n=14) for q in(-1,1)];box((0,0,6.6),(6.4,.7,4.7),Dk(),.16,par=g);box((0,-.32,6.4),(5.9,.12,3.9),paint('#14171e'),.05,par=g);text('ARRIVALS',(0,-.45,8.0),.86,mat('#ffb02e','emit',s=8),(pi/2,0,0),g,.02)
    for i,(a,b) in enumerate((('MAREK','LATE'),('ZOE','LATE'),('IDRIS','LATE'),('REED','LATE'))):
        z=7.05-i*.72;box((0,-.40,z),(5.6,.05,.60),paint('#1d222c'),.03,par=g);o=text(a,(-1.4,-.46,z),.46,mat('#f4efe2','emit',s=2.2),(pi/2,0,0),g,.01);text(b,(1.7,-.46,z),.46,mat('#ff4030','emit',s=6),(pi/2,0,0),g,.01)
    for q in(-1,1):cyl((q*2.6,-.5,9.3),.18,.30,.5,Yl(),(pi/2+.5,0,0),g)
    # lamp post, bench, telescope, wind sock, boxes, gas
    for x,y in((3.4,-20),(3.4,-33)):cyl((x,y,3.6),.13,.10,7.2,Dk(),n=14);tube([(x,y,7.1),(x-.2,y,7.8),(x-1.2,y,7.9)],[.09]*3,Dk());cyl((x-1.4,y,7.75),.15,.55,.5,paint('#d8482f'),n=20);sph((x-1.4,y,7.45),(.32,.32,.28),mat('#ffd08a','emit',s=22),sub=2)
    cyl((-6.3,-55.4,3.6),.13,.10,7.2,Dk(),n=14);tube([(-6.3,-55.4,7.1),(-6.1,-55.4,7.8),(-5.1,-55.4,7.9)],[.09]*3,Dk());cyl((-4.9,-55.4,7.75),.15,.55,.5,paint('#d8482f'),n=20);sph((-4.9,-55.4,7.45),(.32,.32,.28),mat('#ffd08a','emit',s=26),sub=2)
    g=E((-5.6,-49.5,0),(0,0,.9));[box((0,q*.32,1.5),(3.6,.28,.14),mat('#8a5a34','wood'),.04,par=g) for q in(-1,0,1)];[box((0,.62,2.2+q*.4),(3.6,.12,.3),mat('#8a5a34','wood'),.04,par=g) for q in(0,1)];[box((q*1.5,.1,.75),(.16,1.1,1.5),Dk(),.03,par=g) for q in(-1,1)]
    g=E((5.6,-55.6,0),(0,0,-.5));[box((cos(a)*.5,sin(a)*.5,1.3),(.10,.10,2.8),Dk(),.02,(sin(a)*.35,-cos(a)*.35,0),g) for a in(0,2.09,4.18)];h=E((0,0,2.8),(.45,0,0),g);cyl((0,-.4,0),.36,.30,2.6,mat('#d8a03c','gold'),(pi/2,0,0),h,24);cyl((0,1.1,0),.2,.2,.7,Dk(),(pi/2,0,0),h,16);tor((0,-1.7,0),.36,.06,Dk(),(pi/2,0,0),h)
    for p,s,c in(((2.4,-13.4,.75),1.5,'#1f7a86'),((2.6,-15.1,.55),1.1,'#e8a321'),((2.5,-13.4,2.0),1.0,'#d8482f'),((6.4,-50.2,.6),1.1,'#2f5490')):box(p,(s,s,s),paint(c),.10,(0,0,.3));[box((p[0],p[1],p[2]+q*s*.36),(s*1.03,s*1.03,.1),Dk(),.02,(0,0,.3)) for q in(-1,1)]
    # his home, on stilts next to the pier, gangway
    container((14.6,-29,3.6),-pi/2,18.4,'#d8602a',5,sign=('REED',1.3,NEON[2]));container((15.0,-29,-4.4),-pi/2,18.4,'#2b3f66',6);[cyl((x,y,-14),.5,.5,20,Dk(),n=16) for x in(12,17.4) for y in(-36,-22)];box((7.2,-29,3.4),(7,2.4,.2),St(),.05);[rail((4.2,-29+e*1.1,3.5),(10.6,-29+e*1.1,3.5),None,1.8) for e in(-1,1)]
    for k in range(5):box((4.4,-29-1.8+k*-0.9,3.0-k*.7),(1.8,1.0,.16),St(),.04)
    dish((14.5,-26,13.0),1.6,.4,None);cyl((13,-34,14.5),.07,.04,6,Dk(),n=8,b=0);sph((13,-34,17.6),.18,mat('#ff3020','emit',s=20),sub=2)
    # neighbours floating a bit further
    container((-17,-20,-6),.35,12.2,'#17808a',31);container((-17.5,-20.5,2.1),.2,12.2,'#c8402a',32,sign=('LAST CALL',1.1,NEON[0]))
    # roof ledge where he waves
    box((-9.6,-10.8,40.75),(9,6.6,.4),St(),.06);rail((-14,-13.9,41),(-5.2,-13.9,41),None,1.4);cyl((-13.2,-11,43),.10,.08,5,Dk(),n=10);sph((-13.2,-11,45.6),(.3,.3,.3),mat('#ff5a8c','emit',s=16),sub=2)
    # ---- stage in the street, seen from -y
    box((0,38,.85),(13.6,7.4,1.7),mat('#3a2c50','wood'),.10);[box((-6+i*1.0,34.24,.85),(.86,.10,1.5),mat(['#d8482f','#f4efe2'][i%2],'fabric'),.03) for i in range(13)];box((0,33.3,.45),(4,1.6,.4),mat('#4a3a64','wood'),.06);box((0,28,.03),(3.4,11,.05),mat('#b8262a','fabric'),.02)
    for e in(-1,1):
        cyl((e*6.7,41,6.6),.30,.30,13.2,paint('#d8602a'),n=20);[sph((e*6.4,40.6,1.8+k*1.05),(.17,.17,.17),mat('#ffd79a','emit',s=12),sub=2) for k in range(11)];box((e*5.4,34.8,2.3),(1.1,1.0,1.2),Dk(),.08);cyl((e*5.4,34.35,2.4),.42,.42,.2,mat('#fff0d0','emit',s=10),(pi/2,0,0),n=20)
        cyl((e*5.6,36.2,3.0),.05,.05,2.8,mat('#d8a03c','gold'),n=8,b=0)
    box((0,41.1,12.6),(14.4,.5,3.0),Dk(),.12);text('WELCOME',(0,40.7,13.3),1.55,mat('#ffb02e','emit',s=8),(pi/2,0,0),None,.03);text('HOME, REED',(0,40.7,11.85),1.05,mat('#2fe6e0','emit',s=7),(pi/2,0,0),None,.03)
    N=14;v=[(-6.4+12.8*a/N,41.3+.35*sin(a*2.6),1.7+9.4*b/4) for a in range(N*3+1) for b in range(5)] if 0 else [(-6.4+12.8*a/42,41.3+.30*sin(a*1.15),1.7+9.5*b/4) for a in range(43) for b in range(5)];ob(mesh('cu',v,[(a*5+b,(a+1)*5+b,(a+1)*5+b+1,a*5+b+1) for a in range(42) for b in range(4)]),mat('#7a1f38','fabric'))
    box((4.2,36.2,2.9),(1.3,.9,2.4),mat('#8a5a34','wood'),.08);tube([(4.2,36.0,4.1),(4.2,35.7,4.7),(4.2,35.5,5.0)],[.05]*3,Dk());sph((4.2,35.45,5.1),(.17,.17,.2),St(),sub=2)
    for j in range(4):
        y=13+j*5.4;z=9.6;P=[(-8.6+17.2*u/16,y,z-1.1*4*(u/16)*(1-u/16)) for u in range(17)];tube(P,[.03]*17,mat('#d8d0c0','fabric'))
        for u in range(1,16):x,_,zz=P[u];ob(mesh('fl',[(x-.42,y,zz),(x+.42,y,zz),(x,y+.05,zz-1.0)],[(0,1,2)],False),mat(['#e84f3c','#f4efe4','#2f8f94','#f2b21c'][(u+j)%4],'fabric',var=0))
    # ---- dinner room (own chunk)
    X=-200;g=E((X,0,0));Wd=mat('#8a5a34','wood');Wl=mat('#2f6f74','paint')
    for i in range(12):box((-7+.6+i*1.18,0,-.12),(1.14,12,.24),mat(['#8a5a34','#7a4d2c','#96643c'][i%3],'wood'),.03,par=g)
    for i in range(15):
        x=-7+.5+i;box((x,6.05,1.5),(.96,.2,3.0),mat('#c8b48a','wood'),.05,par=g)
        if not(-3.2<x<1.2):box((x,6.05,5.7),(.99,.2,5.4),Wl,.05,par=g)
        else:box((x,6.05,3.3),(.99,.2,.6),Wl,.05,par=g);box((x,6.05,7.7),(.99,.2,1.4),Wl,.05,par=g)
    for e in(-1,1):[box((e*7.05,-5.5+i,4.2),(.2,.98,8.4),Wl,.05,par=g) for i in range(12)]
    box((0,0,8.5),(14.4,12.4,.3),mat('#e9e2d2','paint'),.05,par=g);[box((-7+i*2.8,0,8.2),(.35,12,.4),Wd,.05,par=g) for i in range(6)]
    for q in(-1,1):box((-1.0+q*2.35,5.85,5.3),(.3,.4,3.9),paint('#e9e2d2'),.06,par=g);box((-1,5.85,5.3+q*1.85),(5,.4,.3),paint('#e9e2d2'),.06,par=g);tube([(-1+q*2.2,5.6,7.3),(-1+q*2.0,5.5,5.4),(-1+q*2.5,5.55,3.4)],[.35,.28,.42],mat('#e0a04a','fabric'),g,6)
    box((-1,5.85,5.3),(.16,.2,3.6),paint('#e9e2d2'),.04,par=g);box((-1,5.5,3.35),(5.2,.8,.16),Wd,.04,par=g);plant((-2.6,5.4,3.45),g,.8);helm((.6,5.45,3.45),.36,g,0)
    # table, stools, plates
    box((0,.2,2.55),(6.6,3.4,.26),Wd,.09,par=g);[box((a*2.9,.2+b*1.3,1.25),(.34,.34,2.5),Wd,.05,par=g) for a in(-1,1) for b in(-1,1)]
    for a in(-1,1):
        cyl((a*1.9,.0,2.72),.80,.62,.10,paint('#f4efe2'),(pi,0,0),g,32);cyl((a*1.9,.0,2.76),.60,.66,.06,mat('#d8602a','paint'),par=g,n=28);[sph((a*1.9+cos(t)*.32,sin(t)*.3,2.84),(.15,.15,.12),mat('#7fae4a','fabric'),par=g,sub=2) for t in(0,1.6,3.2,4.6)];cyl((a*3.0,.9,2.95),.24,.20,.55,paint('#2fa0a8'),par=g,n=20);cyl((a*3.6,-.1,.95),.75,.75,.24,paint('#d8482f'),par=g,n=28);cyl((a*3.6,-.1,.45),.12,.12,.9,Dk(),par=g,n=12)
    cyl((0,.9,3.05),.42,.36,.75,paint('#d8482f'),par=g,n=24);tube([(0,.9,3.4),(.1,.9,3.7),(.0,.9,3.9)],[.05]*3,Dk(),g);box((.0,-.6,2.76),(1.1,.7,.16),mat('#c98a4a','wood'),.06,par=g)
    cyl((0,.2,7.3),.02,.02,2.2,Dk(),par=g,n=8,b=0);lathe([(.12,.7),(.3,.62),(1.0,0),(1.06,-.05)],paint('#d8482f'),(0,.2,5.8),par=g,n=32);sph((0,.2,5.85),(.34,.34,.34),mat('#ffd79a','emit',s=30),par=g,sub=2)
    # shelves, stove, fridge, drawings, photo
    for z in(4.6,6.2):box((4.6,5.6,z),(3.6,.9,.14),Wd,.04,par=g);[cyl((3.2+q*.55,5.6,z+.42),.18+.04*(q%2),.18,.5+.2*(q%3),paint(['#e84f3c','#f4efe4','#2f8f94','#f2b21c','#c86aa0'][(q+int(z))%5]),par=g,n=16) for q in range(6)]
    box((4.8,5.0,1.5),(3.4,1.8,3.0),paint('#e9e2d2'),.10,par=g);[cyl((4.1+q*1.3,4.9,3.05),.42,.42,.08,Dk(),par=g,n=20) for q in(0,1)];box((4.8,4.05,1.5),(2.6,.1,1.8),mat('#152030','paint',r=.06),.06,par=g);cyl((5.4,4.9,3.5),.42,.34,.8,mat('#d8a03c','gold'),par=g,n=24)
    box((-5.4,4.9,2.8),(2.4,2.0,5.6),paint('#2fa0a8'),.25,par=g);box((-4.7,3.85,3.4),(.1,.12,1.6),St(),.03,par=g)
    [box((-6.0+q*.55,3.86,3.2+.9*(q%2)),(.62,.03,.75),mat(['#f4efe4','#ffe08a','#bfe0f0'][q%3],'fabric'),.01,(0,.12*(-1)**q,0),g) for q in range(3)]
    for y,z,s,c in((2.5,5.2,1.5,'#d8a03c'),(-.2,5.6,1.1,'#d8602a'),(-2.2,4.9,1.3,'#d8a03c')):
        box((-6.88,y,z),(.14,s,s*1.25),mat(c,'wood'),.05,par=g);box((-6.79,y,z),(.05,s*.78,s*1.0),mat('#203a5a','fabric'),.02,par=g);sph((-6.77,y,z+.1*s),(.05,.24*s,.26*s),paint('#f0e8dc'),par=g,sub=2);box((-6.77,y,z-.30*s),(.05,.5*s,.35*s),paint('#d8602a'),.05,par=g)
    box((6.9,-1.5,3.0),(.25,3.2,6.0),paint('#d8602a'),.10,par=g);cyl((6.72,-1.5,4.4),.5,.5,.1,mat('#7ac8ff','emit',s=1.5),(0,pi/2,0),g,24);tor((6.70,-1.5,4.4),.55,.1,Dk(),(0,pi/2,0),g);cyl((0,.2,.02),3.9,3.9,.05,mat('#a8483c','fabric'),par=g,n=40)
    for q in range(5):tube([(-6+q*2.6,5.8,7.6),(-4.7+q*2.6,5.75,7.25),(-3.4+q*2.6,5.8,7.6)],[.02]*3,Dk(),g,4);sph((-4.7+q*2.6,5.75,7.15),(.12,.12,.15),mat(['#ffc25a','#ff5a8c','#46e0dc'][q%3],'emit',s=8),par=g,sub=1)
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    world(elev=38,rot=-60,strength=.34,sune=.55,ang=3,sunc='#9ab8ff',top='#141c66',mid='#4a2f9a',low='#a04a9a')
if __name__=='__main__':
    def build():
        reset();sky._c.clear();city();jet((3,112,46),(0,0,.35));[horn((3+sin(a)*5,112-7+abs(a)*1.5,96),a*.6,2.3) for a in(-1.,0.,1.)];jet((-52,175,34),(0,0,-.2),.8,'#dfe3e6','#1f7a86');crane((-16,74,20),.9,.95);crane((24,96,6),-.7,1.05)
        for i in range(16):
            x=R.choice([-1,1])*R.uniform(20,70);y=R.uniform(75,190)
            for lv in range(R.randint(2,6)):container((x+R.uniform(-2,2),y,lv*8.12-22),R.choice([0,pi/2,.2]),18.4,CC[(i+lv*2)%9],i*7+lv)
        for i in range(74):y=62+(i/74)**1.7*900;x=R.uniform(-1,1)*(60+y*.75);cloud((x,y,-44-R.uniform(0,10)+y*.012),R.uniform(.8,1.5)*(1+y/420),i,R.uniform(0,6))
        for i in range(90):a=R.uniform(0,6.28);q=30+R.random()**.7*330;cloud((q*cos(a),25+q*sin(a),-50-R.uniform(0,14)),R.uniform(1.,1.9),i,R.uniform(0,6),.6)
        # siren post, foreground
        g=E((2.9,-3.2,0),(0,0,-.25));box((0,0,.3),(1.5,1.5,.6),Dk(),.1,par=g);cyl((0,0,3.2),.24,.20,5.8,paint('#e9e2d2'),par=g,n=24);box((0,-.35,3.1),(1.15,.7,1.5),paint('#d8482f'),.14,par=g,seg=4);cyl((0,-.75,3.3),.32,.32,.2,Yl(),(pi/2,0,0),g);cyl((0,-.9,3.3),.24,.24,.16,mat('#ff3020','emit',s=3),(pi/2,0,0),g);text('ALARM',(0,-.73,2.62),.30,paint('#f4efe2'),(pi/2,0,0),g,.02);[horn((e*.25,-.1,6.2+(e>0)*.9),e*.75,.62,g) for e in(-1,1)];sph((0,0,7.9),.34,mat('#ff5a28','emit',s=9),par=g);cyl((0,0,7.5),.4,.4,.2,Dk(),par=g)
        for p,s,c in(((5.0,-1.6,.8),1.6,'#1f7a86'),((5.2,.4,.65),1.3,'#e8a321'),((5.0,-1.5,2.15),1.1,'#d8482f')):box(p,(s,s,s),paint(c),.10,(0,0,.2));[box((p[0],p[1],p[2]+q*s*.36),(s*1.03,s*1.03,.1),Dk(),.02,(0,0,.2)) for q in(-1,1)]
        for q in range(3):cyl((-5.3+q*.2,-1.2+q*2.2,1.15),.85,.85,2.3,paint(['#e06a2a','#3b5b8c','#e9e2d2'][q]),n=32,b=.08);[tor((-5.3+q*.2,-1.2+q*2.2,z),.87,.05,Dk()) for z in(.5,1.2,1.9)]
        extra()
        world(elev=30,rot=-118,strength=1.0,sune=4.6,ang=1.6,sunc='#ffc79a',top='#3a3fa8',mid='#e07a9a',low='#ffc078')
    go(build,'/home/claude/fast/s5',night,int(sys.argv[1]))
