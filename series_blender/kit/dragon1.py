import sys;sys.path.insert(0,'.');from kit import *
reset();R=random.Random(7)
PAL=[('#d9694c','#f3e3c8','#2f6f78'),('#e8b25a','#fff0d6','#8a3b34'),('#6fa3a0','#f4ead4','#b5503c'),('#e4a7a0','#fff2e2','#3f5f86'),('#c9d0c2','#fff6e6','#a8482f'),('#8f86b0','#f3e8dc','#d09a3c')]
def house(x,y,rz,w,h,i,z0=0):
    c,t,s=PAL[i%6];g=E((x,y,z0),(0,0,rz));C=mat(c,'plaster');T_=mat(t,'paint');S_=mat(s,'paint');St=mat('#9a8a7c','stone');Wd=mat('#7a4e30','wood');d=8.6;fr=-d/2;box((0,0,h/2),(w,d,h),C,.18,par=g);
    for k in range(int(w/1.1)+1):
        for q in range(2):box((-w/2+k*1.1+(q%2)*.4,fr-.10,.35+q*.62),(1.02,.42,.58),St,.09,(0,0,R.uniform(-.02,.02)),g)
    for e in(-1,1):
        for q in range(int(h/1.3)):box((e*(w/2-.1),fr-.05,.8+q*1.3),(.62 if q%2 else .9,.36,1.08),mat('#c8b6a0','stone'),.08,par=g)
    nf=int((h-5.6)//4.4);nw=2 if w<9 else 3
    for f in range(nf+1):
        z=5.6+f*4.4;box((0,fr-.12,z),(w+.4,.5,.38),T_,.1,par=g);
        if f==nf:break
        for q in range(nw):
            X=(q-(nw-1)/2)*w/nw*.94;Z=z+2.35;lit=(i*5+f*3+q*7)%4==0;box((X,fr+.02,Z),(1.75,.30,2.6),mat('#ffcf85','emit',s=2.6) if lit else mat('#33485c','paint',r=.08),.04,par=g)
            for e in(-1,1):
                box((X+e*.98,fr-.16,Z),(.26,.36,2.95),T_,.06,par=g);v=E((X+e*1.18,fr-.24,Z),(0,0,e*.32),g);box((e*.42,0,0),(.86,.13,2.75),S_,.05,par=v)
                for u in range(7):box((e*.42,-.085,-1.05+u*.35),(.66,.10,.14),S_,.03,(.45,0,0),v)
            box((X,fr-.20,Z+1.5),(2.6,.52,.34),T_,.1,par=g);box((X,fr-.32,Z-1.5),(2.5,.76,.24),T_,.08,par=g);box((X,fr-.14,Z),(.09,.12,2.6),T_,.03,par=g);box((X,fr-.14,Z+.35),(1.75,.12,.09),T_,.03,par=g)
            if (i+f*2+q)%3==0:
                box((X,fr-.62,Z-1.18),(2.1,.52,.46),Wd,.07,par=g)
                for u in range(26):sph((X+R.uniform(-1,1),fr-.62+R.uniform(-.25,.25),Z-.92+R.uniform(0,.34)),R.uniform(.09,.17),mat(R.choice(['#e0503c','#f4b8c4','#f0b43c','#fff4ec']) if u%3==0 else R.choice(['#4c7a3c','#5f9048','#3f6a3a']),'fabric'),par=g,sub=2)
    X=-w*.22;box((X,fr-.06,2.35),(2.7,.4,4.7),T_,.1,par=g);box((X,fr-.18,2.2),(2.1,.3,4.2),S_,.08,par=g);[box((X+e*.5,fr-.34,z),(.74,.1,1.4),S_,.06,par=g) for e in(-1,1) for z in(1.3,3.2)];sph((X+.8,fr-.42,2.1),.11,mat('#e0a840','gold'),par=g);box((X,fr-.6,.12),(2.9,1.3,.26),St,.08,par=g);cyl((X,fr-.35,4.9),.05,.05,.7,mat('#22242a','metal'),(pi/2,0,0),g)
    X=w*.26;box((X,fr-.06,2.7),(3.0,.34,3.0),T_,.1,par=g);box((X,fr-.20,2.7),(2.5,.1,2.5),mat('#ffc878','emit',s=2.0),.03,par=g);[box((X-1.55+u*.345,fr-1.05,4.75),(.35,2.0,.10),mat('#fff0dc' if u%2 else s,'fabric'),.03,(.42,0,0),g) for u in range(10)]
    a=.92;L=(w/2+.7)/cos(a);
    for e in(-1,1):
        rf=E((e*(w/2+.55),0,h-.1),(0,e*(-a if e>0 else -a)*1,0) if 0 else (0,0,0),g);n=int(L/.62)
        for u in range(n):
            for q in range(int(d/1.0)+1):box((-e*(u+.5)*.62*cos(a),-d/2+q*1.0+(u%2)*.42-.1,(u+.5)*.62*sin(a)+.06),(.80,.96,.13),mat(['#5a3f4c','#6a4650','#4c3a4a'][i%3],'roof',var=.22),.05,(R.uniform(-.03,.03),(a if e>0 else -a)+(-.10 if e<0 else .10),R.uniform(-.03,.03)),rf)
    ap=h+(w/2+.5)*math.tan(a)-.1;ob(mesh('gb',[(-w/2,fr+.01,h),(w/2,fr+.01,h),(0,fr+.01,h+w/2*math.tan(a)),(-w/2,d/2,h),(w/2,d/2,h),(0,d/2,h+w/2*math.tan(a))],[(0,1,2),(5,4,3)],False),C,par=g);tor((0,fr-.1,h+w*.22),.62,.14,T_,(pi/2,0,0),g);cyl((0,fr-.02,h+w*.22),.6,.6,.12,mat('#ffcf85','emit',s=2.4),(pi/2,0,0),g);box((w*.28,.6,h+w*.42),(1.1,1.1,2.8),mat('#a5583f','stone'),.07,par=g);box((w*.28,.6,h+w*.42+1.45),(1.4,1.4,.26),St,.06,par=g)
    return ap
def harpoon(p,rz,el,s=1):
    g=E(p,(0,0,rz),None,s);I=mat('#3a3d46','metal');W=mat('#8a5a34','wood');Br=mat('#d8a03c','gold')
    for q in range(3):cyl((cos(q*2.1)*.8,sin(q*2.1)*.8,.9),.12,.10,2.2,W,(sin(q*2.1)*-.45,cos(q*2.1)*.45,0),g)
    t=E((0,0,2.0),(el,0,0),g);cyl((0,0,0),.42,.42,1.0,Br,(0,pi/2,0),t);box((0,-.2,.25),(.5,4.6,.42),W,.09,par=t);tube([(-2.6,-.7,.3),(-1.3,-2.1,.3),(0,-2.45,.3),(1.3,-2.1,.3),(2.6,-.7,.3)],[.09,.15,.18,.15,.09],I,t);tube([(-2.6,-.7,.3),(0,1.9,.42),(2.6,-.7,.3)],[.03]*3,mat('#d8c8a8','fabric'),t);cyl((0,-1.5,.55),.09,.09,6.4,I,(pi/2,0,0),t);cyl((0,-5.1,.55),.30,.0,1.1,I,(pi/2,0,0),t,8);[box((e*.24,-4.35,.55),(.5,.12,.10),I,.03,(0,0,e*.8),t) for e in(-1,1)];return g
# paved terrace
cb=[mat(c,'stone',var=.16) for c in('#a8988a','#b8a694','#988a80','#c0ae9a')]
for j in range(46):
    for i in range(-9,10):
        x=i*1.16+(j%2)*.58;y=-9+j*.92
        if y>31.5:continue
        box((x,y+.25*cos(x*.4),-.20+R.uniform(-.035,.035)),(1.08+R.uniform(-.04,.02),.84+R.uniform(-.04,.02),.42),R.choice(cb),.13,(R.uniform(-.025,.025),R.uniform(-.025,.025),R.uniform(-.03,.03)-.10*sin(x*.4)))
box((0,11,-.75),(24,44,.8),mat('#5c5048','stone'),.1)
hs=[(17,0),(21.5,3),(15.5,1),(19.5,4)]
for k,(h,i) in enumerate(hs):
    for e in(-1,1):
        H=h if e<0 else hs[(k+2)%4][0]+1.5;ap=house(e*(11.6+(k%2)*.5),-1.5+k*8.9,-e*pi/2,8.3,H,i+(2 if e>0 else 0))
        if (k+(e>0))%2==0:harpoon((e*10.4,-3.2+k*8.9,ap-3.2),e*.35+pi,-.40,.95)
# parapet, stairs down, chain posts at the edge
for i in range(-7,8):
    if abs(i)<2:continue
    box((i*1.35,32,.7),(1.28,1.2,1.7),R.choice(cb),.14);box((i*1.35,32,1.66),(1.38,1.5,.3),mat('#d8c8b0','stone'),.1)
Ch=mat('#4a4c55','metal')
for e in(-1,1):
    box((e*2.4,32,1.6),(1.5,1.6,3.6),mat('#b8a694','stone'),.14);sph((e*2.4,32,3.9),.62,mat('#d8a03c','gold'))
    for q in range(30):tor((e*(3.2+q*.95),32.4+q*.55,2.9-q*.06*q*.35),.55,.15,Ch,(pi/2 if q%2 else 0,.5*e,.4),s=(1.35,.8,1))
# lamps, flags, crates
for k in range(3):
    for e in(-1,1):
        y=1+k*9.5;I=mat('#23252c','metal');cyl((e*6.4,y,3.0),.17,.11,6.2,I);cyl((e*6.4,y,.35),.5,.32,.7,I);tor((e*6.4,y,5.2),.2,.07,I);box((e*6.4,y,6.7),(.72,.72,.95),mat('#ffc56a','emit',s=9),.06);[box((e*6.4+a*.38,y+b*.38,6.7),(.08,.08,1.05),I,.02) for a in(-1,1) for b in(-1,1)];cyl((e*6.4,y,7.45),.66,.08,.55,I,n=4,r=(0,0,pi/4))
for j in range(3):
    z0=13.5+j*1.2;y=4+j*9;F=[mat(c,'fabric') for c in('#d8503c','#f0b43c','#3f7f86','#fff0dc','#7a6aa8')];P=[(-7.6+15.2*u/20,y,z0-2.0*4*(u/20)*(1-u/20)) for u in range(21)];tube(P,[.035]*21,mat('#d8c8a8','fabric'))
    for u in range(1,20):
        x,_,z=P[u];o=ob(mesh('fl',[(-.32,0,0),(.32,0,0),(.05,.12,-.95)],[(0,1,2)],False),F[(u+j)%5],(x,y,z),(R.uniform(-.3,.3),0,R.uniform(-.2,.2)))
Wd=mat('#8a5a38','wood');
for p,s,rz in(((4.9,-1.2,.75),1.5,.2),((5.4,.6,.6),1.2,-.2),((5.0,-1.0,2.0),1.0,.5)):
    box(p,(s,s,s),Wd,.06,(0,0,rz));[box((p[0]+dx*s*.5*cos(rz),p[1]-s*.5,p[2]),(.14,.08,s*1.02),mat('#6a4028','wood'),.02,(0,0,rz)) for dx in(-.8,.8)]
cyl((-5.2,-.6,.95),.8,.8,1.9,Wd,n=28,b=.08);[tor((-5.2,-.6,z),.83,.07,mat('#3a3d46','metal')) for z in(.35,1.55)]
# bell on its frame, foreground right
Br=mat('#d99a34','gold',var=0);pr=[(0,2.72),(.35,2.7),(.8,2.5),(1.02,2.1),(1.12,1.5),(1.25,.9),(1.5,.4),(1.82,.08),(1.86,0),(1.70,-.02),(1.45,.3),(1.15,.85),(1.0,1.5),(.9,2.0),(.6,2.4),(0,2.5)];lathe(pr,Br,(2.75,-3.0,2.2));[tor((2.75,-3.0,2.2+z),r,.05,Br) for z,r in((.32,1.58),(.5,1.47),(2.0,1.08))];sph((2.75,-3.0,2.15),.36,mat('#3a3d46','metal'));tor((2.75,-3.0,5.1),.30,.11,Br,(pi/2,0,0))
for e in(-1,1):box((2.75+e*2.25,-3.0,3.0),(.52,.62,6.0),mat('#6e4329','wood'),.08);box((2.75+e*1.7,-3.0,4.9),(.34,.4,1.7),mat('#6e4329','wood'),.05,(0,-e*.75,0))
box((2.75,-3.0,5.9),(5.6,.72,.62),mat('#7a4c30','wood'),.09)
tube([(1.55,-3.35,5.6),(1.35,-3.4,4.6),(.95,-3.3,3.9),(.55,-3.2,3.35)],[.085]*4,mat('#cdb68a','fabric'))
# hero
face('/home/claude/bl/f0.png',eye='wide',mouth='open',look=(.45,.55),brow=-.35);h=Person((-1.25,-3.2,0),.20,1.,face_='/home/claude/bl/f0.png').pose(al=(-.18,.16),ar=(-1.15,.30),ll=.10,lr=-.10,h=(-.10,0,.34),b=(0,0,.05));S,b=h.scarf;tube([(-.35,.55,2.0),(-.9,1.0,2.05),(-1.55,1.25,1.72),(-2.2,1.35,1.95),(-2.9,1.6,1.62)],[.26,.25,.27,.26,.20],S,b)
# sea of clouds
cm=bpy.data.materials.new('cl');cm.use_nodes=True;b_=cm.node_tree.nodes['Principled BSDF'];b_.inputs['Base Color'].default_value=(.90,.88,.88,1);b_.inputs['Roughness'].default_value=1;b_.inputs['Subsurface Weight'].default_value=1;b_.inputs['Subsurface Radius'].default_value=(1,.8,.7);b_.inputs['Subsurface Scale'].default_value=6
def cloud(p,s,n,seed,flat=.55):
    r=random.Random(seed);bm=bmesh.new()
    for i in range(n):
        a=r.uniform(0,2*pi);q=r.random()**.6;R_=s*r.uniform(.26,.52)*(1.15-q*.6);bmesh.ops.create_icosphere(bm,subdivisions=4,radius=R_,matrix=Matrix.Translation((cos(a)*q*s*1.35,sin(a)*q*s*.8,(1-q)*s*flat*r.uniform(.2,1.0))))
    me=bpy.data.meshes.new('cl');bm.to_mesh(me);bm.free()
    for v in me.vertices:
        c=v.co/s;nn=v.normal;v.co+=nn*s*(.075*noise.fractal(c*5.0+V((seed,0,0)),.6,2.,4)+.04*noise.fractal(c*13,.6,2.,3))
    me.shade_smooth();return ob(me,cm,p)
base=[cloud((0,0,-3000),30,16,k) for k in range(5)]
for x,y,z,s in((-26,150,18,1.0),(18,140,10,1.15),(48,170,26,1.2),(-60,190,34,1.4)):o=bpy.data.objects.new('cl',base[int(s*9)%5].data);o.location=(x,y,z-22);o.scale=(s*1.2,s,s*.8);link(o);o.material_slots[0].link='OBJECT';o.material_slots[0].material=cm
for i in range(70):
    y=60+(i/70)**1.7*900;x=R.uniform(-1,1)*(60+y*.75);s=R.uniform(.8,1.5)*(1+y/420);o=bpy.data.objects.new('cl',base[i%5].data);o.location=(x,y,-34-R.uniform(0,10)+y*.012);o.scale=(s*1.3,s,s*.75);o.rotation_euler=(0,0,R.uniform(0,6));link(o)
    if o.data.materials:o.material_slots[0].link='OBJECT';o.material_slots[0].material=cm
for x,y,z,s in((-95,330,62,1.3),(120,420,95,1.7),(-190,560,130,2.0),(60,640,150,1.6)):o=bpy.data.objects.new('cl',base[int(s*7)%5].data);o.location=(x,y,z);o.scale=(s*1.4,s,s*.6);link(o);o.material_slots[0].link='OBJECT';o.material_slots[0].material=cm
# the white dragon, breaching the clouds
DM=mat('#f0ebe2','scale',var=0,r=.5);n=DM.node_tree.nodes;l=DM.node_tree.links;pb=n['Principled BSDF'];vo=n.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.inputs['Scale'].default_value=.27;ge=n.new('ShaderNodeNewGeometry');l.new(ge.outputs['Position'],vo.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Distance'].default_value=1.2;bp.inputs['Strength'].default_value=.45;mr=n.new('ShaderNodeMapRange');mr.inputs['From Max'].default_value=.25;l.new(vo.outputs[0],mr.inputs['Value']);l.new(mr.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],pb.inputs['Normal'])
Hn=mat('#8a7560','stone',var=0);D0=V((10,190,0))
def pth(u): # u 0 tail .. 1 head
    x=-120+230*u;return V((x+10,210-46*sin(u*3.0),-22+66*max(0,sin((u-.04)*pi*2.05))**.9*(.55+.55*u) if u<.52 else -22+0))
P1=[V((-150,265,-40)),V((-118,250,4)),V((-84,235,30)),V((-50,222,18)),V((-26,214,-32))];P2=[V((4,212,-60)),V((26,208,0)),V((34,200,62)),V((22,184,112)),V((2,164,124)),V((-12,146,112))]
tube(P1,[3,8,10,9,7],DM,None,24,12);tube(P2,[12,12.5,10.5,8.6,7.2,6.2],DM,None,24,12)
def ev(P,u):
    f=u*(len(P)-1);i=min(len(P)-2,int(f));k=f-i;p=[P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]];return .5*((2*p[1])+(p[2]-p[0])*k+(2*p[0]-5*p[1]+4*p[2]-p[3])*k*k+(3*p[1]-p[0]-3*p[2]+p[3])*k**3)
for P,rr,m_ in((P1,(5,9),22),(P2,(11,7),34)):
    for i in range(m_):
        u=(i+.5)/m_;a=ev(P,u*.96);b2=ev(P,min(1,u*.96+.02));t=(b2-a).normalized();up=V((0,.45,1));up=(up-t*up.dot(t)).normalized();r0=rr[0]+(rr[1]-rr[0])*u;L=5.5+3*sin(i*1.7);o=cyl(a+up*(r0*.86+L*.35),1.5,.05,L,Hn,n=8,b=0);o.rotation_euler=(up*.8-t*.7).to_track_quat('Z','Y').to_euler()
hd=E(P2[-1]+V((-3,-3,0)),(0,0,0));hd.rotation_euler=V((-.62,-.72,-.42)).to_track_quat('-Y','Z').to_euler()
def loft(pr,m,par):
    N=36;v=[];f=[]
    for y,w,hh,z in pr:
        for i in range(N):
            a=i*2*pi/N;v.append((w*math.copysign(abs(cos(a))**.8,cos(a)),y,z+hh*math.copysign(abs(sin(a))**.85,sin(a))))
    for j in range(len(pr)-1):
        for i in range(N):f.append((j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i))
    f+=[tuple(range(N))[::-1],tuple((len(pr)-1)*N+i for i in range(N))];o=ob(mesh('lf',v,f),m,par=par);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1;return o
loft([(8,5.5,5.8,0),(3,6.6,6.6,.6),(-2,6.4,5.6,1.0),(-7,4.9,3.9,.5),(-13,3.9,2.7,-.1),(-19,3.7,2.5,-.2),(-22,2.6,1.7,-.2),(-23.2,1.0,.7,-.3)],DM,hd);loft([(5,4.6,2.4,-4.6),(-3,4.3,1.9,-5.2),(-11,3.2,1.4,-5.3),(-18,2.8,1.2,-5.0),(-21,1.4,.6,-4.8)],DM,hd)
for e in(-1,1):
    tube([(e*3.4,2,5),(e*5.2,7,9),(e*6.2,14,11.5),(e*5.2,22,11)],[1.5,1.25,.8,.08],Hn,hd,10,8);tube([(e*5.2,3,2.4),(e*8.2,8,3.4),(e*9.5,14,2.8)],[1.0,.7,.06],Hn,hd,10,8);sph((e*5.0,-3.6,2.5),(1.0,1.5,1.35),mat('#ffb84a','emit',s=2.2),par=hd);sph((e*5.75,-3.8,2.5),(.35,.36,1.1),mat('#0a0606','paint'),par=hd);tube([(e*4.6,-1.2,3.7),(e*5.7,-3.6,4.5),(e*4.9,-6.6,3.2)],[1.0,1.15,.7],DM,hd);sph((e*1.6,-22,1.0),(.5,.9,.5),mat('#1a1414','paint'),par=hd)
    for q in range(9):cyl((e*(3.6-.13*q),-5-1.8*q,-2.9),.42,.02,2.2-.1*(q%3),mat('#efe6d0','paint'),(pi,0,0),hd,8,0)
    tube([(e*2.6,-21,-.6),(e*6,-24,-3),(e*9,-20,-7),(e*10,-12,-9)],[.5,.36,.22,.03],DM,hd)
    # wings rising out of the clouds
    W0=V((36,212,40))if e>0 else V((18,212,42));fing=[V((e*66+20,240,176)),V((e*98+20,244,132)),V((e*104+20,246,80)),V((e*82+20,244,30))];el_=W0+V((e*24,12,78));tube([W0,(W0+el_)/2+V((0,0,5)),el_],[4.2,3.4,2.6],DM,None,12,8)
    v=[];f=[];cols=[[W0+(el_-W0)*k for k in[i/14 for i in range(15)]]]+[[el_+(q-el_)*k+V((0,0,-4*sin(pi*k))) for k in[i/14 for i in range(15)]] for q in fing]+[[W0+(V((16+e*24,226,-24))-W0)*k for k in[i/14 for i in range(15)]]]
    for q in fing:tube([el_,(el_+q)/2+V((0,0,3)),q],[2.2,1.4,.12],DM,None,10,6)
    wm=mat('#d8b8a4','skin',var=0,r=.55)
    for a_,b3 in zip(cols[1:-1],cols[2:-1]+[cols[-1]]):
        o0=len(v)
        for i in range(15):
            for k in range(9):s_=k/8;p=a_[i].lerp(b3[i],s_);sag=sin(pi*s_)*(i/14);c0=el_ if 1 else W0;p=p+(c0-p)*(.16*sag)+V((0,3*sag,0));v.append(tuple(p))
        f+=[(o0+i*9+k,o0+i*9+k+1,o0+(i+1)*9+k+1,o0+(i+1)*9+k) for i in range(14) for k in range(8)]
    ob(mesh('wg',v,f),wm)
world(elev=40,rot=-118,strength=.62,sune=6.6,ang=1.4,sunc='#ffd9ac',top='#2f6cc0',mid='#8fbfe6',low='#ffd0a0')
# haze card for depth
hz=bpy.data.materials.new('hz');hz.use_nodes=True;n=hz.node_tree.nodes;l=hz.node_tree.links;n.remove(n['Principled BSDF']);tr=n.new('ShaderNodeBsdfTransparent');em=n.new('ShaderNodeEmission');em.inputs[0].default_value=lin('#ffd8b4');em.inputs[1].default_value=.85;mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=.055;l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
for y in(70,120):
    o=ob(mesh('hz',[(-700,y,-300),(700,y,-300),(700,y,500),(-700,y,500)],[(0,1,2,3)]),hz);o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False
area((-6,-12,7),(-1,-3,4),5,260,'#ffe2c0');area((3,3,9),(-1.2,-3.2,4.5),3,420,'#ffc68a')
A=sys.argv[1:] or ['t.png','360','640','24'];print('objs',len(bpy.data.objects))
render('/home/claude/bl/'+A[0],int(A[1]),int(A[2]),int(A[3]),cam=((-.3,-17.5,2.2),(.25,0,7.6)),lens=24,fst=1.6,focus=14.3,exp=.22)
