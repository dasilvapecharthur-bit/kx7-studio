# the sunlit limestone town and its endless staircase, all in pieces that can be reused
from core import *
import cv2
R=random.Random(11);LIME='#efdcbb';ST=lambda c=LIME,**k:mat(c,'stone',None,.22,1.1,**k);PL=lambda c:mat(c,'plaster',None,.20,.9);WD=lambda c:mat(c,'wood',None,.55,1.);GO=lambda:mat('#cf9c3c','metal',None,1.,.6,1.);IR=lambda:mat('#2c2826','metal',.5,1.,.6,.8);CL=lambda c:mat(c,'weave',None,.45,.8,sheen=.3)
C_={}
def once(k,f):
    if k not in C_:C_[k]=f()
    return C_[k]
def arch(w,h,t,d,n=14):# arched band : inner half width w, springing height h, thickness t, depth d
    v=[];P=[(-w,0),(-w,h)]+[(-w*cos(pi*i/n),h+w*sin(pi*i/n)) for i in range(1,n)]+[(w,h),(w,0)];
    Q=[(-w-t,0),(-w-t,h)]+[(-(w+t)*cos(pi*i/n),h+(w+t)*sin(pi*i/n)) for i in range(1,n)]+[(w+t,h),(w+t,0)];m=len(P);F=[];U=[]
    for y in(-d,0):
        for L in(P,Q):v+=[(x,y,z) for x,z in L]
    q=lambda a,b,c,e,uu:(F.append([a,b,c,e]),U.append(uu))
    for i in range(m-1):
        s=i*.35;q(i,i+1,m+i+1,m+i,[(0,s),(0,s+.35),(t,s+.35),(t,s)]);q(i,2*m+i,2*m+i+1,i+1,[(0,s),(d,s),(d,s+.35),(0,s+.35)]);q(m+i,m+i+1,3*m+i+1,3*m+i,[(0,s),(0,s+.35),(d,s+.35),(d,s)])
    return np.array(v),F,U
def archfill(w,h,y=0.,n=14):
    P=[(-w,0),(-w,h)]+[(-w*cos(pi*i/n),h+w*sin(pi*i/n)) for i in range(1,n)]+[(w,h),(w,0)];return np.array([(x,y,z) for x,z in P]),[list(range(len(P)))[::-1]],[[(x,z) for x,z in P[::-1]]]
def window(kind,col,lit,box):
    def f():
        b=MB();w,h=(.62,1.35) if kind=='arch' else (.66,1.7);S=ST('#fff0d2')
        if kind=='arch':b.add(arch(w,h,.17,.16),S);b.add(archfill(w,h,-.02),mat('#ffcf7a' if lit else '#1c3a48',None,.12,emit=2.2 if lit else 0))
        else:[b.add(rbox(*q,.03,2),S,None,p) for q,p in(((.17,.16,h+.2),(-w-.08,-.08,h/2)),((.17,.16,h+.2),(w+.08,-.08,h/2)),((2*w+.5,.22,.22),(0,-.1,h+.1)))];b.add(rbox(2*w,.03,h,.01,1),mat('#ffcf7a' if lit else '#1c3a48',None,.12,emit=2.2 if lit else 0),None,(0,-.02,h/2))
        W=WD('#7a4a2a');[b.add(rbox(*q,.015,1),W,None,p) for q,p in(((.07,.07,h+w*.8),(0,-.06,(h+w*.8)/2)),((2*w,.07,.07),(0,-.06,h*.5)),((2*w,.07,.07),(0,-.06,h)))]
        b.add(rbox(2*w+.70,.42,.14,.04,2),S,None,(0,-.18,-.08));C=WD(col)
        for e in(-1,1):# shutters, half open
            o=e*(w+.17);b.add(rbox(.72,.07,h+.1,.02,2),C,None,(o+e*.33,-.20,h/2+.02),(0,0,e*.32));[b.add(rbox(.54,.03,.07,.01,1),C,None,(o+e*.33,-.25,.25+.2*k),(-.5,0,e*.32)) for k in range(int(h/.2)-1)]
        if box:
            b.add(rbox(1.5,.34,.30,.04,2),WD('#8a5232'),None,(0,-.42,.12));r=random.Random(box);G=mat('#4c7a34',None,.6);FL=[mat(c,None,.55) for c in(('#d8326a','#f07aa0') if box%2 else('#f2a020','#e8502a'))]
            for i in range(80):x=r.uniform(-.75,.75);z=r.uniform(.25,.62)-.55*(r.random()<.3);b.add(ball(r.uniform(.05,.085),6,4,(1,1,.7)),G if i%5<3 else FL[i%2],None,(x,-.45-r.uniform(-.12,.22),z))
        return b.mesh('win',True,.7)
    return once(('w',kind,col,lit,box),f)
