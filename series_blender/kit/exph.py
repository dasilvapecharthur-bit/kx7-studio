import sys;sys.path.insert(0,'/home/claude/bl');from hero import *
import numpy as np,json
def exp_hero(h,name,out='/home/claude/fast'):
    s=bpy.context.scene;bpy.context.view_layer.update();G={'g':h.g,'b':h.b,'h':h.h,'a0':h.arm[0][0],'f0':h.arm[0][1],'a1':h.arm[1][0],'f1':h.arm[1][1],'l0':h.leg[0],'l1':h.leg[1]};inv={o:k for k,o in G.items()};pr={'g':None,'b':'g','h':'b','a0':'b','f0':'a0','a1':'b','f1':'a1','l0':'g','l1':'g'}
    dg=bpy.context.evaluated_depsgraph_get();parts={};face=None
    for o in list(s.objects):
        if o.type not in('MESH','CURVE'):continue
        p=o.parent
        while p and p not in inv:p=p.parent
        if not p:continue
        if o.type=='MESH' and o.data.name.startswith('f') and len(o.data.polygons)==1:face=list(o.matrix_world.translation-h.h.matrix_world.translation);continue
        if o.material_slots and o.material_slots[0].material.name.startswith('gl') and '#' not in o.material_slots[0].material.name:continue
        parts.setdefault(inv[p],[]).append(o)
    info={};f=open(f'{out}/{name}.bin','wb');s.render.engine='CYCLES';s.cycles.samples=64;s.render.bake.target='VERTEX_COLORS';w=bpy.data.worlds.new('w') if not s.world else s.world;s.world=w;w.light_settings.distance=1.6
    ms=[]
    for k,L in parts.items():
        Pa=[];Na=[];Ca=[];Ta=[];Wa=[];off=0;M0=np.array(G[k].matrix_world.inverted())
        for o in L:
            m=o.evaluated_get(dg).to_mesh();n=len(m.vertices);P=np.empty(n*3,np.float32);m.vertices.foreach_get('co',P);N=np.empty(n*3,np.float32);m.vertex_normals.foreach_get('vector',N);MW=np.array(o.matrix_world);P=P.reshape(-1,3);W=P@MW[:3,:3].T+MW[:3,3];M=M0@MW;NM=np.linalg.inv(M[:3,:3]).T;N=N.reshape(-1,3)@NM.T;N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;P=P@M[:3,:3].T+M[:3,3];m.calc_loop_triangles();T=np.empty(len(m.loop_triangles)*3,np.int32);m.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3)
            if np.linalg.det(MW[:3,:3])<0:T=T[:,::-1]
            mt=o.material_slots[0].material;nm=mt.name;c=lin('#'+nm.split('#')[1][:6]);kd=nm.split('#')[0];C=np.tile(np.array([c[0],c[1],c[2],{'emit':2.,'skin':.45,'fabric':.9,'leather':.42,'hair':.5,'gold':.2,'paint':.3,'metal':.3}.get(kd,.6)],np.float32),(n,1));Pa.append(P);Na.append(N);Ca.append(C);Ta.append(T+off);Wa.append(W);off+=n
        ms.append([k,*map(np.concatenate,(Pa,Na,Ca,Ta,Wa))])
    # ambient occlusion of the whole body in rest pose
    W=np.concatenate([q[5] for q in ms]);o=0;Ts=[]
    for q in ms:Ts.append(q[4]+o);o+=len(q[1])
    T=np.concatenate(Ts);[bpy.data.objects.remove(x) for L in parts.values() for x in L];m=mesh('ao',[],[]);m.vertices.add(len(W));m.vertices.foreach_set('co',W.astype(np.float32).ravel());m.loops.add(len(T)*3);m.loops.foreach_set('vertex_index',T.ravel().astype(np.int32));m.polygons.add(len(T));m.polygons.foreach_set('loop_start',np.arange(0,len(T)*3,3,dtype=np.int32));m.update(calc_edges=True);m.shade_smooth();ob_=ob(m,None);m.materials.append(mat('#ffffff'));m.color_attributes.new('ao','FLOAT_COLOR','POINT');bpy.ops.object.select_all(action='DESELECT');ob_.select_set(True);bpy.context.view_layer.objects.active=ob_;bpy.ops.object.bake(type='AO');A=np.empty(len(W)*4,np.float32);m.color_attributes[0].data.foreach_get('color',A);A=A.reshape(-1,4)[:,0];o=0
    for k,P,N,C,T,_ in ms:
        a=A[o:o+len(P)];o+=len(P);info[k]=dict(n=len(P),t=len(T)*3,off=f.tell());P.astype(np.float32).tofile(f);N.astype(np.float32).tofile(f);C.astype(np.float32).tofile(f);a.astype(np.float32).tofile(f);T.astype(np.uint32).tofile(f)
    js=dict(parts=info,parent=pr,rest={k:list(G[k].location)+list(G[k].rotation_euler) for k in G},face=face);json.dump(js,open(f'{out}/{name}.json','w'));print(name,sum(v['n'] for v in info.values()),'sommets')
KW=dict(hair='#7a3418');W_=sys.argv[1] if len(sys.argv)>1 else 'astro'
reset();exp_hero(helmet((0,0,0),0) if W_=='astro' else hero((0,0,0),0),W_)
O='/home/claude/fast/face_'
for n,k in dict(calm=dict(),blink=dict(eye='closed'),happy=dict(eye='closed',mouth='smile'),smile=dict(mouth='smile'),side=dict(eye='wide',mouth='flat',look=(1.3,.3),brow=-.3),wide=dict(eye='wide',mouth='flat',brow=-.5),angry=dict(eye='half',mouth='flat',brow=.8)).items():
    q=dict(mouth='smirk',**KW);q.update(k);face2(O+n+'.png',**q)
from PIL import Image,ImageDraw
for n,(w,h) in dict(open=(8,9),shout=(12,17),o=(5,7),teeth=(12,5)).items():
    face2(O+n+'.png',eye='wide' if n!='teeth' else 'half',mouth='none',brow={'open':-.2,'shout':-.7,'o':-.5,'teeth':.9}[n],**KW);im=Image.open(O+n+'.png').resize((2048,2048),Image.LANCZOS);d=ImageDraw.Draw(im);u=20.48;P=[((50+w*cos(a))*u,(70+(h*sin(a) if sin(a)>0 or n=='teeth' else h*.22*sin(a)))*u) for a in[2*pi*i/80 for i in range(80)]];d.polygon(P,fill=(46,12,16,255));mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).polygon(P,fill=255);ly=Image.new('RGBA',im.size,(0,0,0,0));q=ImageDraw.Draw(ly)
    if n=='teeth':
        q.rectangle((0,(70-h)*u,2048,(70+h)*u),fill=(250,247,240,255));q.line((0,70*u,2048,70*u),fill=(46,12,16,255),width=14);[q.line(((50+x)*u,60*u,(50+x)*u,80*u),fill=(46,12,16,255),width=10) for x in(-8,-4,0,4,8)]
    else:q.ellipse(((50-w*.7)*u,(70+h*.45)*u,(50+w*.7)*u,(70+h*1.6)*u),fill=(210,80,86,255));q.rectangle(((50-w)*u,(70-h*.3)*u,(50+w)*u,(70+h*.16)*u),fill=(250,247,240,255))
    im.paste(Image.composite(Image.alpha_composite(im,ly),im,mk));d=ImageDraw.Draw(im);d.line(P+[P[0]],fill=(26,16,18,255),width=30,joint='curve');im.resize((1024,1024),Image.LANCZOS).save(O+n+'.png')
