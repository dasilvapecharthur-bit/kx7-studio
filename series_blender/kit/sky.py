import sys;sys.path.insert(0,'/home/claude/bl');from kit import *
import kit
def paint(c,**k):return mat(c,'paint',**k)
_c={}
def corr(L,W,H):
    k=(L,W,H)
    if k in _c:return _c[k]
    v=[];f=[]
    def strip(n,P,Z,flip=False):
        pr=[];x=-n/2+.25
        while x<n/2-.25:
            for dx,o in((0,0),(.12,-.20),(.45,-.20),(.57,0),(.95,0)):
                if x+dx<=n/2-.2:pr.append((x+dx,o))
            x+=.95
        o0=len(v)
        for a,o in pr:v.append(P(a,o,0));v.append(P(a,o,1))
        for i in range(len(pr)-1):
            q=(o0+2*i,o0+2*i+2,o0+2*i+3,o0+2*i+1);f.append(q if not flip else q[::-1])
    strip(L,lambda a,o,z:(a,-W/2+.12-o,(.35 if z==0 else H-.35)),0);strip(L,lambda a,o,z:(a,W/2-.12+o,(.35 if z==0 else H-.35)),0,True)
    strip(L,lambda a,o,z:(a,(-W/2+.2 if z==0 else W/2-.2),H-.10+o*.5),0);strip(W,lambda a,o,z:(L/2-.12+o,a,(.35 if z==0 else H-.35)),0)
    strip(W,lambda a,o,z:(-L/2+.12-o,a,(.35 if z==0 else H-.35)),0,True)
    o0=len(v);v.extend([(-L/2+.2,-W/2+.2,.12),(L/2-.2,-W/2+.2,.12),(L/2-.2,W/2-.2,.12),(-L/2+.2,W/2-.2,.12)]);f.append((o0+3,o0+2,o0+1,o0));m=mesh('co',v,f,False);_c[k]=m;return m
R=random.Random(11);St=lambda:mat('#4d525c','metal');Dk=lambda:mat('#23262e','metal');Yl=lambda:paint('#f2b21c')
WARM=['#ffc27a','#ffb25c','#ffd79a'];NEON=['#ff3f8e','#2fe6e0','#ffb02e','#8a5cff','#54ff9a']
def neon(s,p,size,c,par,r=(pi/2,0,0),st=9):
    w=len(s)*size*.62+.7;box((p[0],p[1]+.16,p[2]),(w,.22,size*1.5),Dk(),.10,r=(0,0,0),par=par);text(s,p,size,mat(c,'emit',s=st),r,par,.03)
    for e in(-1,1):box((p[0],p[1]+.02,p[2]+e*size*.68),(w-.2,.07,.07),mat(c,'emit',s=st*.8),.03,par=par)
def ac(p,par):
    g=E(p,(0,0,0),par);W=paint('#cfd3d2');box((0,0,0),(1.9,.9,1.35),W,.12,par=g);cyl((-.28,-.46,0),.50,.50,.08,Dk(),(pi/2,0,0),g);tor((-.28,-.50,0),.50,.045,St(),(pi/2,0,0),g)
    for i in range(5):box((-.28,-.52,-.4+i*.2),(.95,.03,.03),St(),.01,par=g)
    tube([(.8,-.2,-.5),(1.1,-.25,-1.2),(.9,-.2,-2.2)],[.07]*3,Dk(),g)
def dish(p,s,rz,par):
    g=E(p,(-.55,0,rz),par,s);lathe([(0,0),(.4,.05),(.8,.19),(1.15,.42),(1.2,.44),(1.14,.37),(.8,.14),(.4,0),(0,-.05)],paint('#e6e4dd'),par=g,n=32);cyl((0,0,.5),.03,.03,.9,Dk(),par=g);sph((0,0,.95),.12,Dk(),par=g);cyl((0,.1,-.5),.09,.09,1.0,St(),(-.5,0,0),g)