def door(col,k=0):
    def f():
        b=MB();S=ST('#fff0d2');w,h=.95,2.7;b.add(arch(w,h,.32,.30),S);b.add(archfill(w,h,-.05),WD(col));G=IR()
        for z in(.7,2.2):b.add(rbox(1.7,.05,.13,.02,1),G,None,(0,-.09,z));[b.add(ball(.05,8,5),GO(),None,(-.72+.24*i,-.12,z)) for i in range(7)]
        b.add(rbox(.05,.05,3.6,.01,1),G,None,(0,-.07,1.8));b.add(tube([(.42+.14*cos(a),-.16,1.55+.14*sin(a)) for a in np.linspace(0,2*pi,13)],[.03]*13,6,res=1),GO());
        b.add(rbox(2.9,1.0,.22,.05,2),S,None,(0,-.45,.05));b.add(rbox(2.4,.6,.22,.05,2),S,None,(0,-.28,.22));return b.mesh('door',True,.7)
    return once(('d',col),f)
def balcony():
    def f():
        b=MB();S=ST('#fff0d2');b.add(rbox(3.2,1.1,.2,.05,2),S,None,(0,-.55,0));[b.add(rbox(.28,.7,.5,.06,2),S,None,(x,-.35,-.32)) for x in(-1.2,1.2)]
        prof=[(.14,0,0,.10,.10),(.3,0,0,.13,.13),(.55,0,0,.06,.06),(.8,0,0,.11,.11),(1.0,0,0,.07,.07)]
        for i in range(9):b.add(loft(prof,10,2.,(0,0)),S,None,(-1.44+.36*i,-1.0,0))
        for e in(-1,1):[b.add(loft(prof,10,2.,(0,0)),S,None,(e*1.44,-.34*k-.1,0)) for k in range(1,3)];b.add(rbox(.16,1.0,.12,.03,2),S,None,(e*1.44,-.52,1.05))
        b.add(rbox(3.1,.18,.13,.03,2),S,None,(0,-1.0,1.06));return b.mesh('bal',True,.7)
    return once('bal',f)
def awning(c,w=3.2):
    def f():
        b=MB();n=9
        for i in range(n):
            x0=-w/2+w*i/n;x1=x0+w/n;P=[(0,0),(-.55,-.16),(-1.1,-.42),(-1.6,-.78),(-1.62,-.98)];v=[];F=[];U=[]
            for y,z in P:v+=[(x0,y,z),(x1,y,z)]
            v.append(((x0+x1)/2,-1.62,-1.14));F=[[2*k,2*k+2,2*k+3,2*k+1] for k in range(4)]+[[8,10,9]];U=[[(x0,k*.5),(x0,k*.5+.5),(x1,k*.5+.5),(x1,k*.5)] for k in range(4)]+[[(0,0),(.2,.2),(.4,0)]];b.add((np.array(v),F,U),CL(c if i%2 else '#f6ead2'))
        for e in(-1,1):b.add(tube([(e*w/2,-.02,-1.),(e*w/2,-1.58,-.82)],[.03,.03],6),IR())
        return b.mesh('awn',False)
    return once(('a',c,w),f)
def lantern(hang=1):
    def f():
        b=MB();I=IR();E=mat('#ffb850',None,.4,emit=9.);b.add(loft([(-.55,0,0,.10,.10),(-.5,0,0,.17,.17),(-.1,0,0,.24,.24)],6,2.),E)
        for i in range(6):a=2*pi*(i+.5)/6;b.add(tube([(.18*cos(a),.18*sin(a),-.52),(.26*cos(a),.26*sin(a),-.08)],[.022,.022],5),I)
        b.add(loft([(-.09,0,0,.30,.30),(-.04,0,0,.30,.30),(.10,0,0,.14,.14),(.22,0,0,.04,.04)],6,2.),I);b.add(ball(.05,8,5),I,None,(0,0,-.60))
        if hang:b.add(tube([(0,0,.2),(0,0,.35),(0,.35,.5),(0,.72,.35),(0,.8,0)],[.03]*5,6),I)
        return b.mesh('lan',True,.6)
    return once(('l',hang),f)
