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
def go(build,out,samples=64,maxe=3.4,ychunk=16):
    t=time.time();build()
    for cv in bpy.data.curves:
        if hasattr(cv,'body'):cv.resolution_u=2;cv.bevel_depth=0
    s=bpy.context.scene;[m.node_tree.nodes['Principled BSDF'].inputs['Metallic'].__setattr__('default_value',.22) for m in bpy.data.materials if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes and m.name.startswith(('metal','gold'))];bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
    obs=[o for o in s.objects if o.type in('MESH','CURVE','FONT') and not o.name.startswith('hz')];print('objets',len(obs),flush=True)
    mats=[];mi={};ch={}
    for o in obs:
        e=o.evaluated_get(dg);m=e.to_mesh();
        if m is None or not len(m.polygons):continue
        n=len(m.vertices);co=np.empty(n*3,np.float32);m.vertices.foreach_get('co',co);M=np.array(o.matrix_world);P=co.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        m.calc_loop_triangles();nt=len(m.loop_triangles);T=np.empty(nt*3,np.int32);m.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3)
        if np.linalg.det(M[:3,:3])<0:T=T[:,::-1]
        sm=np.empty(len(m.polygons),bool);m.polygons.foreach_get('use_smooth',sm);mt=o.material_slots[0].material if o.material_slots else None;k=mt.name if mt else ''
        if k not in mi:mi[k]=len(mats);mats.append(mt)
        flat=not sm[0];c='far' if P[:,1].mean()>66 or abs(P[:,0]).mean()>30 or P[:,1].mean()<-14 else int((P[:,1].mean()+16)//ychunk)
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
    for o,used in new:
        t1=time.time();bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o;bpy.ops.object.bake(type='COMBINED');m=o.data;n=len(m.vertices)
        a=np.empty(n*4,np.float32);m.color_attributes[0].data.foreach_get('color',a);C=a.reshape(-1,4)[:,:3];P=np.empty(n*3,np.float32);m.vertices.foreach_get('co',P);N=np.empty(n*3,np.float32);m.vertex_normals.foreach_get('vector',N);T=np.empty(len(m.loops),np.int32);m.loops.foreach_get('vertex_index',T);K=np.empty(len(m.polygons),np.int32);m.polygons.foreach_get('material_index',K)
        G=np.zeros(n,np.uint8);tb=np.array([{'metal':200,'gold':230,'paint':90}.get(next((q for q in('metal','gold','paint') if mats[u] and mats[u].name.startswith(q)),''),0) for u in used],np.uint8);G[T.reshape(-1,3)]=tb[K][:,None]
        with open(f'{out}/{o.name}.bin','wb') as f:np.array([n,len(T)],np.uint32).tofile(f);P.reshape(-1,3)[:,[0,2,1]].__mul__(np.array([1,1,-1],np.float32)).astype(np.float32).tofile(f);np.ascontiguousarray(C).astype(np.float16).tofile(f) ;(N.reshape(-1,3)[:,[0,2,1]]*[127,127,-127]).astype(np.int8).tofile(f);G.tofile(f);f.write(b'\0'*((-f.tell())%4));T.astype(np.uint32).tofile(f)
        print(o.name,n,'bake',round(time.time()-t1),'s',flush=True)
    import json;json.dump([o.name for o,_ in new],open(f'{out}/set.json','w'))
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
        world(elev=30,rot=-118,strength=1.0,sune=4.6,ang=1.6,sunc='#ffc79a',top='#3a3fa8',mid='#e07a9a',low='#ffc078')
    go(build,'/home/claude/fast',int(sys.argv[1]))
