from blox import *
from dream import *
def nightcap(s,c,c2='#f4ead8',e=1):
    s.hatted=True;A=s.M(c,'knit',.8,sheen=.3);B=s.M(c2,'knit',.8);t=HC+HH;s.b.add(loft([(t-.16,0,.02,HW+.12,HD+.12),(t+.16,0,.02,HW+.13,HD+.14)],48,4.5,(0,0)),B,'head');s.b.add(loft([(t-.05,0,.02,HW+.115,HD+.12),(t+.13,0,.02,HW+.115,HD+.125),(t+.20,0,.02,HW+.02,HD+.03)],48,4.5),A,'head')
    s.b.add(tube([(0,.03,t+.08),(e*.10,.05,t+.42),(e*.55,.1,t+.72),(e*1.02,.12,t+.55),(e*1.22,.12,t+.10)],[HW*1.0,HW*.80,.46,.26,.12],20,.96),A,'head');s.b.add(ball(.24,14,10),B,'head',(e*1.25,.12,t-.08))
def bowtie(s,c):M=s.M(c,'weave',.8);[s.b.add(rbox(.34,.14,.30,.07,3),M,'chest',(e*.20,-.74,NZ-.28),(0,e*.35,0)) for e in(-1,1)]
def crew():
    C={}
    b=Blox('leo','#d9a074',dict(iris='#3f6a4a',brow='#5a2810',ew=.112,eh=.132,frk=12),top='#2c5f8a',topx='weave',leg='#5a4a44',trim='#e8d0a0',shoe='#6a4028',tall=.90,wt=.92);b.hair('#7a3412','messy',4,.04);b.scarf('#e0a02a',1.8,'#f6e6c4');b.patch(1,'#b8402e');C['leo']=b.done()
    s=Blox('sam','#dca67c',dict(iris='#3f6a4a',brow='#6a3416',frk=10,ew=.125,eh=.148,mw=.09),top='#f2b838',topx='knit',leg='#f2b838',legx='knit',trim='#fff0d0',belt=None,btn='#c8503e',shoe='#f0e6da',wt=.86,tall=.68);s.hair('#8a4018','messy',9,.02);s.patch(0,'#3f5fa8');C['sam']=s.done()
    m=Blox('mom','#d9a074',dict(iris='#3f6a4a',brow='#3a2214',lash=1,lip='#b8504a'),top='#5f8f78',topx='weave',leg='#d8c0a0',coat=1.55,trim='#f4e4c4',belt='#c8503e',btn='#e8c078',shoe='#8a4a3a',wt=.95,tall=1.04);m.hair('#7a3412','bun',5);m.apron('#f6ecd8');C['mom']=m.done()
    a=Blox('mayor','#c98f6c',dict(iris='#6a7a8a',brow='#e8e4e0',age=1,bt=.046),top='#4a2a6a',topx='weave',leg='#2c2438',coat=1.75,trim='#e8c050',belt='#e8c050',belly=1.,wt=1.18,tall=1.22);nightcap(a,'#4a2a6a','#e8c050',-1);a.beard('#ece8e4',1.05);a.stache('#ece8e4',1.3);a.b.add(tube([(.62*cos(t),-.86-.16*sin(-t),3.85+.62*sin(t)) for t in np.linspace(-2.9,-.25,14)],[.075]*14,8),mat('#d8a640','metal',None,1.,.6,1.),'chest');C['mayor']=a.done()
    G=[('m1','#8a5a3a','#2a1a12','#3a6a8a','#c8a050',1.10,1.10,0,'#5a4a3a',0),('m2','#f0c4a0','#b8763a','#a8482e','#f0e0c0',.95,1.16,0,'#6a5a4a',1),('m3','#c88a62','#1c1410','#5a7a3a','#e0c060',1.24,1.05,.8,'#4a3a3a',0),('m4','#5f3c28','#140c0a','#c8962a','#f4e8d0',.92,1.02,0,'#3a4a5a',0),('m5','#e8b48e','#8a8078','#6a5a8a','#d8c8a0',1.02,1.2,.4,'#4a4a4a',1),('m6','#a8704a','#3a2418','#2a7a72','#e8b870',1.16,.98,.6,'#6a3a3a',0)]
    for i,(n,sk,h,t,tr_,w,tl,be,lg,ag) in enumerate(G):
        x=Blox(n,sk,dict(iris=['#4a2c14','#4a6a8a','#5a7a3a','#2a180c','#6a6a7a','#5a4020'][i],brow=h,age=ag,bt=.036),top=t,topx=['weave','knit'][i%2],leg=lg,coat=[.9,None,1.15,.7,1.3,None][i],trim=tr_,belly=be,wt=w,tall=tl)
        if i in(0,3):nightcap(x,['#c8a050','#3a4a8a'][i>0],'#f4ead8',1 if i else -1);x.hair(h,'messy',i+3,.1)
        elif i==1:x.hair(h,'long',7,.2);x.beard(h,.9)
        elif i==2:x.beard(h,.75);x.hat('#5a7a3a','cap','#e0c060');x.hair(h,'messy',5,.1)
        elif i==4:x.stache(h,1.4);x.hair(h,'messy',8,.05);x.glasses()
        else:x.hair(h,'curly',4)
        C[n]=x.done()
    q=Blox('sailor','#e0a888',dict(iris='#2a6a9a',brow='#e0dcd4',age=1),top='#f0f0ea',topx='weave',leg='#3a5a9a',trim='#2a4a8a',belly=.7,wt=1.1,tall=1.);nightcap(q,'#2a4a8a');q.beard('#f0ece4',.9);C['sailor']=q.done()
    q=Blox('girl','#6a4128',dict(iris='#2a180c',brow='#140c0a',lash=1,ew=.12,eh=.14),top='#7ac0c8',topx='knit',leg='#f0d0b0',coat=1.3,trim='#f8e8c8',belt=None,shoe='#c8503e',wt=.84,tall=.70);q.hair('#1a100c','curly',6);C['girl']=q.done()
    q=Blox('granny','#f0c8ac',dict(iris='#6a7a9a',brow='#d8d4d0',age=1,lash=1),top='#b85a8a',topx='knit',leg='#6a5a6a',coat=1.7,trim='#f4e0e8',belly=.6,wt=1.06,tall=.84);q.hair('#e4e0dc','bun',12);q.scarf('#5a8ab0',1.);C['granny']=q.done()
    q=Blox('lady','#8a5638',dict(iris='#3a2010',brow='#1c100c',lash=1,lip='#a83a4a'),top='#e08a3a',topx='weave',leg='#5a3a2a',coat=1.6,trim='#f8e0a8',wt=.94,tall=1.06);q.hat('#7a3a8a','veil','#f8e0a8');q.hair('#1c100c','swept',3,.3);C['lady']=q.done()
    q=Blox('punk','#f4d0b4',dict(iris='#5a8a5a',brow='#c8602a',frk=14),top='#3a8a5a',topx='knit',leg='#4a5a8a',trim='#f0e0a0',wt=.98,tall=.98);q.hair('#d8702a','messy',15,.4);C['punk']=q.done()
    q=Blox('pearl','#b87a54',dict(iris='#4a3a6a',brow='#6a4a3a',lash=1),top='#e8c8d8',topx='weave',leg='#8a5a7a',coat=1.4,trim='#8a5a9a',wt=1.0,tall=.94);nightcap(q,'#8a5a9a');q.hair('#7a5a48','long',8,.4);C['pearl']=q.done()
    return C