def leaves(n,sx,sy,sz,cols,seed,sz_=.12,name='lv',fall=0.):
    r=random.Random(seed);b=MB();P=[([],[],[]) for _ in cols]
    for i in range(n):
        x,y,z=[max(-1,min(1,r.gauss(0,.45))) for _ in range(3)];c=V((x*sx,y*sy,z*sz-fall*abs(x)**2));q=P[int(r.random()**1.4*len(cols))];a=V((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-.4,1))).normalized();t=a.orthogonal().normalized();t=(Matrix.Rotation(r.uniform(0,6.3),3,a)@t);u=a.cross(t);s=sz_*r.uniform(.7,1.4);k=len(q[0]);q[0].extend([tuple(c-t*s),tuple(c+u*s*.55+a*s*.15),tuple(c+t*s*1.1),tuple(c-u*s*.55+a*s*.15)]);q[1].append([k,k+1,k+2,k+3]);q[2].append([(0,.5),(.5,1),(1,.5),(.5,0)])
    for q,c in zip(P,cols):
        if q[0]:b.add((np.array(q[0]),q[1],q[2]),mat(c,None,.55))
    return b.mesh(name,False)
def building(x,y,yaw,w,d,fl,style,seed,z0=0.,shop=None,detail=2):
    r=random.Random(seed);cols=['#f4e2c2','#efcf9c','#f6e9d6','#eab98a','#e8cdb0','#f2d6a8'];sh=['#1f7f86','#2c5fa0','#b8452c','#3f7a4a','#8a3a5a','#c98a24'][seed%6];H=3.9*fl+.6;b=MB();S=ST();W=ST(cols[seed%6]) if style%2 else PL(cols[seed%6]);Mx=Matrix.Translation((x,y,z0))@Matrix.Rotation(yaw,4,'Z')
    def put(me,p,rz=0.,s=1.):o=inst(me,(0,0,0));o.matrix_world=Mx@Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4);return o
    b.add(rbox(w,d,H,.10,2),W,None,(0,d/2,H/2));b.add(rbox(w+.24,d+.24,.75,.08,2),S,None,(0,d/2,.30))
    for f in range(1,fl+1):b.add(rbox(w+.26,d+.26,.20,.06,2),S,None,(0,d/2,3.9*f+.45))
    for e in(-1,1):# corner stones
        for k in range(int(H/.62)):b.add(rbox((.62,.42)[k%2],(.42,.62)[k%2],.54,.05,2),S,None,(e*(w/2-(.27,.17)[k%2]),(.15,.25)[k%2],.8+.62*k)) if .8+.62*k<H-.3 else 0
    n=max(1,int(w/2.9));sx=w/n
    if detail>1:[b.add(rbox(.20,.24,.24,.03,1),S,None,(-w/2+.3+.45*k,-.10,H-.30)) for k in range(int((w-.3)/.45))]
    b.add(rbox(w+.5,d+.5,.26,.08,2),S,None,(0,d/2,H+.02))
    for f in range(fl):
        z=3.9*f+1.25
        for i in range(n):
            X=-w/2+sx*(i+.5)
            if f==0 and i==n//2 and shop is None:put(door(sh),(X,-.02,.12));put(lantern(),(X+1.65,-.80,3.5));continue
            if f==0 and shop:
                if i==0:put(door(sh),(X,-.02,.12));continue
                put(window('sq',sh,1,0),(X,-.02,z-.1),0,1.12);put(awning(shop,min(3.4,sx*.98)),(X,-.05,3.75));continue
            lit=r.random()<.42;put(window(('arch','sq')[(f+style)%2],sh,lit,r.choice([0,1,2,3]) if detail>1 else 0),(X,-.02,z+.35*(f==0)))
            if f and detail>1 and r.random()<.30:put(balcony(),(X,-.02,z-.45))
        if detail>1:
            for e in(-1,1):# side windows
                for k in range(max(1,int(d/3.4))):o=put(window(('arch','sq')[f%2],sh,r.random()<.4,0),(e*(w/2+.02),1.8+3.2*k,z),e*pi/2)
    k=(style+seed)%4
    if k==0:# dome
        q=min(w,d)*.40;b.add(loft([(H,0,d/2,q,q),(H+.8,0,d/2,q,q)],36,2.,(0,0)),S);b.add(loft([(H+.8,0,d/2,q*1.08,q*1.08),(H+.95,0,d/2,q*1.08,q*1.08)],36,2.),S);b.add(loft([(H+.95+q*1.12*sin(a),0,d/2,q*cos(a)+.01,q*cos(a)+.01) for a in np.linspace(0,pi/2,9)],36,2.,(0,0),sub=2),mat(['#2a8a90','#d9a03a','#c4552e'][seed%3],'tile',None,.35,1.));b.add(tube([(0,d/2,H+.9+q*1.1),(0,d/2,H+2.1+q*1.1)],[.09,.02],8),GO());b.add(ball(.22,12,8),GO(),None,(0,d/2,H+1.35+q*1.1))
    elif k==1:# tiled hip roof
        ov=.55;v=[(-w/2-ov,-ov,H+.1),(w/2+ov,-ov,H+.1),(w/2+ov,d+ov,H+.1),(-w/2-ov,d+ov,H+.1),(-w/2+d*.42,d/2,H+2.3),(w/2-d*.42,d/2,H+2.3)] if w>d*.9 else [(-w/2-ov,-ov,H+.1),(w/2+ov,-ov,H+.1),(w/2+ov,d+ov,H+.1),(-w/2-ov,d+ov,H+.1),(0,d*.4,H+2.3),(0,d*.6,H+2.3)]
        if w>d*.9:F=[[0,1,5,4],[2,3,4,5],[1,2,5],[3,0,4]]
        else:F=[[0,1,4],[2,3,5],[1,2,5,4],[3,0,4,5]]
        U=[]
        for f in F:
            p=[V(v[i]) for i in f];a=(p[1]-p[0]).normalized();nn=a.cross(p[2]-p[0]).normalized();c=nn.cross(a);U.append([((q-p[0]).dot(a),(q-p[0]).dot(c)) for q in p])
        b.add((np.array(v),F,U),mat('#c8603a','tile',None,.28,1.4));b.add(rbox(.9,.9,1.9,.06,2),S,None,(w*.28,d*.6,H+1.6));b.add(rbox(1.15,1.15,.2,.05,2),S,None,(w*.28,d*.6,H+2.55))
    else:# terrace with parapet, plants
        for e in(-1,1):b.add(rbox(.28,d,.9,.06,2),W,None,(e*(w/2-.14),d/2,H+.45))
        for i in range(int(w/.9)):b.add(rbox(.5,.3,.42,.05,2),S,None,(-w/2+.5+.9*i,.12,H+.72))
        b.add(rbox(w,.28,.55,.06,2),W,None,(0,.14,H+.26))
        if detail>1:
            for i in range(3):put(once(('bush',i),lambda i=i:leaves(420,.75,.75,.7,['#4f7d38','#6d9a44','#2f5c30'],i,.15)),(r.uniform(-w*.35,w*.35),r.uniform(1,d-1),H+1.0),0,1.3)
    b.obj('bld',True,.7).matrix_world=Mx
    if detail>1 and r.random()<.65:# bougainvillea
        o=put(once(('bou',seed%3),lambda:leaves(1500,1.5,.32,2.2,['#d42a78','#e85a9a','#f08ab8','#4f7d38'],seed,.13)),(r.choice([-1,1])*(w/2-.9),-.25,r.uniform(3.6,5.5)))
    return H+z0
