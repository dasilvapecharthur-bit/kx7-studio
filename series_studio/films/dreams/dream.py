# the town where dreams are still there in the morning : street by night, drowned district, bedroom, kitchen
from town import *
import town
SETS={};R2=random.Random(5)
def group(name,f):
    a=set(bpy.data.objects);f();SETS[name]=[o for o in bpy.data.objects if o not in a]
def ring(r,t,n=40,plane='xz',y=0):return tube([(r*cos(a),y,r*sin(a)) if plane=='xz' else (r*cos(a),r*sin(a),y) for a in np.linspace(0,2*pi,n+1)],[t]*(n+1),8,res=1)
def gable(w,d,h,H,ov=.7,c='#3a3f7a',n=7):# steep roof, a little curved at the bottom
    v=[];F=[];U=[]
    P=[(k/n,(1-k/n)*h-.35*sin(pi*k/n)*(h/5)) for k in range(n+1)]
    for e in(-1,1):
        o=len(v)
        for k,(u,z) in enumerate(P):
            for y in(-ov,d+ov):v.append((e*u*(w/2+ov),y,H+z+(.22*(u-.8)*5*(u>.8))))
        for k in range(n):
            f=[o+2*k,o+2*k+1,o+2*k+3,o+2*k+2];f=f if e>0 else f[::-1];F.append(f);q=[(v[i][1],k*1.0+(j in(2,3))) for j,i in enumerate(f if e>0 else f[::-1])];U.append(q if e>0 else q[::-1])
    return np.array(v),F,U
def house(x,y,yaw,w,d,fl,seed,z0=0.,lit=.6,detail=2,shop=None):
    r=random.Random(seed*7+1);cols=['#e6b8a0','#d8c28e','#9cc0b4','#d99a8a','#b8a8cc','#e8d4b0','#8fb0c8'];sh=['#2f4f8a','#8a2f4a','#2f7a6a','#c9822a','#5a3a7a','#a8402e'][seed%6];H=3.9*fl+.5;b=MB();T=WD('#4a2e22');S=ST('#c8b8a8');W=PL(cols[seed%7]);Mx=Matrix.Translation((x,y,z0))@Matrix.Rotation(yaw,4,'Z')
    def put(me,p,rz=0.,s=1.):o=inst(me,(0,0,0));o.matrix_world=Mx@Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(s,4);return o
    b.add(rbox(w,d,H,.10,2),W,None,(0,d/2,H/2));b.add(rbox(w+.3,d+.3,1.1,.10,2),S,None,(0,d/2,.45))
    if detail>1:
        for k in range(int(w/1.1)):b.add(rbox(1.0,.16,.42,.07,2),S,None,(-w/2+.6+1.1*k,-.14,.30+.5*(k%2)))
    for f in range(1,fl+1):b.add(rbox(w+.36,.34,.34,.05,2),T,None,(0,-.05,3.9*f+.35))
    for e in(-1,1):b.add(rbox(.36,.36,H,.05,2),T,None,(e*(w/2-.12),0,H/2))
    n=max(1,int(w/2.8));sx=w/n
    if detail>1:
        for f in range(1,fl):
            for i in range(n+1):b.add(rbox(.24,.22,3.9,.04,2),T,None,(-w/2+sx*i,-.03,3.9*f+2.2)) if 0<i<n else 0
            for e in(-1,1):b.add(rbox(.20,.18,2.2,.04,2),T,None,(e*(w/2-.62),-.03,3.9*f+1.35),(0,e*.45,0))
    # roof
    h=w*.72;RC=mat(['#39407c','#5c3568','#2c5a68','#7c3a3c'][seed%4],'tile',None,.34,1.4);b.add(gable(w,d,h,H),RC);b.add(gable(w*.97,d*.97,h*.97,H-.18,.7),T)
    v=np.array([(-w/2,0,H),(w/2,0,H),(0,0,H+h-.35),(-w/2,d,H),(w/2,d,H),(0,d,H+h-.35)]);b.add((v,[[0,1,2],[4,3,5]],[[(v[i][0],v[i][2]) for i in f] for f in([0,1,2],[4,3,5])]),W)
    for e in(-1,1):b.add(rbox(.30,.24,sqrt((w/2+.6)**2+h*h)+.1,.05,2),T,None,(e*(w/4+.18),-.68,H+h/2-.18),(0,-e*atan2(w/2+.6,h),0))
    b.add(ring(.95,.16),S,None,(0,-.05,H+h*.36));b.add((lambda q:(q[0],q[1],q[2]))(loft([(-.03,0,0,.92,.92),(.03,0,0,.92,.92)],24,2.)),mat('#ffd080',None,.2,emit=2.6) if seed%3 else mat('#1c3048',None,.15),None,(0,-.02,H+h*.36),(pi/2,0,0));[b.add(rbox(*q,.02,1),T,None,(0,-.10,H+h*.36)) for q in((1.8,.08,.08),(.08,.08,1.8))]
    # crooked chimney with a hat
    cx=w*.24*(1 if seed%2 else -1);b.add(tube([(cx,d*.55,H+h*.25),(cx+.1,d*.55,H+h*.62),(cx+.35*(seed%3-1),d*.55,H+h*.9),(cx+.15,d*.55,H+h*1.12)],[.42,.38,.36,.40],8,uv=1.),mat('#a8604a','stone',None,.5));b.add(loft([(0,0,0,.62,.62),(.18,0,0,.6,.6),(.7,0,0,.05,.05)],10,2.),IR(),None,(cx+.15,d*.55,H+h*1.12+.1))
    for f in range(fl):
        z=3.9*f+1.25
        for i in range(n):
            X=-w/2+sx*(i+.5)
            if f==0 and i==(seed%n) and shop is None:
                put(door(sh),(X,-.02,.12));put(lantern(),(X+1.35,-.80,3.45));continue
            if f==0 and shop:
                put(window('sq',sh,1,0),(X,-.02,z-.1),0,1.1);put(awning(shop,min(3.2,sx*.98)),(X,-.08,3.75));continue
            L=r.random()<lit;put(window(('arch','sq')[(f+seed)%2],sh,L,r.choice([0,1,2,3]) if detail>1 else 0),(X,-.02,z+.3*(f==0)))
        if detail>1:
            for e in(-1,1):
                for k in range(max(1,int(d/3.6))):put(window('sq',sh,r.random()<lit*.7,0),(e*(w/2+.02),1.8+3.3*k,z),e*pi/2)
    b.obj('house',True,.7).matrix_world=Mx
    if detail>1 and r.random()<.5:put(once(('ivy',seed%3),lambda:leaves(1300,1.2,.28,2.4,['#3c6a3a','#5a8a4a','#2f5438'],seed,.13)),(r.choice([-1,1])*(w/2-.8),-.22,r.uniform(3.,5.)))