class Giraffe:
    """the polite giraffe. parts moved by hand : pose(f,xyz,yaw,walk phase,neck pitch,neck yaw,hat lift)"""
    def __init__(s):
        Y=mat('#f0b84a','leather',.7,.8,.7);B=mat('#8a4a22','leather',.7,.8,.7);W_=mat('#f8e8c8','leather',.7);s.P={};r=random.Random(3)
        def mk(n,f):b=MB();f(b);s.P[n]=b.obj('g_'+n,True,.8)
        def sp(b,cx,cy,cz,x,y,z,k):
            for e in(-1,1):
                for i in range(k):b.add(rbox(.08,r.uniform(.6,1.1),r.uniform(.6,1.),.04,2),B,None,(cx+e*(x/2+.01),cy+r.uniform(-y*.4,y*.4),cz+r.uniform(-z*.36,z*.36)),(r.uniform(-.5,.5),0,0))
        def body(b):b.add(rbox(2.6,5.,2.7,.45,5),Y);sp(b,0,0,0,2.6,5.,2.7,9);[b.add(rbox(r.uniform(.7,1.),r.uniform(.8,1.1),.08,.04,2),B,None,(r.uniform(-.7,.7),-1.8+i*.9,1.36)) for i in range(5)]
        def neck(b):b.add(rbox(1.15,1.15,2.5,.25,4),Y,None,(0,0,1.15));sp(b,0,0,1.15,1.15,1.1,2.4,4);b.add(rbox(.22,.35,2.3,.08,2),B,None,(0,.62,1.15))
        def head(b):
            b.add(rbox(1.7,1.7,1.5,.28,5),Y,None,(0,-.3,.6));b.add(rbox(1.25,1.3,.95,.25,5),W_,None,(0,-1.55,.32))
            for e in(-1,1):b.add(ball(.24,14,10),mat('#1a1210',None,.1,coat=.8),None,(e*.80,-.75,.85));b.add(ball(.075,8,6),mat('#ffffff',None,.3,emit=1.),None,(e*.98,-.87,.97));b.add(rbox(.10,.42,.10,.03,2),B,None,(e*.90,-.75,1.18),(0,0,0));b.add(rbox(.75,.2,.42,.1,3),Y,None,(e*1.15,.25,1.0),(0,e*-.25,0));b.add(tube([(e*.4,.1,1.3),(e*.45,.1,1.95)],[.10,.09],8),Y);b.add(ball(.17,10,8),B,None,(e*.45,.1,2.0));b.add(ball(.07,8,5),B,None,(e*.28,-2.18,.5))
            b.add(tube([(-.35,-2.15,.05),(0,-2.24,-.03),(.35,-2.15,.05)],[.03,.035,.03],6),B)
        def bow(b):R_=CL('#c8303e');[b.add(rbox(1.0,.35,.85,.16,4),R_,None,(e*.55,-.72,0),(0,e*.3,0)) for e in(-1,1)];b.add(rbox(.4,.45,.4,.12,3),R_,None,(0,-.75,0))
        def hat(b):K=mat('#2a2430','weave',.7,.8,sheen=.4);b.add(loft([(0,0,0,.95,.95),(.08,0,0,.95,.95),(.1,0,0,.62,.62),(.5,0,0,.60,.60),(.75,0,0,.45,.45),(.82,0,0,.1,.1)],32,2.2),K);b.add(loft([(.10,0,0,.645,.645),(.27,0,0,.635,.635)],32,2.2,(0,0)),CL('#c8303e'))
        def leg(b):b.add(rbox(.72,.72,3.3,.2,4),Y,None,(0,0,-1.55));b.add(rbox(.8,.85,.5,.12,3),B,None,(0,-.05,-3.25))
        for n,f in(('body',body),('n1',neck),('n2',neck),('n3',neck),('head',head),('bow',bow),('hat',hat)):mk(n,f)
        for i in range(4):mk(f'l{i}',leg)
    def pose(s,loc,yaw,ph,pitch=.0,ny=0.,lift=0.,mv=1.,sc=1.):
        X=Matrix.Translation(loc)@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(sc,4);B=X@Matrix.Translation((0,0,4.75+.12*mv*abs(sin(ph*2))))@Matrix.Rotation(.03*mv*sin(ph*2),4,'X');s.P['body'].matrix_world=B
        for i in range(4):a=ph+(0,pi,pi*1.1,.1*pi)[i];s.P[f'l{i}'].matrix_world=X@Matrix.Translation(((-.85,.85)[i%2],(-1.9,1.9)[i//2],3.55+.12*mv*max(0,sin(a))))@Matrix.Rotation(.42*mv*cos(a),4,'X')
        N=B@Matrix.Translation((0,-2.0,1.0))@Matrix.Rotation(ny*.4,4,'Z')@Matrix.Rotation(.35+pitch*.45,4,'X')
        for i in range(3):s.P[f'n{i+1}'].matrix_world=N;N=N@Matrix.Translation((0,0,2.25))@Matrix.Rotation(ny*.3,4,'Z')@Matrix.Rotation(-.12+pitch*.40,4,'X')
        s.P['bow'].matrix_world=s.P['n2'].matrix_world@Matrix.Translation((0,0,1.6));H=N@Matrix.Rotation(-.12-pitch*.9,4,'X');s.P['head'].matrix_world=H;s.P['hat'].matrix_world=H@Matrix.Translation((0,.1-lift*.6,1.35+lift*1.6))@Matrix.Rotation(-lift*.7,4,'X')
    def hide(s,h):
        for o in s.P.values():o.hide_render=h
class Beast:
    """fear itself : a cloak of night with stars inside, two lit windows for eyes, arms far too long"""
    NU,NZ_=56,44
    def __init__(s):
        nu,nz=s.NU,s.NZ_;b=MB();v=np.zeros((nu*nz,3));F=[[j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i] for j in range(nz-1) for i in range(nu)];b.add((v+np.random.default_rng(1).normal(0,1,v.shape),F,[[(i/nu*8,j*.2)]*4 for i,j in((f[0]%nu,f[0]//nu) for f in F)]),mat('#05060f',None,.72,sheen=.30));s.o=b.obj('beast');s.me=s.o.data
        g=np.random.default_rng(5);s.si=g.integers(nu*4,nu*(nz-3),150);b=MB();E=[mat(c,None,.5,emit=3.) for c in('#bcd0ff','#ffe6b0','#d0b0ff')]
        for i in range(150):b.add(ball(.05*g.uniform(.5,1.5),6,4),E[i%3])
        s.st=b.obj('bstars');s.sv=np.empty(len(s.st.data.vertices)*3,np.float32);s.st.data.vertices.foreach_get('co',s.sv);s.sv=s.sv.reshape(-1,3);s.nb=len(s.sv)//150
        b=MB();G=mat('#ffdf90',None,.4,emit=5.);K=mat('#0a0c22',None,.8)
        for e in(-1,1):b.add(rbox(.72,.10,.92,.16,4),G,None,(e*.62,0,0));b.add(rbox(.07,.14,.95,.01,1),K,None,(e*.62,-.03,0));b.add(rbox(.74,.14,.07,.01,1),K,None,(e*.62,-.03,0))
        s.ey=b.obj('beyes');s.ar=[]
        for e in(0,1):b=MB();P=[(0,0,-i*.5) for i in range(9)];b.add(tube(P,[.30]*9,10,res=3),mat('#05060f',None,.72,sheen=.30));[b.add(tube([(0,0,0)]+[(0,-.01*k,-.3*k) for k in range(1,5)],[.12]*5,7,res=2),mat('#0a0c1e',None,.7,sheen=.30)) for _ in range(5)];o=b.obj(f'barm{e}');s.ar.append(o)
        s.n1=25*10
        s.all=[s.o,s.st,s.ey]+s.ar
    def pose(s,t,loc,yaw,h=9.,w=2.2,bend=0.,hands=None,eye=1.,look=0.,hump=0.,wob=1.,ed=0.,org=(0,0,0)):
        """h height, w width at the bottom, bend forward (metres at the top), hands two world points, eye opening"""
        nu,nz=s.NU,s.NZ_;k=np.linspace(0,1,nz)[:,None];a=np.linspace(0,2*pi,nu,endpoint=False)[None];prof=np.interp(k,[0,.04,.25,.55,.74,.80,.88,.96,1.],[1.22,1.12,.82,.62,.52,.42,.50,.42,.02])
        fr=np.sin(a*9+t*2.2)*.10+np.sin(a*17-t*3.1)*.08;wv=np.sin(a*3+k*7-t*2.6)*.06+np.sin(a*5-k*11+t*3.3)*.045+np.sin(a*11+k*18-t*4)*.022
        R_=w*prof*(1+wob*wv+fr*np.clip(1-k*5,0,1));z=k*h+np.clip(1-k*6,0,1)*(np.sin(a*8+t*1.6)*.05+.06)*h*.35;cy=-bend*np.clip(k-.25,0,1)**1.5*1.55;cx=wob*.12*w*np.sin(t*1.5+k*3)*k
        L=np.dstack([R_*np.cos(a)+cx,R_*np.sin(a)*.92+cy,z-.22*abs(bend)*np.clip(k-.4,0,1)*1.0]).reshape(-1,3);c,q=cos(yaw),sin(yaw);Rz=np.array([[c,-q,0],[q,c,0],[0,0,1]]);O=np.array(loc)+np.array(org);W=L@Rz.T+O
        s.me.vertices.foreach_set('co',W.astype(np.float32).ravel());s.me.update()
        cen=L.reshape(nz,nu,3).mean(1)[s.si//nu];n=L[s.si]-cen;n/=np.linalg.norm(n,axis=1)[:,None]+1e-6;ps=(L[s.si]+n*.02*h/9)@Rz.T+O;s.st.data.vertices.foreach_set('co',(s.sv*(h/9)**.7+np.repeat(ps,s.nb,0)).astype(np.float32).ravel());s.st.data.update()
        j=int(.885*(nz-1));cc=L.reshape(nz,nu,3)[j].mean(0);sc=w*.42;fr_=cc+np.array((0,-w*.50*.92-.03,0));s.ey.matrix_world=Matrix.Translation(V(fr_@Rz.T+O))@Matrix.Rotation(yaw+look,4,'Z')@Matrix.Rotation(min(.6,bend/h*1.2),4,'X')@Matrix.Diagonal((sc,sc,sc*max(.04,eye),1))
        for e in(0,1):
            sg_=(-1,1)[e];sh=L.reshape(nz,nu,3)[int(.70*(nz-1))].mean(0)+np.array((sg_*w*.42,-.05*w,0));sh=sh@Rz.T+O;hd=np.array(hands[e],float)+np.array(org) if hands else (np.array((sg_*w*1.0,-w*.3,h*.18))@Rz.T+O);d=hd-sh;D_=np.linalg.norm(d);mid=(sh+hd)/2+np.array((Rz@np.array((sg_*1.,.2,.35))))*w*.55*max(.15,1-D_/(h*1.1));rad=.115*w
            T=np.linspace(0,1,25)[:,None];P=(1-T)**2*sh+2*T*(1-T)*mid+T*T*hd;tg=np.gradient(P,axis=0);tg/=np.linalg.norm(tg,axis=1)[:,None]+1e-9;u=np.cross(tg,np.array((.1,.2,1.)));u/=np.linalg.norm(u,axis=1)[:,None]+1e-9;vv=np.cross(tg,u);an=np.linspace(0,2*pi,10,endpoint=False);rr=rad*(1.3-.75*T);ring_=(P[:,None]+rr[:,:,None]*(np.cos(an)[None,:,None]*u[:,None]+np.sin(an)[None,:,None]*vv[:,None])).reshape(-1,3)
            fg=[];dn=tg[-1];
            for i in range(5):
                f=(i-2)*.42;dr=dn*cos(f)+u[-1]*sin(f);T2=np.linspace(0,1,9)[:,None];l=w*(.62-.08*abs(i-2));Q=hd+dr*l*T2+np.array((0,0,-1))*(T2**2)*l*(.35+.5*ed)+dn*0;t2=np.gradient(Q,axis=0);t2/=np.linalg.norm(t2,axis=1)[:,None]+1e-9;u2=np.cross(t2,np.array((.1,.2,1.)));u2/=np.linalg.norm(u2,axis=1)[:,None]+1e-9;v2=np.cross(t2,u2);a2=np.linspace(0,2*pi,7,endpoint=False);r2=rad*.36*(1.1-.85*T2);fg.append((Q[:,None]+r2[:,:,None]*(np.cos(a2)[None,:,None]*u2[:,None]+np.sin(a2)[None,:,None]*v2[:,None])).reshape(-1,3))
            m=s.ar[e].data;m.vertices.foreach_set('co',np.concatenate([ring_]+fg).astype(np.float32).ravel());m.update()
        s.top=W[-nu:].mean(0)
    def hide(s,h):
        for o in s.all:o.hide_render=h
if __name__=='__main__':
    t=time.time() if 'time' in globals() else 0
    reset();sc=setup(1500,640,8);C=crew();W=bpy.data.worlds.new('w');sc.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.35,.42,.6,1);b=MB();b.add(rbox(80,60,.2,.02),mat('#7a7490','pave',None,.2),None,(0,0,-.1));b.obj('g')
    for i,(n,c) in enumerate(C.items()):c.a.location=(-15.5+2.6*(i%12)+(1.3 if i>11 else 0),(0 if i<12 else -4.5),0)
    for i,(n,k) in enumerate((('leo',dict(sm=.6)),('sam',dict(op=1.1,br=.5,jaw=.4,sm=.7)),('mom',dict(sm=.7)),('mayor',dict(sq=.8,op=.75,sm=-.4)))):C[n].setface(**k)
    g=Giraffe();g.pose((11,9,0),-.5,.6);B=Beast();B.pose(1.,(-5,9,0),.1,10.,2.6,1.2);print(len(C['leo'].o.data.vertices))
    fill('k',2600,(-8,-14,12),(0,0,3),(1,.85,.65),5);fill('r',1600,(12,12,14),(0,0,3),(.6,.75,1),5);camera((0,-26,6.5),(0,2,4.6),50);nosample();sc.render.image_settings.file_format='JPEG';sc.render.filepath='/tmp/c.jpg';bpy.ops.render.render(write_still=True)