def crate(kind):
    def f():
        b=MB();W=WD('#a8703c')
        for z in(.12,.40,.68):[b.add(rbox(1.3,.06,.20,.02,1),W,None,(0,e*.42,z)) for e in(-1,1)];[b.add(rbox(.06,.84,.20,.02,1),W,None,(e*.64,0,z)) for e in(-1,1)]
        [b.add(rbox(.09,.09,.8,.02,1),W,None,(x,y,.4)) for x in(-.58,.58) for y in(-.36,.36)];b.add(rbox(1.2,.8,.06,.01,1),W,None,(0,0,.45));r=random.Random(kind)
        c=[('#f08a1c',.15),('#c8281e',.14),('#7ea83a',.19),('#6a2a5a',.11)][kind%4];m=mat(c[0],'skin',.38,1.,.6,coat=.2)
        for i in range(48 if c[1]<.16 else 24):b.add(ball(c[1]*r.uniform(.9,1.1),12,8),m,None,(r.uniform(-.48,.48),r.uniform(-.28,.28),.60+.24*(i/48)))
        return b.mesh('crate',True,.7)
    return once(('c',kind),f)
def pot(k):
    def f():
        s=1+.15*k;b=MB();b.add(loft([(0,0,0,.28*s,.28*s),(.25*s,0,0,.46*s,.46*s),(.75*s,0,0,.52*s,.52*s),(1.15*s,0,0,.26*s,.26*s),(1.3*s,0,0,.24*s,.24*s),(1.42*s,0,0,.34*s,.34*s)],28,2.),mat(['#c06a3c','#2a7f8a','#e0b070'][k%3],'plaster',.4 if k%3==1 else None,.6,.8,coat=.3 if k%3==1 else 0));b.add(loft([(.80*s,0,0,.525*s,.525*s),(.92*s,0,0,.47*s,.47*s)],28,2.,(0,0)),mat('#f4e8d0','plaster',None,.6));return b.mesh('pot')
    return once(('p',k),f)