def skyimg2(kind):
    h,w=(1536,3072) if kind=='night' else (512,1024);v=np.linspace(1,-1,h)[:,None]*np.ones((1,w));el=v*pi/2;k=np.clip(np.sin(el),0,1)[...,None];L=lambda c:np.array(lin(c));s=lambda a,b:(lambda x:x*x*(3-2*x))(np.clip((k-a)/(b-a),0,1));q=random.Random(2)
    P=dict(night=(('#e08a6a',.55),('#7a4a90',.42),('#26408a',.36),('#101c50',.30)),morning=(('#ffd8a0',1.5),('#ffb898',1.15),('#8cc0dc',.95),('#4a8cc8',.75)),rain=(('#a8b4c0',.75),('#8694a4',.62),('#64748a',.5),('#4c5a70',.42)),dawn=(('#ffc080',1.5),('#f08a90',.95),('#7a80c0',.62),('#34508a',.5)))[kind]
    A,B,C,D_=[L(c)*g for c,g in P];I=A*(1-s(0,.10))+B*s(0,.10);I=I*(1-s(.10,.34))+C*s(.10,.34);I=I*(1-s(.34,.95))+D_*s(.34,.95);I=np.where(v[...,None]<0,B*.35,I)
    if kind=='night':
        rg=np.random.default_rng(4);n=np.zeros((h,w))
        for sz in(4,8,16,32):n+=cv2.resize(rng_(rg,sz),(w,h),interpolation=cv2.INTER_CUBIC)/ (sz**.5)
        n=np.clip(n*1.2,0,1)[...,None]*np.clip(k*3,0,1);I=I+n*L('#6a58c8')*.35
        A_=np.zeros((h,w,3),np.float32)
        for i in range(2600):
            y=int(h*.5*(1-abs(rg.normal(0,.5))))%(h//2);x=int(rg.integers(0,w));A_[y,x]+=L(['#ffffff','#ffe8c0','#c0d8ff'][i%3])*rg.uniform(1,4)*(5 if i%40==0 else 1)
        I=I+cv2.GaussianBlur(A_,(0,0),.55)*1.6+cv2.GaussianBlur(A_,(0,0),2.2)*.9
    im=bpy.data.images.new('sky_'+kind,w,h,float_buffer=True);px=np.ones((h,w,4),np.float32);px[...,:3]=np.roll(I,0,1)[::-1];im.pixels.foreach_set(px.ravel());im.pack();return im
def rng_(rg,sz):return rg.normal(0,1,(sz//2,sz)).astype(np.float32)
WORLDS={}
def worlds():
    for k in('night','morning','rain','dawn'):
        w=bpy.data.worlds.new(k);w.use_nodes=True;nt=w.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=skyimg2(k);nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=1.;w.cycles.sampling_method='NONE';WORLDS[k]=w
def moon(loc,s=9.):
    b=MB();n=30;P=[];R_=[]
    for i in range(n+1):a=-1.9+3.8*i/n;P.append((s*cos(a),0,s*sin(a)));R_.append(.05+s*.24*max(0,cos(a/1.9*pi/2))**.7)
    b.add(tube(P,R_,20,1.,res=2,uv=.2),mat('#ffe2a0','stone',.8,.08,1.,emit=1.15));o=b.obj('moon');o.location=loc;o.rotation_euler=(0,.5,pi);return o
def whale():
    def f():
        b=MB();M=CL('#5a7fb0');b.add(loft([(-6.,0,1.6,.2,.12),(-4.5,0,.9,.9,.7),(-2,0,.2,2.2,2.),(1.5,0,0,3.0,2.7),(4.5,0,0,2.7,2.4),(6.2,0,.1,1.5,1.4),(6.7,0,.2,.2,.2)],32,2.4),M,None,(0,0,0),(-pi/2,0,0))
        b.add(loft([(-1.6,0,.0,1.4,.6),(1.5,0,0,2.5,1.0),(4.6,0,0,2.2,.9),(6.2,0,0,.8,.4)],24,2.4),CL('#e8d8b8'),None,(0,0,-2.0),(-pi/2,0,0))
        for e in(-1,1):b.add(tr(ball(1.,16,8,(1.6,.8,.18)),(e*3.2,-1.6,-1.2),(0,e*.5,e*-.3)),M);b.add(tr(ball(1.,16,8,(1.4,.7,.16)),(e*1.3,6.4,-1.5),(0,-e*.2,e*.5)),M);b.add(ball(.28,12,8),mat('#181420',None,.2,coat=.5),None,(e*2.62,-4.4,.35));b.add(ball(.09,8,5),mat('#ffffff',None,.3,emit=1.),None,(e*2.82,-4.55,.48))
        r=random.Random(3)
        for i in range(9):b.add(tr(rbox(1.2,.05,1.,.02,1),(r.uniform(-1.,1.),-2+i*.9,2.62-.09*abs(i-3)),(pi/2,0,r.uniform(-.4,.4))),CL(['#c8604a','#e0b050','#7ab09a'][i%3]))
        return b.mesh('whale',True,.8)
    return once('whale',f)
def teapot():
    def f():
        b=MB();P=mat('#e8e0d4','plaster',.25,.5,.3,coat=.5);BL=mat('#3a5aa8',None,.25,coat=.5)
        b.add(loft([(0,0,0,2.6,2.6),(.5,0,0,3.6,3.6),(3.,0,0,4.6,4.6),(5.5,0,0,3.6,3.6),(6.6,0,0,2.1,2.1)],40,2.),P);b.add(loft([(6.5,0,0,2.4,2.4),(6.9,0,0,2.3,2.3),(7.9,0,0,.9,.9),(8.1,0,0,.5,.5)],32,2.),BL);b.add(ball(.6,16,10),BL,None,(0,0,8.5))
        b.add(tube([(3.8,0,2.),(5.8,0,2.6),(6.6,0,4.4),(7.8,0,5.4)],[1.2,.85,.6,.55],16),P);b.add(tube([(-3.8,0,5.),(-6.2,0,5.4),(-6.6,0,3.2),(-4.2,0,1.8)],[.4,.45,.45,.4],12),BL)
        for z,r_ in((1.2,4.02),(4.9,4.0)):b.add(ring(r_,.13,48,'xy'),BL,None,(0,0,z))
        for i in range(12):a=2*pi*i/12;b.add(ball(.42,12,6,(1,.25,1)),BL,None,(4.62*cos(a),4.62*sin(a),3.),(0,0,a+pi/2))
        return b.mesh('teapot',True,.8)
    return once('teapot',f)
def duck():
    def f():
        b=MB();Y=mat('#ffc21c',None,.22,coat=.6);b.add(loft([(0,0,0,2.2,2.6),(.8,0,0,3.4,4.),(2.6,0,.2,3.5,4.2),(3.8,0,.9,2.2,2.8),(4.3,0,1.5,.8,1.)],36,2.3),Y);b.add(ball(2.3,28,18),Y,None,(0,-1.7,5.4));b.add(loft([(0,0,0,1.1,.9),(.5,0,.1,1.15,.7),(1.1,0,.2,.7,.25)],24,2.4),mat('#f2761c',None,.25,coat=.5),None,(0,-3.7,5.1),(pi/2,0,0))
        for e in(-1,1):b.add(ball(.34,14,10),mat('#141014',None,.12,coat=.8),None,(e*1.0,-3.55,6.0));b.add(ball(.11,8,6),mat('#ffffff',None,.3,emit=1.),None,(e*.93,-3.84,6.12));b.add(tr(ball(1.,18,10,(.5,1.9,1.1)),(e*3.2,.3,2.7),(-.25,0,0)),Y)
        b.add(tr(ball(1.,14,8,(.9,1.2,.5)),(0,4.1,3.5),(.8,0,0)),Y);return b.mesh('duck',True,.8)
    return once('duck',f)
def clocktower(x,y):
    b=MB();S=ST('#f0dcb8');T=WD('#4a2e22');b.add(rbox(8,8,34,.3,2),S,None,(0,0,17));[b.add(rbox(8.8,8.8,.7,.15,2),S,None,(0,0,z)) for z in(9,18,33.6)]
    for sx in(-1,1):b.add(rbox(1.0,1.0,34,.15,2),ST('#e0ccb8'),None,(sx*3.7,-3.8,17))
    b.add(loft([(0,0,0,3.55,3.55),(.25,0,0,3.55,3.55)],48,2.),mat('#ffe9b8',None,.4,emit=1.7),None,(0,-4.0,26.5),(pi/2,0,0));b.add(ring(3.7,.35,48),GO(),None,(0,-4.2,26.5))
    for i in range(12):a=2*pi*i/12;b.add(rbox(.22 if i%3 else .34,.12,.75 if i%3 else 1.05,.03,1),IR(),None,(2.95*sin(a),-4.35,26.5+2.95*cos(a)),(0,a,0))
    b.add(tube([(0,0,34),(.2,0,42),(-.3,0,50),(1.2,0,57)],[6.2,3.4,1.5,.1],8,uv=.5),mat('#2a8a90','tile',None,.34,1.4));b.add(ball(.7,16,10),GO(),None,(1.3,0,57.3));o=b.obj('tower',True,.7);o.location=(x,y,0);H=[]
    for n,l,wd in(('hh',1.9,.34),('mh',2.7,.24)):b=MB();b.add(rbox(wd,.14,l,.05,2),IR(),None,(0,0,l/2-.2));h=b.obj(n);h.location=(x,y-4.5-(.1 if n=='mh' else 0),26.5);H.append(h)
    return H
def boat():
    def f():
        b=MB();b.add(loft([(0,0,0,.5,1.5),(.45,0,0,.95,2.3),(.9,0,0,1.15,2.7)],28,2.3,(1,0)),WD('#a85a3a'));b.add(loft([(.86,0,0,1.18,2.74),(1.,0,0,1.2,2.78)],28,2.3,(0,0)),WD('#e8d8b8'));[b.add(rbox(1.9,.4,.1,.03,1),WD('#8a5230'),None,(0,y,.72)) for y in(-1,.9)];return b.mesh('boat',True,.7)
    return once('boat',f)
def bed(c1='#3f5fa8',c2='#e8c05a',L=5.2,W_=3.):
    b=MB();T=WD('#8a5230');b.add(rbox(W_+.3,L+.2,.35,.06,2),T,None,(0,0,.75));[b.add(rbox(.3,.3,1.5 if y<0 else 2.6,.08,2),T,None,(x*(W_/2+.05),y*(L/2),.75 if y<0 else 1.3)) for x in(-1,1) for y in(-1,1)];b.add(rbox(W_+.1,.2,1.5,.12,3),T,None,(0,L/2,1.7));b.add(rbox(W_+.1,.2,.8,.12,3),T,None,(0,-L/2,1.05))
    b.add(rbox(W_,L-.1,.55,.2,4),CL('#f0e6d4'),None,(0,0,1.15));b.add(rbox(W_*.72,1.1,.45,.2,5),CL('#fff6e6'),None,(0,L/2-.8,1.6),(.15,0,0))
    r=random.Random(3);n,m=6,7
    for i in range(n):
        for j in range(m):b.add(rbox(W_*1.12/n+.02,(L*.68)/m+.02,.16,.07,2),CL([c1,c2,'#c85a4a','#f0e0c0','#5a9a8a'][(i*2+j*3+r.randrange(2))%5]),None,(-W_*.56+W_*1.12*(i+.5)/n,-L/2+.15+L*.68*(j+.5)/m,1.50-.10*(i in(0,n-1))))
    for e in(-1,1):b.add(rbox(.14,L*.68,.7,.06,3),CL(c1),None,(e*(W_/2+.10),-L/2+.15+L*.34,1.15))
    return b.mesh('bed',True,.7)
MOVE={}
def street():
    b=MB();b.add(rbox(150,190,.4,.02,1,cut=1),mat('#ecd6ae','pave',None,.17,.8),None,(0,40,-.2));b.obj('ground');b=MB()
    for e in(-1,1):b.add(rbox(1.7,150,.34,.10,2,cut=30),ST('#f3e2c4'),None,(e*8.9,35,.02))
    b.obj('kerb');k=0
    for side in(-1,1):
        y=-34
        while y<66:w=R2.uniform(7.5,10.5);building(side*(10.4+R2.uniform(0,.9)),y+w/2,-side*pi/2,w,8.5,R2.choice([2,2,3]),k,k,0,['#c8402e','#2a7f8a',None,None,'#d8941e'][k%5]);y+=w+.45;k+=1
        y=-30
        while y<80:w=R2.uniform(8,12);building(side*(21.5+R2.uniform(0,2)),y+w/2,-side*pi/2,w,9,R2.choice([4,5,5]),k,k,0,None,1);y+=w+.4;k+=1
        y=-24
        while y<92:w=R2.uniform(9,13);building(side*(34+R2.uniform(0,3)),y+w/2,-side*pi/2,w,10,R2.choice([6,7,8]),k,k,0,None,1);y+=w+.6;k+=1
    for i,x in enumerate((-26,-15,-5,5,15,26)):building(x,-43,pi,10,8,R2.choice([3,4,5]),i,70+i)
    for i,x in enumerate((-22,-12.5,12.5,22)):building(x,80+abs(x)*.2,0,8.6,8,4+i%2,i,90+i)
    MOVE['hands']=clocktower(0,84)
    # what people dreamed, and it stayed
    inst(whale(),(-7,34,27),(0,.05,2.7),1.7);inst(teapot(),(-21,14,16.6),(0,.10,.5),1.25)
    o=set(bpy.data.objects);house(15,52,.7,7,7,2,33,0,.9,2);
    for q in [z for z in bpy.data.objects if z not in o]:q.matrix_world=Matrix.Translation((9,46,36))@Matrix.Rotation(pi+.22,4,'Y')@Matrix.Translation((-15,-52,0))@q.matrix_world
    for i,(p,q_) in enumerate((((-7,34,23),(-10,30,14)),((-7,42,24),(-9,48,13)),((14,46,31),(11,44,14)))):b=MB();P=rope(p,q_,.8);b.add(tube(P,[.07]*len(P),6,res=1),mat('#d8b070',None,.8));b.obj('cord')
    for i,(y,z) in enumerate(((-14,9.8),(-3,11),(8,10.2),(20,12),(34,11))):
        P=rope((-10.6,y,z),(10.6,y+R2.uniform(-2,2),z+R2.uniform(-1,1)),1.5);b=MB();b.add(tube(P,[.035]*len(P),5,res=1),mat('#3a3030',None,.8))
        for j in range(2,len(P)-1,3 if i%2 else 2):
            p=P[j]
            if i%2==0:inst(lantern(0),(p[0],p[1],p[2]-.2),(0,0,j),1.1)
            else:b.add(tr(rbox(1.0,.05,1.4,.02,1,cut=4),(p[0],p[1],p[2]-.7),(R2.uniform(-.1,.1),0,0)),CL(['#f6ead2','#9ac4d0','#e8a0a0','#e8d090'][j%4]))
        b.obj('rope')
    for y in range(-24,62,11):# street lamps
        for e in(-1,1):b=MB();b.add(loft([(0,0,0,.34,.34),(.5,0,0,.26,.26),(.7,0,0,.13,.13),(5.4,0,0,.10,.10)],12,2.),IR());b.add(tube([(0,0,5.3),(-e*.3,0,5.9),(-e*.95,0,5.8)],[.09,.08,.06],8),IR());o=b.obj('lamp');o.location=(e*8.3,y+(e>0)*5,0);inst(lantern(0),(e*8.3-e*.95,y+(e>0)*5,5.6),s=1.35)
    for i in range(24):e=R2.choice([-1,1]);inst((pot,crate)[i%3==0](i),(e*R2.uniform(8.4,9.3),R2.uniform(-28,58),.18),(0,0,R2.uniform(0,6)),R2.uniform(.7,1.1))
    for i in range(20):a=R2.uniform(-1.2,1.2);d=R2.uniform(130,300);inst(cloud(i%6),(d*sin(a),40+d*cos(a),R2.uniform(48,110)),(0,0,R2.uniform(-.5,.5)),R2.uniform(8,17)).visible_shadow=False
    for i in range(8):a=R2.uniform(2.2,4.1);d=R2.uniform(130,260);inst(cloud(i%6),(d*sin(a),d*cos(a),R2.uniform(48,100)),(0,0,0),R2.uniform(8,15)).visible_shadow=False
def sea():
    O=(400,0);n=150;g=np.linspace(-1,1,n);X,Y=np.meshgrid(g*70,g*70+20);Z=.16*np.sin(X*.55+np.sin(Y*.3)*1.3)+.12*np.sin(Y*.8+X*.25)+.06*np.sin(X*1.7-Y*1.1);v=np.dstack([X,Y,Z]).reshape(-1,3);F=[[j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i] for j in range(n-1) for i in range(n-1)];b=MB();b.add((v,F,[[(v[k][0],v[k][1]) for k in f] for f in F]),mat('#0f4a66',None,.10,coat=.6));o=b.obj('water');o.location=(400,0,0);MOVE['water']=o
    r=random.Random(9);k=120
    for i in range(20):
        a=-2.5+5.*i/19;d=(24 if i%2 else 37)+r.uniform(-2,3);house(400+d*sin(a),14+d*cos(a),pi-a+r.uniform(-.4,.4)+pi*0,r.uniform(7,9),7.5,3,k+i,-r.uniform(6.5,10.5),.35,2 if d<30 else 1)
    for i in range(7):inst(boat(),(400+r.uniform(-14,14),r.uniform(6,30),-.25),(r.uniform(-.06,.06),r.uniform(-.06,.06),r.uniform(0,6)),1.1)
    for i in range(16):a=2*pi*i/16;d=r.uniform(120,220);inst(cloud(i%6),(400+d*sin(a),d*cos(a),r.uniform(28,70)),(0,0,0),r.uniform(8,16)).visible_shadow=False
def roomshell(O,w,d,h,floor,wall,dado):
    b=MB();b.add(rbox(w,d,.3,.02,1,cut=6),floor,None,(0,0,-.15));b.add(rbox(.3,d,h,.02,1),wall,None,(-w/2-.15,0,h/2));b.add(rbox(.3,d,h,.02,1),wall,None,(w/2+.15,0,h/2))
    for s in(-1,1):b.add(rbox(.12,d,1.9,.03,1),dado,None,(s*(w/2-.05),0,.95));b.add(rbox(.22,d,.16,.05,2),dado,None,(s*(w/2-.08),0,1.95))
    T=WD('#5a3626');[b.add(rbox(w,.42,.42,.06,2),T,None,(0,y,h-.25)) for y in np.arange(-d/2+1,d/2,2.6)];b.add(rbox(w,d,.2,.02,1),PL('#c8b498'),None,(0,0,h+.1));b.obj('shell',True,.7).location=O
def backwall(O,w,h,y,wall,win=None):# wall with a hole for a window (x,z,ww,hh)
    b=MB();x,z,ww,hh=win or (0,0,0,0)
    if win:
        for q,p in(((w/2+x-ww/2,.3,h),(-w/2+(w/2+x-ww/2)/2,0,h/2)),((w/2-x-ww/2,.3,h),(w/2-(w/2-x-ww/2)/2,0,h/2)),((ww,.3,z),(x,0,z/2)),((ww,.3,h-z-hh),(x,0,h-(h-z-hh)/2))):b.add(rbox(*q,.02,1),wall,None,p)
        T=WD('#e8dcc4');[b.add(rbox(*q,.05,2),T,None,p) for q,p in(((ww+.6,.5,.26),(x,-.1,z-.1)),((ww+.5,.4,.26),(x,-.1,z+hh+.1)),((.26,.4,hh),(x-ww/2-.1,-.1,z+hh/2)),((.26,.4,hh),(x+ww/2+.1,-.1,z+hh/2)),((.12,.14,hh),(x,0,z+hh/2)),((ww,.14,.12),(x,0,z+hh/2)))]
    else:b.add(rbox(w,.3,h,.02,1),wall,None,(0,0,h/2))
    b.obj('back',True,.7).location=(O[0],O[1]+y,O[2])
def bedroom():
    O=V((800,0,0));W=PL('#4f6a94');roomshell(O,11,14,8.,mat('#a87048','wood',None,.5,1.1),W,WD('#e0d0b4'));backwall(O,11,8,7.1,W,(0,2.6,4.2,3.9));b=MB();b.add(rbox(11,.3,8,.02,1),W,None,(0,0,4));o=b.obj('front');o.location=O+V((0,-7.1,0));MOVE['bfront']=o
    inst(bed(),O+V((-2.9,3.6,0)),(0,0,0),1.,'bed');
    b=MB();E=mat('#ffe6a0',None,.4,emit=1.4)# stars on the wall and hanging
    r=random.Random(6)
    def star(s):
        P=[(s*(1 if i%2==0 else .45)*sin(pi*i/5),0,s*(1 if i%2==0 else .45)*cos(pi*i/5)) for i in range(10)];v=np.array([(x,-.05,z) for x,_,z in P]+[(0,-.14,0)]);F=[[i,(i+1)%10,10] for i in range(10)];return v,F,[[(0,0),(1,0),(.5,1)]]*10
    for i in range(34):e=r.choice([-1,1]);b.add(star(r.uniform(.12,.26)),E,None,(e*5.42,r.uniform(-6,6.4),r.uniform(2.6,7.4)),(0,0,-e*pi/2))
    for i in range(6):x,y=-3+i*.62,2.3+.7*sin(i*2);z=5.2+.5*(i%3);b.add(tube([(x,y,z),(x,y,7.7)],[.012,.012],4),IR());b.add(star(.34),E,None,(x,y,z-.3),(0,0,i));
    # shelf, books, toys, lamp, rug
    T=WD('#8a5230');b.add(rbox(3.,.7,.14,.03,2),T,None,(3.4,6.5,3.4));b.add(rbox(3.,.7,.14,.03,2),T,None,(3.4,6.5,5.0));x=2.1
    while x<4.7:w=r.uniform(.12,.26);b.add(rbox(w,.5,r.uniform(.8,1.2),.02,1),mat(r.choice(['#b8402e','#2f6a8a','#d8a030','#4a7a4a','#7a4a8a']),'leather',None,.6),None,(x,6.45,3.98));x+=w+.02
    b.add(rbox(1.5,1.5,1.5,.12,3),T,None,(.05,4.9,.75));b.add(loft([(0,0,0,.35,.35),(.1,0,0,.35,.35),(.2,0,0,.08,.08),(.9,0,0,.07,.07)],16,2.),GO(),None,(.05,4.9,1.5));b.add(loft([(0,0,0,.62,.62),(.8,0,0,.34,.34)],24,2.,(0,0)),mat('#ffd08a','weave',None,.6,emit=2.2),None,(.05,4.9,2.3))
    b.add(loft([(0,0,0,3.2,2.4),(.08,0,0,3.2,2.4)],40,2.2),mat('#b8483e','knit',None,.6),None,(1.,-.6,.0));b.add(loft([(0.05,0,0,2.5,1.8),(.1,0,0,2.5,1.8)],40,2.2),mat('#e8c878','knit',None,.6),None,(1.,-.6,.0))
    b.add(rbox(2.6,1.2,3.6,.1,2),WD('#6a8a9a'),None,(4.2,-3.2,1.8));[b.add(rbox(1.1,.08,3.,.04,2),WD('#e0d0b4'),None,(4.2-1.32-.0,-3.2+e*.0,1.8)) for e in(1,)]
    for i in range(7):b.add(rbox(.5,.5,.5,.06,2),WD(['#c8402e','#2a7f8a','#d8941e','#4a7a4a'][i%4]),None,(3.6+.55*(i%3)-.2*(i//3),1.6+.3*(i%2),.25+.5*(i//3)),(0,0,i*.4))
    b.obj('toys',True,.7).location=O;inst(whale(),O+V((3.3,6.4,5.6)),(0,0,1.8),.11)
def kitchen():
    O=V((1200,0,0));W=PL('#d8a866');FL=mat('#c8906a','tile',None,.22,.9);roomshell(O,13,15,8.4,mat('#b88a60','wood',None,.45,1.1),W,WD('#4f7f78'));backwall(O,13,8.4,7.6,W,(1.9,3.,3.4,3.3));b=MB();b.add(rbox(13,.3,8.4,.02,1),W,None,(0,0,4.2));o=b.obj('front');o.location=O+V((0,-7.6,0));MOVE['kfront']=o
    b=MB();T=WD('#8a5230');TE=WD('#4f7f78');S=ST('#e8dcc8')
    b.add(rbox(6.6,1.7,2.5,.08,2),TE,None,(2.4,6.6,1.25));b.add(rbox(6.8,1.9,.2,.05,2),S,None,(2.4,6.55,2.6));[b.add(rbox(1.4,.08,1.7,.05,2),WD('#6a9a90'),None,(-.1+1.6*i,5.72,1.3)) for i in range(4)];[b.add(ball(.09,8,6),GO(),None,(.4+1.6*i,5.62,1.5)) for i in range(4)]
    I=mat('#38343a','metal',.45,.6,.7,.7);b.add(rbox(2.8,2.1,2.7,.12,3),I,None,(-2.4,6.3,1.35));b.add(rbox(3.,2.3,.16,.04,2),I,None,(-2.4,6.3,2.76));b.add(rbox(1.5,.1,1.,.08,2),mat('#ff8a3a',None,.5,emit=.0),None,(-2.4,5.22,1.2));b.add(tube([(-2.4,6.9,2.8),(-2.4,6.9,8.4)],[.42,.42],16),I);[b.add(ring(.55,.05,24,'xy'),IR(),None,(-2.4+x,6.1,2.88)) for x in(-.7,.7)]
    # shelves, jars, hanging pans
    b.add(rbox(3.6,.7,.14,.03,2),T,None,(-4.6,7.1,5.1));r=random.Random(8)
    for i in range(6):c=['#e8c05a','#c85a3a','#7aa06a','#e8e0d0','#5a7aa8','#d890a0'][i];b.add(loft([(0,0,0,.2,.2),(.5,0,0,.23,.23),(.6,0,0,.15,.15),(.72,0,0,.18,.18)],16,2.),mat(c,None,.25,coat=.4),None,(-6.0+.52*i,7.05,5.17))
    b.add(tube([(-3.6,5.2,7.5),(3.8,5.2,7.5)],[.05,.05],8),IR())
    for i in range(6):x=-3.2+1.2*i;b.add(tube([(x,5.2,7.5),(x,5.2,7.0)],[.02,.02],5),IR());b.add(loft([(0,0,0,.42,.42),(.1,0,0,.48,.48),(.12,0,0,.42,.42)],24,2.,(1,0)),mat(['#c8783c','#b0a8a0'][i%2],'metal',None,.8,.8,1.),None,(x,5.2,6.3),(pi/2,0,0));b.add(tube([(x,5.2,6.75),(x,5.2,7.0)],[.04,.04],6),IR())
    # table with cloth
    b.add(rbox(4.2,3.,.2,.08,2),T,None,(1.4,1.2,2.3));[b.add(rbox(.3,.3,2.3,.06,2),T,None,(1.4+x,1.2+y,1.15)) for x in(-1.8,1.8) for y in(-1.2,1.2)];b.add(rbox(3.2,3.1,.06,.03,2),CL('#e8e0d0'),None,(1.4,1.2,2.42));[b.add(rbox(.3,3.12,.07,.03,2),CL('#c8503e'),None,(1.4+x,1.2,2.425)) for x in(-1.2,1.2)]
    # stairs on the left wall, going up to the back
    for i in range(13):b.add(rbox(2.9,.85,.22,.05,2),T,None,(-5.,-4.6+.8*i,.45*(i+1)));b.add(rbox(2.7,.1,.45,.02,1),WD('#e8dcc4'),None,(-5.,-4.98+.8*i,.45*(i+1)-.25));b.add(rbox(.12,.12,2.1,.03,2),WD('#e8dcc4'),None,(-3.62,-4.6+.8*i,.45*(i+1)+1.05))
    b.add(rbox(.2,11.6,.2,.06,2),T,None,(-3.62,.2,4.95+.05),(atan2(.45,.8),0,0));b.add(rbox(.3,.3,2.9,.08,2),T,None,(-3.62,-5.1,1.45))
    # rack with hooks on the right wall
    b.add(rbox(.12,4.4,.5,.05,2),T,None,(6.4,-1.6,4.9))
    for i in range(4):y=-3.1+1.*i;b.add(tube([(6.33,y,4.95),(6.05,y,4.9),(5.98,y,5.1)],[.05,.05,.04],7),GO())
    for y,c,L_,t_ in((-3.1,'#8a3a4a',2.5,'#e8d0a0'),(-2.1,'#c89a30',1.8,'#fff0d0')):# real coats : shoulders, sleeves, collar, buttons
        M=CL(c);TM=CL(t_);b.add(loft([(-L_,0,0,.30,.62),(-L_*.5,0,0,.26,.50),(-.35,0,0,.24,.46),(-.12,0,0,.20,.40),(0,0,0,.10,.18)],28,3.),M,None,(6.02,y,4.98));b.add(loft([(-L_,0,0,.315,.64),(-L_+.16,0,0,.31,.63)],28,3.,(0,0)),TM,None,(6.02,y,4.98));b.add(tube([(5.96,y-.17,4.86),(5.80,y,4.76),(5.96,y+.17,4.86)],[.07,.08,.07],8),TM)
        for e in(-1,1):b.add(tube([(6.02,y+e*.36,4.78),(6.0,y+e*.60,4.2),(5.98,y+e*.62,4.98-L_*.72)],[.15,.16,.15],10),M);b.add(tube([(5.98,y+e*.62,4.98-L_*.72+.04),(5.98,y+e*.62,4.98-L_*.72-.10)],[.175,.175],10),TM)
        for k in range(4):b.add(ball(.05,8,6),GO(),None,(5.765,y,4.55-k*.36))
    # gramophone on the counter
    b.add(rbox(1.,.9,.45,.06,2),T,None,(4.7,6.3,2.95));b.add(tube([(4.7,6.4,3.2),(4.9,6.5,3.9),(4.6,6.1,4.3)],[.07,.08,.12],10),GO());b.add(loft([(0,0,0,.1,.1),(.4,0,0,.25,.25),(.8,0,0,.72,.72),(.86,0,0,.78,.78)],20,2.,(0,0)),mat('#d8a040','metal',None,1.,.6,1.),None,(4.6,6.1,4.3),(1.0,-.3,0))
    b.add(loft([(0,0,0,.42,.42),(.05,0,0,.42,.42)],28,2.),mat('#181418',None,.3),None,(4.6,6.1,3.19))
    b.obj('kit',True,.7).location=O
    def chair(c='#8a5230'):
        def f():
            b=MB();T=WD(c);b.add(rbox(1.35,1.3,.16,.06,2),T,None,(0,0,1.45));[b.add(rbox(.17,.17,1.45,.04,2),T,None,(x*.55,-.52,.72)) for x in(-1,1)];[b.add(rbox(.17,.17,3.3,.04,2),T,None,(x*.55,.52,1.65)) for x in(-1,1)];[b.add(rbox(1.2,.12,.32,.05,2),T,None,(0,.53,z)) for z in(2.2,2.75,3.2)];return b.mesh('chair',True,.7)
        return once(('ch',c),f)
    inst(chair(),O+V((1.4,3.5,0)),(0,0,0));inst(chair('#a8503e'),O+V((4.3,1.3,0)),(0,0,-pi/2));inst(chair('#4f7f78'),O+V((-1.5,1.,0)),(0,0,pi/2))
    for i in range(3):inst(pot(i),O+V((5.6,4.2-1.*i*0+i*.0,0)) if i==0 else O+V((-1.0+i*.6,6.9,2.7)) if 0 else O+V((5.5,3.2,0)),(0,0,i),.9) if i<1 else 0
    inst(once('ferns',lambda:leaves(500,.7,.7,.8,['#5a8a4a','#7aa860','#3c6a3a'],4,.2)),O+V((5.6,4.2,1.8)))
def buildall():
    worlds();group('street',street);group('sea',sea);group('bed',bedroom);group('kit',kitchen)
    group('moon',lambda:moon((26,120,70),17));group('moon2',lambda:moon((375,110,42),13));group('duck',lambda:inst(duck(),(1.5,17,0),(0,0,.25),1.45))
def show(names):
    for k,L in SETS.items():
        for o in L:o.hide_render=k not in names
if __name__=='__main__':
    import sys,time
    t=time.time();reset();sc=setup(360,640,6);buildall();nosample();print('build',round(time.time()-t,1),len(bpy.data.objects),flush=True);sc.render.image_settings.file_format='JPEG';I=[]
    def sun(e,c,d,a=.02):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_euler=V([-x for x in d]).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);return o
    V_=[(('street','moon'),'night',(1.6,(.55,.70,1),(.35,.5,.6)),(2,-22,9),(-1,40,15),22),(('street','duck'),'morning',(6.5,(1,.80,.55),(-.5,-.35,.5)),(-3,-12,5),(1,20,8),24),(('sea','moon2'),'night',(2.,(.55,.70,1),(-.3,.6,.5)),(400,-14,9),(398,30,3),24),(('bed',),'night',(.0,(1,1,1),(0,0,1)),(803.6,-5.6,4.6),(798.,5,2.6),20),(('kit',),'morning',(7.,(1,.82,.55),(.35,.75,.55)),(1203.5,-6.2,4.6),(1198.6,5,3.2),20),(('street',),'rain',(.6,(.8,.9,1),(0,.3,1)),(3,-10,3.4),(-1,20,6),26)]
    P=[fill('a',300,(803,0,6.5),(799,2,2),(1,.74,.42),1.5),fill('b',260,(800,9,7),(799,1,1),(.45,.6,1),3.),fill('c',330,(1202,-3,7.6),(1200,2,2),(1,.85,.66),3.)]+[fill('l%d'%i,420,p,(p[0]*.3,p[1]+3,1),(1,.62,.28),.8) for i,p in enumerate(((-6.5,-12,6),(6.5,-4,6),(-6.5,8,6)))]
    for i,(ss,w,sn,p,q,l) in enumerate(V_):
        t=time.time();show(ss);sc.world=WORLDS[w];s=sun(*sn);camera(p,q,l);[setattr(o,'hide_render',not((j<2 and 'bed' in ss) or (j==2 and 'kit' in ss) or (j>2 and w=='night' and 'street' in ss))) for j,o in enumerate(P)];f=f'/tmp/d{i}.jpg';sc.render.filepath=f;bpy.ops.render.render(write_still=True);I.append(cv2.imread(f));bpy.data.objects.remove(s);print(i,round(time.time()-t,1),flush=True)
    cv2.imwrite('d.jpg',np.hstack(I),[1,90])