def plant(p,par,s=1):
    g=E(p,(0,0,0),par,s);cyl((0,0,.3),.30,.42,.6,paint(R.choice(['#d96a3c','#3f8f8a','#e8e0d0'])),par=g,n=20)
    for i in range(9):
        a=R.uniform(0,6.3);l=R.uniform(.6,1.2);tube([(0,0,.5),(cos(a)*.25*l,sin(a)*.25*l,.6+.7*l),(cos(a)*.75*l,sin(a)*.75*l,.55+.8*l)],[.05,.13,.01],mat(R.choice(['#3f8a4a','#5aa352','#2f6f4a']),'fabric'),g,4,3)
def rail(a,b,par,h=1.9,c=None):
    a=V(a);b=V(b);n=max(1,int((b-a).length/1.5));m=c or Yl()
    for i in range(n+1):p=a+(b-a)*i/n;cyl(tuple(p+V((0,0,h/2))),.055,.055,h,m,par=par,n=12,b=0)
    for z in(h,h*.55):tube([tuple(a+V((0,0,z))),tuple((a+b)/2+V((0,0,z))),tuple(b+V((0,0,z)))],[.06]*3,m,par,3,3)
def container(p,rz,L,c,seed,H=8.0,W=7.4,face=True,sign=None):
    r=random.Random(seed);g=E(p,(0,0,rz));C=paint(c,var=.12);F=paint('#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.62) for i in(1,3,5)));ob(corr(L,W,H),C,par=g)
    for x in(-1,1):
        for y in(-1,1):box((x*(L/2-.14),y*(W/2-.14),H/2),(.42,.42,H),F,.05,par=g);[box((x*(L/2-.16),y*(W/2-.16),z),(.56,.56,.44),F,.05,par=g) for z in(.22,H-.22)]
        for z in(.18,H-.18):box((x*(L/2-.14),0,z),(.34,W-.4,.36),F,.05,par=g)
    for y in(-1,1):[box((0,y*(W/2-.12),z),(L-.4,.34,.36),F,.05,par=g) for z in(.18,H-.18)]
    if not face:return g
    y=-W/2;n=max(1,int(L//5.6))
    for i in range(n):
        X=(i-(n-1)/2)*L/n;k=r.random()
        if k<.72:
            w=r.choice([2.9,3.5,4.1]);h=r.choice([2.6,3.1]);Z=4.6;lit=r.random()<.66;Fr=paint(r.choice(['#ece6d8','#2b3a48','#d9483a','#f2b21c']));box((X,y+.02,Z),(w,.2,h),mat(r.choice(WARM),'emit',s=r.uniform(1.6,3.2)) if lit else mat('#1d3242','paint',r=.06),.03,par=g)
            for e in(-1,1):box((X+e*w/2,y-.12,Z),(.28,.42,h+.3),Fr,.08,par=g);box((X,y-.12,Z+e*h/2),(w+.3,.42,.28),Fr,.08,par=g)
            for q in range(1,3):box((X-w/2+w*q/3,y-.10,Z),(.12,.16,h),Fr,.03,par=g)
            if lit and r.random()<.7:box((X-w*.33,y-.05,Z),(w*.26,.05,h*.95),mat(r.choice(['#b8455a','#3f7f8a','#e0a04a']),'fabric'),.02,par=g)
            if r.random()<.6:
                cc=r.choice(['#e2503c','#2f8f94','#f0b030','#e87aa0'])
                for q in range(9):box((X-w/2+(q+.5)*w/9,y-.95,Z+h/2+.72),(w/9,1.9,.08),mat(cc if q%2 else '#f6efe0','fabric'),.02,(.42,0,0),g)
            if r.random()<.62:
                box((X,y-1.25,.95),(w+1.2,2.3,.16),St(),.04,par=g);rail((X-w/2-.55,y-2.35,1.0),(X+w/2+.55,y-2.35,1.0),g,1.7,Fr);[rail((X+e*(w/2+.55),y-2.35,1.0),(X+e*(w/2+.55),y-.3,1.0),g,1.7,Fr) for e in(-1,1)]
                for q in range(r.randint(1,3)):plant((X-w/2+q*1.3,y-1.7,1.03),g,r.uniform(.8,1.15))
        else:
            Fr=paint(r.choice(['#2f8f94','#e2503c','#ece6d8']));box((X,y-.05,3.1),(2.9,.3,5.6),Dk(),.08,par=g);box((X,y-.18,3.0),(2.5,.2,5.2),Fr,.10,par=g);tor((X,y-.32,4.3),.52,.10,Dk(),(pi/2,0,0),g);cyl((X,y-.28,4.3),.5,.5,.08,mat('#ffc27a','emit',s=2.4),(pi/2,0,0),g);tor((X+.8,y-.40,2.9),.17,.05,mat('#d8a03c','gold'),(pi/2,0,0),g);box((X,y-.9,.12),(3.4,1.6,.2),St(),.05,par=g)
        q=r.random();X2=X+L/n*.46
        if q<.45 and i<n-1+.5:ac((X2-.4,y-.55,6.3),g)
        elif q<.65:dish((X2-.3,y-.9,5.4),r.uniform(.8,1.2),r.uniform(-.8,.8),g)
        elif q<.85:tube([(X2,y-.25,.3),(X2,y-.25,H*.5),(X2,y-.25,H-.2)],[.13]*3,mat('#a8683c','metal'),g,3);[tor((X2,y-.25,z),.15,.04,Dk(),par=g) for z in(1.5,4.,6.4)]
    if sign:neon(sign[0],(0,y-.75,H-.6),sign[1],sign[2],g)
    text('%02d'%(seed*7%89+10),(L/2-1.5,y-.12,1.5),1.2,paint('#f4efe2'),(pi/2,0,0),g,.01);return g
CC=['#c8402a','#14707e','#e8a321','#e9e2d2','#2f5490','#17808a','#4f8a5a','#2b3f66','#6a4c8c','#d8602a']
class Kid:
    def __init__(s,p,rz=0,sc=1.,face_='',skin='#c98a5e',suit='#f25a0c',hair='#1fb0a8',**k):
        g=s.g=E(p,(0,0,rz),None,sc);C=mat(suit,'fabric',var=0);D=mat('#2a2f3a','fabric',var=0);Rf=mat('#e8f0f2','metal',var=0,r=.3);Sk=mat(skin,'skin',var=0);Wh=mat('#f2efe8','leather',var=0);Y=mat('#ffc21c','paint',var=0,r=.22);K=mat('#1c1f27','leather',var=0)
        b=s.body=E((0,0,2),(0,0,0),g);box((0,0,1.02),(1.96,1.08,2.0),C,.18,par=b,seg=5);box((0,0,.10),(2.0,1.12,.5),C,.14,par=b,seg=4);box((0,-.56,1.0),(.09,.05,1.7),K,.02,par=b);box((0,-.60,1.72),(.16,.06,.26),mat('#d8a03c','gold',var=0),.03,par=b)
        for q in(-1,1):
            box((q*.55,-.555,.98),(.20,.06,1.9),Rf,.02,par=b);box((q*.55,-.52,1.0),(.30,.05,1.94),Y,.02,par=b);box((q*.52,-.60,.48),(.62,.14,.50),C,.07,par=b);box((q*.52,-.66,.66),(.66,.08,.18),C,.04,par=b)
        box((0,0,.62),(2.02,1.14,.20),Rf,.03,par=b);box((-.50,-.62,1.38),(.46,.05,.30),paint('#1f7a86',var=0),.03,par=b)
        box((0,.86,1.05),(1.5,.74,1.8),mat('#2f4f6a','leather',var=0),.2,par=b,seg=4);box((0,1.25,.8),(1.1,.3,.9),mat('#3a6282','leather',var=0),.12,par=b)
        tor((0,0,2.04),.56,.17,D,(.05,0,0),b,(1.2,.95,1))
        h=s.head=E((0,0,2.04),(0,0,0),b);box((0,0,.72),(1.42,1.30,1.34),Sk,.27,par=h,seg=7);s.fm=ob(mesh('f',[(-.66,0,-.66),(.66,0,-.66),(.66,0,.66),(-.66,0,.66)],[(0,1,2,3)]),facemat(face_),(0,-.657,.74),par=h);uv=s.fm.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        box((0,-.69,.62),(.22,.18,.19),Sk,.085,par=h,seg=5);H=mat(hair,'hair',var=0);r=random.Random(3);sph((0,.10,1.12),(.86,.80,.56),H,par=h,sub=4)
        for i in range(30):  # blunt bob made of flat locks
            a=-.55+(pi+1.1)*i/29;x=cos(a)*.84;y=.08+sin(a)*.80;L=.10+.0*i;zb=-.02+r.uniform(-.06,.08)
            tube([(x*.55,.08+(y-.08)*.55,1.52),(x*.98,.08+(y-.08)*.98,1.24),(x*1.05,.08+(y-.08)*1.05,.72),(x*.98,.08+(y-.08)*.98,zb+.18),(x*.90,.08+(y-.08)*.90,zb)],[.17,.17,.165,.15,.05],H,h,8,6)
        for i in range(9):x=-.66+i*.165;tube([(x*.7,-.25,1.56),(x,-.60,1.44),(x*1.02,-.745,1.24),(x*1.0+.02,-.74,1.06+.05*sin(i*1.9))],[.16,.16,.13,.02],H,h,8,6)
        # ear defenders
        tube([(-.98,.02,.75),(-.96,.02,1.35),(-.55,.02,1.80),(0,.02,1.93),(.55,.02,1.80),(.96,.02,1.35),(.98,.02,.75)],[.10]*7,K,h,12,6)
        for q in(-1,1):cyl((q*1.02,.02,.72),.40,.36,.34,Y,(0,q*pi/2,0),h,40,.08);cyl((q*.86,.02,.72),.40,.40,.16,K,(0,pi/2,0),h,40,.05);cyl((q*1.22,.02,.72),.18,.18,.05,mat('#2fe6e0','emit',s=5),(0,pi/2,0),h,24,.01)
        s.arm=[];s.leg=[]
        for q in(-1,1):
            a=E((q*1.40,0,1.80),(0,0,0),b);box((0,0,-.42),(.84,.90,1.24),C,.19,par=a,seg=5);box((0,0,-.60),(.88,.94,.20),Rf,.03,par=a);f=E((0,0,-1.0),(0,0,0),a);box((0,0,-.10),(.90,.96,.40),C,.14,par=f,seg=4);box((0,0,-.30),(.80,.84,.14),K,.05,par=f);box((0,-.02,-.60),(.66,.66,.50),Wh,.18,par=f,seg=5)
            for i in range(3):tube([(-.22+i*.22,-.10,-.78),(-.22+i*.22,-.18,-1.0),(-.22+i*.22,-.36,-1.06)],[.13,.125,.09],Wh,f,6,6)
            tube([(-q*.30,-.10,-.5),(-q*.48,-.26,-.68),(-q*.44,-.40,-.82)],[.13,.125,.09],Wh,f,6,6);a['f']=1;s.arm.append((a,f))
            l=E((q*.51,0,2.0),(0,0,0),g);box((0,0,-.70),(.94,.98,1.46),C,.18,par=l,seg=5);box((0,0,-.95),(.98,1.02,.18),Rf,.03,par=l);box((0,0,-1.42),(.86,.90,.34),D,.10,par=l);box((0,-.14,-1.70),(.96,1.36,.44),Y,.17,par=l,seg=5);box((0,-.14,-1.92),(1.02,1.44,.17),Wh,.06,par=l);box((0,-.62,-1.64),(.5,.4,.12),Wh,.05,par=l);s.leg.append(l)
    def pose(s,al=(0,0,0),ar=(0,0,0),ll=0,lr=0,h=(0,0,0),b=(0,0,0)):
        for (a,f),q,e in((s.arm[0],al,1),(s.arm[1],ar,-1)):a.rotation_euler=(q[0],e*q[1],0);f.rotation_euler=(q[2],0,0)
        s.leg[0].rotation_euler=(ll,0,0);s.leg[1].rotation_euler=(lr,0,0);s.head.rotation_euler=h;s.body.rotation_euler=b;return s
cm=None;base=[];CSUB=4
def clouds_init():
    global cm
    cm=bpy.data.materials.new('cl');cm.use_nodes=True;b=cm.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.90,.86,.88,1);b.inputs['Roughness'].default_value=1;b.inputs['Subsurface Weight'].default_value=1;b.inputs['Subsurface Radius'].default_value=(1,.75,.65);b.inputs['Subsurface Scale'].default_value=7
    for k in range(5):
        r=random.Random(k);s=30;bm=bmesh.new()
        for i in range(17):a=r.uniform(0,2*pi);q=r.random()**.6;bmesh.ops.create_icosphere(bm,subdivisions=CSUB,radius=s*r.uniform(.26,.52)*(1.15-q*.6),matrix=Matrix.Translation((cos(a)*q*s*1.35,sin(a)*q*s*.8,(1-q)*s*.55*r.uniform(.2,1.))))
        me=bpy.data.meshes.new('cl');bm.to_mesh(me);bm.free()
        for v in me.vertices:c=v.co/s;v.co+=v.normal*s*(.075*noise.fractal(c*5+V((k,0,0)),.6,2.,4)+.04*noise.fractal(c*13,.6,2.,3))
        me.shade_smooth();me.materials.append(cm);base.append(me)
def cloud(p,s,i=0,rz=0,f=.75):o=bpy.data.objects.new('cl',base[i%5]);o.location=p;o.scale=(s*1.3,s,s*f);o.rotation_euler=(0,0,rz);return link(o)
def city():
    clouds_init()
    # street of steel plates with gaps over the void
    for j in range(22):
        for i in range(-3,4):
            m=mat(['#6a6f78','#7b7f86','#5c616b','#80786c'][(i*3+j*5)%4],'metal',r=.42);y=-9+j*3.3;box((i*2.55,y,-.14),(2.44,3.18,.28),m,.06,(R.uniform(-.006,.006),0,R.uniform(-.008,.008)))
            for q in range(4):
                for w in range(5):box((i*2.55-.9+q*.6+(w%2)*.3-.1,y-1.2+w*.6,.015),(.30,.075,.05),m,.02,(0,0,.78 if (q+w)%2 else -.78))
            for a in(-1,1):
                for b_ in(-1,1):cyl((i*2.55+a*1.06,y+b_*1.42,.02),.08,.08,.06,Dk(),n=8,b=.01)
    for e in(-1,1):
        box((e*8.9,26,-.02),(.62,73,.62),Dk(),.06)
        for j in range(52):box((e*8.9,-9.6+j*1.42,.30),(.64,.74,.05),Yl() if j%2 else Dk(),.01,(0,0,.0))
        for k in range(4):
            y=-1+k*14.5;cyl((e*7.6,y,4.2),.13,.13,8.4,Dk(),n=16);tube([(e*7.6,y,8.2),(e*7.3,y,8.9),(e*6.4,y,9.0)],[.10]*3,Dk());box((e*6.0,y,8.92),(1.5,.62,.22),Dk(),.07);box((e*6.0,y,8.79),(1.25,.44,.08),mat('#fff0d0','emit',s=16),.03)
    S=[('NOODLES 24H',1.05,NEON[2]),('SKY BAR',1.35,NEON[0]),('PARTS & WINGS',.95,NEON[1]),('HOTEL 9',1.35,NEON[3]),('RAMEN',1.6,NEON[0]),('GEAR',1.7,NEON[4]),('CLOUD MARKET',1.0,NEON[1]),('NO DRAGONS',1.15,'#ff4030')]
    n=0;lastc=''
    for e in(-1,1):
        for lv in range(5):
            y=-8.+R.uniform(-1.5,.5)
            while y<56:
                L=R.choice([12.2,12.2,18.4,18.4,7.4]);x=e*(8.7+3.7+R.uniform(0,.5)+(R.choice([0,0,0,-1.3,1.1]) if lv else .1));c=R.choice([q for q in CC if q!=lastc]);lastc=c;sg=S[n//2%8] if (n%2==0 and lv in(0,1,2) and L>10) else None;container((x,y+L/2,lv*8.12+.05),-e*pi/2+(R.uniform(-.05,.05) if lv>1 else 0),L,c,n+3,sign=sg);y+=L+R.uniform(.1,.7);n+=1
            if lv<4 and R.random()<.9:
                yy=R.uniform(2,40);cc=container((e*(16.5),yy,lv*8.12+8.2),0 if 0 else (0 if e<0 else pi),18.4,CC[(n+lv)%9],n+60,face=False)
        for k in range(5):  # roof clutter
            y=-4+k*12;z=5*8.12;g=E((e*(10+R.uniform(-1,1)),y,z));cyl((0,0,2.4),1.7,1.7,4.0,paint(R.choice(['#c8ccc8','#1f7a86','#d8482f'])),par=g,n=36,b=.12);[tor((0,0,q),1.72,.06,Dk(),par=g) for q in(1.2,2.6,3.8)];lathe([(1.75,4.4),(.9,5.0),(0,5.2)],St(),par=g,n=36);cyl((2.6,1,4.5),.07,.04,9,Dk(),par=g,n=8,b=0);[box((2.6,1,5+q),(1.8-.3*q,.06,.06),Dk(),.01,par=g) for q in range(5)];sph((2.6,1,9.1),.18,mat('#ff3020','emit',s=20),par=g,sub=2);dish((-2.2,-1,1.2),1.9,R.uniform(-1,1),g)
    # crossing : bridges, cables, bulbs, washing
    for j,(y,z) in enumerate(((13,16.6),(30,24.6),(44,16.4))):
        box((0,y,z),(18.4,2.6,.24),St(),.05);[rail((-8.8,y+e*1.25,z+.1),(8.8,y+e*1.25,z+.1),None,1.9) for e in(-1,1)];[box((-6+q*3,y,z-.35),(.18,2.7,.5),Dk(),.03) for q in range(5)]
    for j in range(9):
        y=-3+j*6.2;z=R.uniform(12,31);z2=z+R.uniform(-4,4);tube([(-9+18*u/8,y+R.uniform(-.3,.3),z+(z2-z)*u/8-R.uniform(2.2,2.6)*4*(u/8)*(1-u/8)) for u in range(9)],[R.uniform(.05,.11)]*9,Dk())
    for j in range(3):
        y=3+j*9;z=11.6+j*.8;P=[(-8.6+17.2*u/18,y,z-1.7*4*(u/18)*(1-u/18)) for u in range(19)];tube(P,[.035]*19,Dk())
        for u in range(1,18):cyl((P[u][0],y,P[u][2]-.14),.07,.07,.2,Dk(),n=10,b=0);sph((P[u][0],y,P[u][2]-.36),(.17,.17,.21),mat(['#ffc25a','#ff5a8c','#46e0dc','#ffc25a'][(u+j)%4],'emit',s=11),sub=2)
    y=9;P=[(-8.6+17.2*u/14,y,20.4-1.3*4*(u/14)*(1-u/14)) for u in range(15)];tube(P,[.03]*15,mat('#d8d0c0','fabric'))
    for u in range(1,14):
        w=R.uniform(.7,.95);h=R.uniform(1.3,2.0);N=6;v=[];f=[];x,_,z=P[u]
        for a in range(N+1):
            for b in range(N+1):v.append((x+(a/N-.5)*w*(1+.12*b/N),y+.16*sin(a*1.7+u)*b/N+.25*(b/N)**2,z-h*b/N))
        f=[(a*(N+1)+b,(a+1)*(N+1)+b,(a+1)*(N+1)+b+1,a*(N+1)+b+1) for a in range(N) for b in range(N)];ob(mesh('ln',v,f),mat(R.choice(['#e84f3c','#f4efe4','#2f8f94','#f2b21c','#c86aa0','#3b5b8c']),'fabric',var=0))
def jet(p,r,s=1,col='#e9e6de',stripe='#d8482f'):
    g=E(p,r,None,s);W=paint(col,var=0);pr=[(0,-52),(1.6,-51),(3.6,-48.5),(5.2,-45),(6.2,-40),(6.4,-32),(6.4,22),(5.8,32),(4.4,42),(2.4,51),(.8,56),(0,57)];lathe(pr,W,par=g,n=48)
    for z in(-1,1):lathe([(6.44,z*2.2-1+k) for k in(-.6,.6)],paint(stripe,var=0),par=g,n=48)
    for k in range(34):
        for e in(-1,1):
            a=.42*e;q=-38+k*1.9;b=box((6.4*sin(a+(0 if e>0 else pi*0))*1.0,-6.4*cos(a),q),(.72,.16,1.0),mat('#ffcf8a','emit',s=5) if (k*7+e)%5 else Dk(),.12,(0,0,a),g)
    for e in(-1,1):
        v=[(e*5,-1,-14),(e*5,1,-14),(e*48,-.2,14),(e*48,.3,14),(e*5,-1,8),(e*5,1,8),(e*48,-.2,20),(e*48,.3,20)];o=ob(mesh('wi',v,[(0,2,6,4),(1,5,7,3),(0,1,3,2),(4,6,7,5),(2,3,7,6)],False),W,par=g);lathe([(0,-5),(2.2,-4.6),(2.9,-3),(3.0,2),(2.0,5.4),(0,5.6)],paint(stripe,var=0),(e*19,-3.4,-5),par=g,n=32);cyl((e*19,-3.4,-9.4),2.3,2.3,.6,Dk(),par=g)
    v=[(-.5,2,38),(.5,2,38),(-.3,22,50),(.3,22,50),(-.5,2,54),(.5,2,54),(-.3,22,58),(.3,22,58)];ob(mesh('fi',v,[(0,2,6,4),(1,5,7,3),(0,1,3,2),(4,6,7,5),(2,3,7,6)],False),paint(stripe,var=0),par=g);return g
def horn(p,rz,s,par=None):
    g=E(p,(0,0,rz),par,s);lathe([(.35,0),(.42,.8),(.7,1.7),(1.3,2.5),(2.2,3.0),(2.35,3.05),(2.2,2.92),(1.2,2.35),(.55,1.6),(.3,.8),(0,.75)],Yl(),(0,0,0),(pi/2,0,0),g,48);cyl((0,.6,0),.62,.62,1.3,paint('#d8482f'),(pi/2,0,0),g);return g
def crane(p,rz,s=1):
    g=E(p,(0,0,rz),None,s);Y=paint('#e06a2a')
    for q in range(14):
        z=q*3;[box((a*1.1,b*1.1,z+1.5),(.26,.26,3.0),Y,.03,par=g) for a in(-1,1) for b in(-1,1)];[box((0,b*1.1,z+1.5),(.16,.16,3.7),Y,.02,(0,.64*(-1)**q,0),g) for b in(-1,1)];[box((a*1.1,0,z+1.5),(.16,.16,3.7),Y,.02,(.64*(-1)**q,0,0),g) for a in(-1,1)]
    box((0,0,43.2),(3.2,3.4,2.6),paint('#e9e2d2'),.3,par=g);box((0,-1.75,43.4),(2.4,.1,1.6),mat('#ffcf8a','emit',s=4),.05,par=g)
    for q in range(16):y=-3-q*2.4;[box((a*.8,y,45),(.22,2.5,.22),Y,.03,par=g) for a in(-1,1)];box((0,y,46.4),(.22,2.5,.22),Y,.03,par=g);[box((a*.4,y,45.7),(.14,2.4,.14),Y,.02,(.6*(-1)**q,a*.5,0),g) for a in(-1,1)]
    tube([(0,-38,45),(0,-38,35),(0,-38,26)],[.07]*3,Dk(),g);cyl((0,-38,18),.35,.35,16,St(),par=g);cyl((0,-38,8.5),1.1,.02,3.2,St(),(pi,0,0),g,8);return g
def haze(ys,c,k):
    hz=bpy.data.materials.new('hz');hz.use_nodes=True;n=hz.node_tree.nodes;l=hz.node_tree.links;n.remove(n['Principled BSDF']);tr=n.new('ShaderNodeBsdfTransparent');em=n.new('ShaderNodeEmission');em.inputs[0].default_value=lin(c);em.inputs[1].default_value=.9;mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=k;l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    for y in ys:o=ob(mesh('hz',[(-900,y,-400),(900,y,-400),(900,y,600),(-900,y,600)],[(0,1,2,3)]),hz);o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