def stall(c,seed):
    def f():
        b=MB();W=WD('#8a5630');[b.add(rbox(.16,.16,h,.03,2),W,None,(x,y,h/2)) for x in(-2,2) for y,h in((-.9,3.9),(.9,4.5))];b.add(rbox(4.3,2.0,.14,.03,2),W,None,(0,0,1.75));b.add(rbox(4.2,.10,.55,.02,2),CL(c),None,(0,-1.0,1.55));n=11
        for i in range(n):
            x0=-2.4+4.8*i/n;x1=x0+4.8/n;v=[];P=[(1.2,4.65),(.4,4.55),(-.5,4.25),(-1.4,3.85),(-1.42,3.55)]
            for y,z in P:v+=[(x0,y,z),(x1,y,z)]
            F=[[2*k,2*k+2,2*k+3,2*k+1] for k in range(4)];U=[[(x0,k*.8),(x0,k*.8+.8),(x1,k*.8+.8),(x1,k*.8)] for k in range(4)];b.add((np.array(v),F,U),CL(c if i%2 else '#f6ead2'))
        return b.mesh('stall',True,.5)
    return once(('s',c),f)
def rope(a,b_,sag,n=24):a,b_=V(a),V(b_);return [tuple(a.lerp(b_,i/n)-V((0,0,sag*4*(i/n)*(1-i/n)))) for i in range(n+1)]
def cloud(seed):
    def f():
        r=random.Random(seed);b=MB()
        for i in range(26):x=r.gauss(0,1.);s=r.uniform(.45,.95)*(1.15-.35*abs(x));b.add(ball(max(.3,s),20,12,(1,1,.85)),mat('#fff6ec',None,1.,emit=.10),None,(x*2.2,r.gauss(0,.45),max(-.1,s*.55-.1)))
        me=b.mesh('cloud');o=inst(me,(0,0,0));a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=.075;q=o.modifiers.new('s','SMOOTH');q.factor=.5;q.iterations=5
        for sz,st_ in((.9,.34),(.35,.15)):t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=sz;t.noise_depth=2;d=o.modifiers.new('d','DISPLACE');d.texture=t;d.strength=st_;d.mid_level=.45;d.texture_coords='GLOBAL'
        o.modifiers.new('s2','SMOOTH').iterations=2;bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());m2=bpy.data.meshes.new_from_object(e);m2.materials.clear();m2.materials.append(mat('#fff6ec',None,1.,emit=.10));m2.shade_smooth();bpy.data.objects.remove(o);return m2
    return once(('cl',seed),f)
STEPS=[]
def stairpath(i):# step i -> x,y,z,yaw
    s=i*.95;L=30.
    if s<L:return 0.,27.+s,.55*i,0.
    r=34.;a=(s-L)/r;return r*(1-cos(a)),27.+L+r*sin(a),.55*i,-a
def staircase(n=470):
    V_=[]
    cols=['#f3e2c4','#e8c998','#f7ecd8','#d9b98c','#eccfae','#cfd8d4','#e2b49a']
    r=random.Random(4)
    for k,c in enumerate(cols):
        b=MB();b.add(rbox(9.2,1.35,.62,.07,3),ST(c));b.add(rbox(1.0,.06,.30,.02,1),mat('#9a7a52','stone',None,.5),None,((k-3)*1.05,-.66,.02));g=GO() if k in(1,4) else mat('#a8885c','plaster')
        b.add(tube([((k-3)*1.05+.13*cos(a)*(1+.5*(j%2)*(k%3>0)),-.70,.02+.10*sin(a)) for j,a in enumerate(np.linspace(0,2*pi,11))],[.018]*11,5,res=1),g);V_.append(b.mesh('step',True,.7))
    for i in range(n):
        x,y,z,a=stairpath(i);inst(V_[r.randrange(7)],(x+r.uniform(-.12,.12),y,z+r.uniform(-.03,.03)-.31+.55),(0,0,a+r.uniform(-.006,.006)))
    # arches that carry the stairs
    for i in range(14,130,13):
        x,y,z,a=stairpath(i);h=z-1.2
        if h<1:continue
        b=MB()
        for e in(-1,1):b.add(rbox(1.9,2.6,h,.12,2),ST('#e9d2ac'),None,(e*3.4,0,-h/2));b.add(rbox(2.3,3.0,.5,.1,2),ST('#fff0d2'),None,(e*3.4,0,-3.6))
        b.add(arch(2.45,-3.2 if h<4 else -3.4,.9,2.4),ST('#f3e2c4'),None,(0,1.2,0)) if h>4 else 0;o=b.obj('pier',True,.7);o.location=(x,y,z-.35);o.rotation_euler=(0,0,a)
    # balustrade lamps on both sides
    for i in range(4,n,9):
        x,y,z,a=stairpath(i)
        for e in(-1,1):inst(once('lp',lambda:(lambda b:(b.add(rbox(.55,.55,.9,.08,2),ST('#fff0d2'),None,(0,0,.45)),b.add(rbox(.75,.75,.16,.05,2),ST('#fff0d2'),None,(0,0,.95)),b.add(ball(.30,16,10),mat('#ffc05a',None,.5,emit=5.),None,(0,0,1.32)),b.mesh('lp',True,.7))[-1])(MB())),(x+e*4.35*cos(a),y+e*4.35*sin(a),z+.5),(0,0,a))
def skyimg():
    h,w=512,1024;v=np.linspace(1,-1,h)[:,None]*np.ones((1,w));el=v*pi/2;az=np.linspace(-pi,pi,w)[None]*np.ones((h,1));t=np.clip(np.sin(el),0,1);L=lambda c:np.array(lin(c));A=L('#ffd9a0')*1.25;B=L('#f2b6a0')*.95;C=L('#5aa6d6')*.75;D_=L('#1d5fae')*.55;k=t[...,None]
    s=lambda a,b:(lambda x:x*x*(3-2*x))(np.clip((k-a)/(b-a),0,1));I=A*(1-s(0,.12))+B*s(0,.12);I=I*(1-s(.10,.36))+C*s(.10,.36);I=I*(1-s(.36,.95))+D_*s(.36,.95);I=np.where(v[...,None]<0,L('#d8b88a')*.6,I)
    sd=np.array(SUN);d=np.dstack([np.cos(el)*np.sin(az),np.cos(el)*np.cos(az),np.sin(el)]);c=np.clip((d*sd).sum(2),0,1)[...,None];I=I+L('#ffb860')*(c**10*.9+c**120*5)
    im=bpy.data.images.new('sky',w,h,float_buffer=True);px=np.ones((h,w,4),np.float32);px[...,:3]=np.roll(I,0,1)[::-1];im.pixels.foreach_set(px.ravel());im.pack();return im
SUN=np.array((-.42,.60,.66));SUN=SUN/np.linalg.norm(SUN)
def sky(sc,st_=.95):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=skyimg();nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=st_
    g=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,-pi/2);nt.links.new(g.outputs['Generated'],mp.inputs[0]);nt.links.new(mp.outputs[0],e.inputs[0]);w.cycles.sampling_method='NONE'
    l=bpy.data.lights.new('sun','SUN');l.energy=8.;l.color=(1,.76,.47);l.angle=.02;o=bpy.data.objects.new('sun',l);o.rotation_euler=V(-SUN).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
def build():
    # ground
    b=MB();b.add(rbox(120,120,.4,.02,1,cut=1),mat('#ecd6ae','pave',None,.17,.8),None,(0,20,-.2));b.obj('ground')
    b=MB();
    for i,(r0,r1,c) in enumerate(((9.6,10.3,'#c86a44'),(6.2,6.6,'#2f8a90'),(2.2,2.5,'#c86a44'))):
        n=64;v=[];F=[];U=[]
        for k in range(n):a=2*pi*k/n;v+=[(r0*cos(a),r0*sin(a),.012),(r1*cos(a),r1*sin(a),.012)]
        for k in range(n):q=(k+1)%n;F.append([2*k,2*k+1,2*q+1,2*q]);U.append([(0,k*.6),(r1-r0,k*.6),(r1-r0,k*.6+.6),(0,k*.6+.6)])
        b.add((np.array(v),F,U),mat(c,'stone',None,.45,1.))
    b.obj('ring')
    # houses : two sides, three rows
    k=0;tops=[]
    for side in(-1,1):
        y=-26
        while y<62:
            w=R.uniform(7.5,11.);x=side*(16.5+R.uniform(0,1.6)-(1.5 if y>28 else 0)*0);fl=R.choice([2,2,3]);h=building(x,y+w/2,side*pi/2*-1,w,8.5,fl,k,k,0,['#c8402e','#2a7f8a',None,'#d8941e'][k%4]);tops.append((x,y+w/2,h,side));y+=w+.5;k+=1
        y=-24
        while y<70:w=R.uniform(8,12);building(side*(28+R.uniform(0,2)),y+w/2,-side*pi/2,w,9,R.choice([4,5,5]),k,k,0,None,1);y+=w+.4;k+=1
        y=-20
        while y<80:w=R.uniform(9,13);building(side*(41+R.uniform(0,3)),y+w/2,-side*pi/2,w,10,R.choice([6,7,8]),k,k,0,None,1);y+=w+.6;k+=1
    for i,x in enumerate((-34,-23,-12,0,12,23,34)):building(x,-36,pi,10.5,8,R.choice([3,4,4]),i,60+i,0,None,2)
    for s_ in(-1,1):# feet of the stairs : houses behind
        for i in range(3):building(s_*(11.5+9*i),46+4*i,0,8.6,8,4+i,i+(s_>0),80+i+3*(s_>0),0,None,2)
    # towers with domes far away
    for i,(x,y,h) in enumerate(((-22,88,44),(30,96,52),(-52,70,40),(58,64,46),(-8,120,60))):
        b=MB();b.add(rbox(8,8,h,.2,2),ST('#f0dcb8'),None,(0,0,h/2));[b.add(rbox(9,9,.6,.15,2),ST('#fff0d2'),None,(0,0,z)) for z in np.arange(8,h+1,8)];b.add(loft([(h+4.6*sin(a),0,0,4.3*cos(a)+.01,4.3*cos(a)+.01) for a in np.linspace(0,pi/2,9)],32,2.,(0,0)),mat(('#2a8a90','#d9a03a')[i%2],'tile',None,.2));b.add(tube([(0,0,h+4),(0,0,h+8)],[.25,.03],8),GO());o=b.obj('tower',True,.7);o.location=(x,y,0)
    staircase()
    # market
    for i,(x,y,a,c) in enumerate(((-11.6,3,pi/2,'#c8402e'),(-11.8,10,pi/2,'#d8941e'),(11.6,1,-pi/2,'#2a7f8a'),(11.9,8.5,-pi/2,'#c8402e'),(-11.4,-6,pi/2,'#3f7a4a'),(11.4,-7,-pi/2,'#d8941e'),(-11.6,18,pi/2,'#2a7f8a'),(11.8,17,-pi/2,'#8a3a5a'))):
        inst(stall(c,i),(x,y,0),(0,0,a));
        for j in range(3):q=V((-1.35+1.35*j,.05,1.80));q=Matrix.Rotation(a,3,'Z')@q;inst(crate(i+j),(x+q.x,y+q.y,q.z),(0,0,a),.95)
        for j in range(3):q=Matrix.Rotation(a,3,'Z')@V((-1.7+1.6*j,-1.75-R.uniform(0,.5),0));inst(crate(i*2+j) if j%2 else pot(i+j),(x+q.x,y+q.y,0),(0,0,a+R.uniform(-.4,.4)),R.uniform(.9,1.15))
    for i in range(26):
        s_=R.choice([-1,1]);inst(pot(i),(s_*R.uniform(13.2,14.8),R.uniform(-22,30),0),(0,0,R.uniform(0,6)),R.uniform(.7,1.25))
    # olive trees in pots
    for i,(x,y) in enumerate(((-7.6,23.5),(7.6,23.5),(-13,26),(13,25.5),(-13.4,-13),(13.2,-14))):
        b=MB();b.add(loft([(0,0,0,.8,.8),(.9,0,0,1.0,1.0),(1.1,0,0,1.12,1.12),(1.25,0,0,1.12,1.12)],24,5.),ST('#fff0d2'));b.add(tube([(0,0,1.),(.15,0,2.),(-.1,.1,3.),(.2,0,4.1)],[.26,.2,.17,.1],9),WD('#6a5038'));o=b.obj('tree');o.location=(x,y,0);inst(once(('ol',i%2),lambda:leaves(2600,1.6,1.6,1.25,['#7a9a5a','#93ad70','#4f7440'],i,.17)),(x,y,4.9),(0,0,i))
    # ropes : lanterns, cloths, pennants
    for i,(y,z) in enumerate(((-12,10.5),(-2,12.5),(9,11),(19,13.5),(33,12))):
        P=rope((-16.6,y,z),(16.6,y+R.uniform(-3,3),z+R.uniform(-1,1)),2.2);b=MB();b.add(tube(P,[.035]*len(P),5,res=1),mat('#4a3c30',None,.8))
        for j in range(1,len(P)-1):
            p=P[j]
            if i%2==0:
                if j%2:inst(lantern(0),(p[0],p[1],p[2]-.2),(0,0,j),1.15)
            else:c=['#c8402e','#d8941e','#2a7f8a','#f6ead2','#8a3a5a'][j%5];v=np.array([(-.55,0,0),(.55,0,0),(0,.05,-1.25)]);b.add((v+np.array(p),[[0,1,2]],[[(0,0),(1,0),(.5,1)]]),CL(c))
        b.obj('rope',False)
    for i,(y,z) in enumerate(((3.5,8.6),(24.5,9.4),(-18,8.8))):# laundry
        P=rope((-16.6,y,z),(-9.5 if i<2 else 16,y+.5,z+.8),.7);b=MB();b.add(tube(P,[.03]*len(P),5,res=1),mat('#4a3c30',None,.8))
        for j in range(2,len(P)-2,3):p=P[j];b.add(tr(rbox(1.1,.05,1.5,.02,1,cut=4),(p[0],p[1],p[2]-.75),(R.uniform(-.1,.1),0,0)),CL(['#f6ead2','#9ac4d0','#e8a0a0','#e8d090'][j%4]))
        b.obj('wash')
    # dunes and clouds
    g=np.linspace(-1,1,140);X,Y=np.meshgrid(g*700,g*700+250);d=np.hypot(X,Y-15);Z=(np.sin(X*.011+np.sin(Y*.006)*1.7)*np.sin(Y*.009+.6)*22+np.abs(np.sin(X*.021+Y*.013))*10)*np.clip((d-85)/220,0,1)-.6;v=np.dstack([X,Y,Z]).reshape(-1,3);n=140;F=[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)];b=MB();b.add((v,F,[[(v[k][0],v[k][1]) for k in f] for f in F]),mat('#e8b878','sand',None,.03,1.));b.obj('dunes')
    for i in range(46):
        a=R.uniform(0,2*pi);d=R.uniform(110,420);inst(cloud(i%6),(d*sin(a)*1.1,60+d*cos(a),R.uniform(62,150)),(0,0,R.uniform(-.5,.5)),R.uniform(7,20)).visible_shadow=False
    for i in range(14):x,y,z,a=stairpath(170+i*16);inst(cloud(i%6),(x+R.uniform(-22,22),y+R.uniform(-10,10),z+R.uniform(-10,6)),(0,0,R.uniform(0,3)),R.uniform(4,8)).visible_shadow=False
def nosample():
    for m in bpy.data.materials:m.cycles.emission_sampling='NONE'
def fill(n,e,loc,to,c,size):
    l=bpy.data.lights.new(n,'AREA');l.energy=e;l.color=c;l.size=size;o=bpy.data.objects.new(n,l);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o);o.visible_camera=False;return o
def camera(p,q,lens,foc=None,fst=None):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);o.location=p;o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();c.lens=lens;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=3000;bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
    if foc:c.dof.use_dof=True;c.dof.focus_distance=foc;c.dof.aperture_fstop=fst or 2.8
    return o
if __name__=='__main__':
    import sys,time
    reset();sc=setup(540,960,16);t=time.time();build();sky(sc);nosample();print('build',time.time()-t,len(bpy.data.objects),sum(len(m.vertices) for m in bpy.data.meshes))
    sc.render.image_settings.file_format='JPEG'
    for i,(p,q,l) in enumerate((((0,-22,7),(0,30,16),24),((-5,14,3.2),(1,-10,3.6),26),((-9,-20,17),(4,40,24),20))):
        camera(p,q,l);sc.render.filepath=f'/home/claude/lab/st/v{i}.jpg';t=time.time();bpy.ops.render.render(write_still=True);print('T',time.time()-t)
