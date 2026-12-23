# the animals : organic bodies fused from soft shapes, each one looks like its owner
import sys;ONLY=sys.argv[1:];sys.argv=[sys.argv[0]]
_f=open('/home/claude/bl/folk7.py').read();exec(_f[_f.index("_s7="):_f.index("class Folk:")].replace("import json","import json",1))
m_=lambda c,k='skin',**o:mat(c,k,var=0,**o)
def fuse(par,mt,items,vox=.12,sm=8,it=.6):
    bm=bmesh.new()
    for q in items:
        p,r=q[0],q[1];r=(r,)*3 if not isinstance(r,tuple) else r
        if len(q)==4: # capsule from p,r to p2,r2
            p2,r2=q[2],q[3];r2=(r2,)*3 if not isinstance(r2,tuple) else r2;n=max(3,int((V(p2)-V(p)).length/(min(r+r2)*.5)))
            for i in range(n+1):k=i/n;bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1,matrix=Matrix.Translation(V(p).lerp(V(p2),k))@Matrix.Diagonal((*[a+(b-a)*k for a,b in zip(r,r2)],1)))
        else:
            M=Matrix.Translation(p)@(Euler(q[2]).to_matrix().to_4x4() if len(q)==3 else Matrix.Identity(4))@Matrix.Diagonal((*r,1));bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1,matrix=M)
    me=bpy.data.meshes.new('fu');bm.to_mesh(me);bm.free();o=ob(me,None,par=par);me.materials.append(mt)
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;a.use_smooth_shade=True;b=o.modifiers.new('s','SMOOTH');b.factor=it;b.iterations=sm;return o
def eye(par,p,s,iris='#5a3a1a',look=(0,-1,0),white=True,lid=None,lids=None):
    L=V(look).normalized();P=V(p);sph(tuple(P),(s,s,s),m_('#fbf7ee' if white else '#120c0c','paint',r=.12),par=par)
    if white:sph(tuple(P+L*s*.32),(s*.78,)*3,m_(iris,'paint',r=.12),par=par);sph(tuple(P+L*s*.58),(s*.56,)*3,m_('#120c0c','paint',r=.10),par=par)
    U_=V((0,0,1));R_=L.cross(U_).normalized();sph(tuple(P+L*s*(.92 if not white else .98)+U_*s*.36-R_*s*.26),(s*.20,)*3,mat('#ffffff','emit',s=2),par=par,sub=2)
    if lid:o=sph(tuple(P+U_*s*.10-L*s*.05),(s*1.10,s*1.10,s*1.06),m_(lid),par=par);o.data=o.data.copy();bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.42-.35*V(v.co).dot(-L)],context='VERTS');bm.to_mesh(o.data);bm.free()
def quad(L,W,Hb,lg,lr,neck,head,snout,ear,tail,c,eyes=(.2,'#5a3a1a'),belly=0,hoof='#3a2a22',foot=1.25,mouth=True,vox=.12,nose='#2a1c1c',hump=0,nose_s=1.,lid=1):
    """L half length, W half width, Hb half height, lg leg length, lr leg radius, neck=(len,ang,r), head=(w,d,h), snout=(len,w,h,drop)"""
    g=E((0,0,0));M=m_(c[0]);M2=m_(c[1]);zb=lg+Hb*.62;b=E((0,0,zb),(0,0,0),g);D={'g':g,'b':b};pr={'g':None,'b':'g'}
    fuse(b,M,[((0,L*.45,0),(W,L*.62,Hb*(1+belly*.1))),((0,-L*.38,.04+hump),(W*.98,L*.66,Hb*1.03)),((0,0,-Hb*.12*belly),(W*1.02,L*.7,Hb*(1+.15*belly)))]+[((s*W*.55,y*L*.70,-Hb*.35),(lr*1.5,lr*1.7,Hb*.62)) for s in(-1,1) for y in(-1,1)],vox,8)
    if len(c)>2 and c[2]:sph((0,-.05,-Hb*.32),(W*.86,L*.82,Hb*.80*(1+.12*belly)),m_(c[2]),par=b)
    for i,(s,y) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
        l=E((s*W*.60,y*L*.66,lg+Hb*.10),(0,0,0),g);H0=lg+Hb*.10;fuse(l,M,[((0,0,0),lr*1.25,(0,y*.05,-H0*.52),lr*.92),((0,y*.05,-H0*.52),lr*.90,(0,0,-H0+lr*.7),lr*1.02)],max(.07,vox*.75),4);cyl((0,-.02,-H0+lr*.36*foot),lr*1.12*foot,lr*1.02*foot,lr*.72*foot,m_(hoof),par=l,n=22,b=.06);D[f'l{i}']=l;pr[f'l{i}']='g'
    nl,na,nr=neck;h=E((0,-L*.82,Hb*.42+hump*.5),(0,0,0),b);D['h']=h;pr['h']='b';ny,nz=-cos(na)*nl,sin(na)*nl;hw,hd,hh=head;sl,sw,sh,sd=snout
    hp=V((0,ny-hd*.35,nz+hh*.25));fuse(h,M,[((0,.25*nr,-.2*nr),nr*1.25,(0,ny,nz),nr),(tuple(hp),head),(tuple(hp+V((0,-hd*.7,-sd))),(sw*1.05,hd*.5,sh*1.05),tuple(hp+V((0,-hd*.7-sl,-sd*1.3))),(sw,sw*.8,sh))],vox*.8,6)
    fr=hp+V((0,-hd*.7-sl,-sd*1.3))
    if c[1]!=c[0]:sph(tuple(fr+V((0,.02,-.06*sh))),(sw*1.06,sw*.92,sh*.94),M2,par=h)
    if nose:sph(tuple(fr+V((0,-sw*.82,sh*.48))),(sw*.40*nose_s,sw*.26*nose_s,sh*.30*nose_s),m_(nose,'paint',r=.2),par=h)
    if mouth:y=fr.y-sw*.62;tube([(-sw*.72,y+sw*.42,fr.z-sh*.14),(-sw*.40,y-.05*sw,fr.z-sh*.42),(0,y-.22*sw,fr.z-sh*.26),(sw*.40,y-.05*sw,fr.z-sh*.42),(sw*.72,y+sw*.42,fr.z-sh*.14)],[.03+.02*sw]*5,m_('#2a1614'),h,10,4)
    es,ic=eyes
    for s in(-1,1):eye(h,(s*hw*.62,hp.y-hd*.66,hp.z+hh*.28),es,ic,(s*.42,-1,.06),True,c[0] if lid else None)
    k,q=ear
    for s in(-1,1):
        x=s*hw*.80;y=hp.y+hd*.20;z=hp.z+hh*.78
        if k=='round':sph((x,y,z),(q,q*.45,q),M,par=h);sph((x,y-q*.26,z),(q*.62,q*.30,q*.62),M2,par=h)
        elif k=='point':
            for cc,f_,dy in((M,1,0),(M2,.62,-.10*q)):o=lathe([(.42*q*f_,0),(.36*q*f_,.45*q*f_),(.16*q*f_,.95*q*f_),(.0,1.15*q*f_)],cc,(x,y+dy,z-.1*q),(0,s*.22,0),h,16);o.scale=(1,.5,1)
        elif k=='flop':tube([(x*.8,y,z),(x+s*q*.6,y,z+.1*q),(x+s*q*1.0,y-.05,z-.5*q),(x+s*q*.95,y-.1,z-1.1*q)],[.20*q,.30*q,.32*q,.10*q],M,h,8,6)
        elif k=='side':tube([(x*.8,y,z-.2*q),(x+s*q*.7,y,z-.05*q),(x+s*q*1.25,y-.05,z-.25*q)],[.14*q,.27*q,.05*q],M,h,8,6);tube([(x+s*q*.2,y-.12*q,z-.12*q),(x+s*q*.7,y-.16*q,z-.06*q),(x+s*q*1.05,y-.12*q,z-.2*q)],[.07*q,.17*q,.03*q],M2,h,6,5)
        elif k=='long':tube([(x*.5,y,z),(x*.8,y+.1*q,z+.7*q),(x*.9,y+.2*q,z+1.5*q)],[.20*q,.26*q,.08*q],M,h,8,6);tube([(x*.5,y-.14*q,z+.1*q),(x*.8,y-.10*q,z+.7*q),(x*.9,y+.06*q,z+1.35*q)],[.10*q,.15*q,.04*q],M2,h,8,5)
    t=E((0,L*1.02,Hb*.40),(0,0,0),b);D['t']=t;pr['t']='b';k,q=tail
    if k=='nub':sph((0,.1,0),(q,q,q),M if c[1]==c[0] else M2,par=t)
    elif k=='brush':fuse(t,M,[((0,0,0),.16*q,(0,.7*q,.05*q),.36*q),((0,.7*q,.05*q),.36*q,(0,1.5*q,.45*q),.30*q)],.09);fuse(t,M2,[((0,1.62*q,.53*q),.25*q),((0,1.85*q,.70*q),.12*q)],.07)
    elif k=='rope':tube([(0,0,0),(0,.35*q,-.2*q),(0,.45*q,-.8*q),(0,.35*q,-1.2*q)],[.10*q,.08*q,.06*q,.05*q],M,t,8,5);sph((0,.35*q,-1.32*q),(.16*q,.16*q,.26*q),M2,par=t)
    elif k=='curl':tube([(0,0,0),(.1,.3*q,.15*q),(.2*q,.3*q,.4*q),(-.1*q,.32*q,.42*q),(0,.45*q,.2*q),(.1*q,.6*q,.4*q)],[.08*q]*6,M,t,8,5)
    elif k=='up':tube([(0,0,0),(0,.5*q,.2*q),(0,.7*q,.8*q),(0,.5*q,1.4*q)],[.16*q,.15*q,.13*q,.05*q],M,t,8,5)
    D['_pr']=pr;D['_x']=dict(hp=hp,fr=fr,h=h,b=b,zb=zb);return D
def fin(D):return D.pop('_x')
def down(par,c,N_,f,L,th,seed):
    r=random.Random(seed);H=[m_(q,'hair') for q in c]
    for i in range(N_):
        u=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized();q=f(u)
        if q is None:continue
        q=V(q);d=(u*.55+V((0,.35,-.75))).normalized();l=L*r.uniform(.7,1.3);sd=V((r.uniform(-.3,.3),0,0));tube([tuple(q-u*.05),tuple(q+u*.05+d*l*.45+sd*l*.3),tuple(q+u*.02+d*l+sd*l*.6)],[th*.9,th,.008],H[i%len(H)],par,4,3)
def tufts3(par,c,P,L,th,seed,out=1.,k='hair'):
    r=random.Random(seed);H=m_(c,k)
    for p,n in P:p=V(p);n=V(n).normalized();sd=V((r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-.1,.2)));l=L*r.uniform(.8,1.25);tube([tuple(p-n*.1),tuple(p+n*l*.5+sd*l*.2),tuple(p+n*l+sd*l*.6)],[th,th*.85,.015],H,par,5,4)
def bear():
    D=quad(1.9,1.35,1.30,1.35,.50,(.55,.35,.95),(1.0,.85,.92),(.38,.50,.42,.22),('round',.40),('nub',.30),('#8a5630','#e0b888','#a06a3e'),(.20,'#4a6a8a'),1.2,vox=.13);x=fin(D);h=x['h'];f=x['fr'];M=m_('#5a3018','hair')
    for s in(-1,1):tube([(s*.05,f.y-.36,f.z+.06),(s*.38,f.y-.30,f.z+.02),(s*.72,f.y+.10,f.z-.05),(s*.86,f.y+.18,f.z+.14)],[.12,.15,.11,.01],M,h,8,6);tube([(s*.38,x['hp'].y-.80,x['hp'].z+.62),(s*.66,x['hp'].y-.68,x['hp'].z+.66)],[.09,.06],M,h,3,5)
    W=m_('#fffaf0','fabric');z=x['hp'].z+.88;cyl((0,x['hp'].y+.1,z),.50,.48,.26,W,par=h);[sph((.30*cos(a),x['hp'].y+.1+.30*sin(a),z+.30),(.27,.27,.22),W,par=h) for a in[i*1.05 for i in range(6)]];return D
def fox(k):
    D=quad(1.15,.52,.52,.95,.19,(.45,.75,.40),(.56,.50,.48),(.48,.20,.17,.14),('point',.62),('brush',1.0),('#e0702a','#fbf0e0','#fbf0e0'),(.15,'#c87a1a'),0,'#3a2420',1.05,vox=.075,nose='#1a1212');x=fin(D);tor((0,-1.12,.45),.40,.09,m_('#2f7f8a' if k else '#d87a2a','fabric'),(1.0,0,0),x['b'],n=24);return D
def tortoise():
    g=E((0,0,0));b=E((0,0,1.15),(0,0,0),g);S=m_('#8a9a5a');D={'g':g,'b':b};pr={'g':None,'b':'g'};Sh=m_('#7a5a34','leather');R_=random.Random(3)
    v=[];n=30
    sph((0,.05,.10),(1.62,1.95,1.45),Sh,par=b,sub=4);sph((0,.05,-.12),(1.78,2.1,.55),m_('#a8844a','leather'),par=b,sub=4)
    for i in range(7):
        for a0 in([0] if i==0 else [i*1.047]):
            q=0 if i==0 else .86;x,y=1.62*sin(q)*cos(a0),1.95*sin(q)*sin(a0);z=1.45*cos(q)*1.02+.10;o=cyl((x,.05+y,z-.03),.66,.50,.16,m_('#a87a42','leather'),(q*sin(a0)*-1.,q*cos(a0),0),b,6,.05);tor((x,.05+y,z+.04),.36,.03,m_('#6a4a28','leather'),(q*sin(a0)*-1.,q*cos(a0),0),b,n=6)
    for i,(s,y) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):l=E((s*1.15,y*1.25,1.0),(0,0,0),g);fuse(l,S,[((0,0,0),.42,(s*.12,0,-.78),.42)],.10,4);D[f'l{i}']=l;pr[f'l{i}']='g';[sph((s*.12+(k-1)*.2,-.38,-.92),.10,m_('#e8dcc0'),par=l,sub=2) for k in range(3)]
    h=E((0,-1.75,.15),(0,0,0),b);D['h']=h;pr['h']='b';fuse(h,S,[((0,.2,-.1),.40,(0,-.75,.45),.36),((0,-1.05,.75),(.56,.62,.52)),((0,-1.50,.60),(.40,.34,.32))],.075,5)
    for s in(-1,1):eye(h,(s*.36,-1.38,.95),.155,'#6a8aa0',(s*.45,-1,.02),True,'#8a9a5a');tube([(s*.18,-1.62,1.15),(s*.36,-1.62,1.22),(s*.56,-1.46,1.10)],[.09,.10,.02],m_('#f4f0e6','hair'),h,6,5)
    for i in range(7):x=(i-3)*.12;tube([(x,-1.70,.42),(x*1.1,-1.82,.12),(x*.6,-1.70,-.30+.12*abs(i-3))],[.08,.10,.012],m_('#f0ece2','hair'),h,6,5)
    for j in range(4):tor((0,-.25-.14*j,.12+.13*j),.40-.012*j,.035,m_('#74844a'),(1.0,0,0),h,n=24)
    tube([(-.34,-1.70,.50),(-.15,-1.86,.46),(.15,-1.86,.46),(.34,-1.70,.50)],[.025]*4,m_('#3a3a20'),h,6,4);t=E((0,1.95,-.2),(0,0,0),b);D['t']=t;pr['t']='b';tube([(0,0,0),(0,.35,-.1),(0,.6,-.05)],[.16,.10,.02],S,t);D['_pr']=pr;return D
def lion():
    D=quad(2.1,1.0,1.05,1.75,.42,(.70,.85,.90),(.92,.80,.86),(.40,.48,.40,.24),('round',.32),('rope',1.5),('#d89a48','#f0d4a0','#e8bc78'),(.19,'#e8a01a'),0,vox=.12);x=fin(D);h=x['h'];hp=x['hp'];C='#a8501a';P=[]
    for ring,(rr,dy,n,L_) in enumerate(((.95,-.05,20,.55),(1.12,.30,22,.75),(1.15,.75,22,.85),(1.0,1.15,18,.8))):
        for i in range(n):a=2*pi*i/n+ring*.15;P.append(((rr*cos(a)*1.02,hp.y+dy,hp.z-.10+rr*sin(a)-.22*ring*(sin(a)<0)),(cos(a),.35+.12*ring,sin(a)-.12*ring)))
    tufts3(h,C,P[:20],.62,.24,1);tufts3(h,'#8a3c14',P[20:42],.85,.27,2);tufts3(h,C,P[42:],.95,.28,3)
    fuse(h,m_('#8a3c14','hair'),[((0,hp.y+.55,hp.z-.15),(1.10,.75,1.05)),((0,hp.y+1.1,hp.z-.75),(.95,.8,.95))],.14,6);f=x['fr'];tufts3(h,C,[((q*.12,f.y+.05,f.z-.34),(q*.1,-.3,-1)) for q in(-2,-1,0,1,2)],.42,.10,4)
    for s in(-1,1):tube([(s*.22,hp.y-.84,hp.z+.50),(s*.45,hp.y-.84,hp.z+.62),(s*.72,hp.y-.62,hp.z+.52)],[.07,.10,.03],m_('#8a3c14','hair'),h,6,5)
    G_=m_('#f2b83a','gold');z=hp.z+.98;cyl((0,hp.y+.05,z),.44,.48,.22,G_,par=h,n=30);[cyl((.46*cos(a),hp.y+.05+.46*sin(a),z+.24),.11,.01,.32,G_,par=h,n=8,b=0) for a in[i*pi/3 for i in range(6)]];return D
def rhino():
    D=quad(2.4,1.45,1.40,1.35,.55,(.55,.05,1.05),(.86,.95,.80),(.75,.52,.46,.30),('side',.42),('rope',.8),('#8c8a94','#a4a2aa'),(.15,'#5a5048'),.6,'#5a5860',1.1,vox=.14,nose=None);x=fin(D);h=x['h'];f=x['fr'];Hn=m_('#e8dcc4','leather')
    tube([(0,f.y-.05,f.z+.36),(0,f.y-.32,f.z+.95),(0,f.y-.22,f.z+1.65)],[.30,.22,.02],Hn,h,8,6);tube([(0,f.y+.65,f.z+.58),(0,f.y+.55,f.z+.90),(0,f.y+.62,f.z+1.15)],[.20,.14,.02],Hn,h,6,5);b=x['b']
    for y,r in((-1.05,1.40),(.25,1.46),(1.45,1.34)):o=tor((0,y,.05),r,.13,m_('#7a7882'),(pi/2,0,0),b,(1.05,1.02,1),n=36)
    [sph((s*.22,f.y-.46,f.z+.08),(.08,.05,.07),m_('#3a3840'),par=h,sub=2) for s in(-1,1)];tufts3(h,'#2a1c16',[((q*.12,x['hp'].y-.1,x['hp'].z+.80),(q*.15,-.2,1)) for q in(-2,-1,0,1,2)],.32,.09,5)
    for s in(-1,1):tube([(s*.30,x['hp'].y-.90,x['hp'].z+.42),(s*.62,x['hp'].y-.72,x['hp'].z+.52)],[.10,.05],m_('#6a6872'),h,3,5)
    return D
def elephant():
    D=quad(2.5,1.75,1.75,2.1,.62,(.5,.25,1.2),(1.15,1.05,1.20),(.25,.55,.50,.30),('none',0),('rope',1.0),('#8a98aa','#a4b0c0'),(.17,'#4a5a6a'),1.,'#d8d4cc',1.0,False,.16,None);x=fin(D);h=x['h'];hp=x['hp'];M=m_('#8a98aa');M2=m_('#c8a0a0');f=x['fr']
    fuse(h,M,[((0,f.y+.1,f.z),.58,(0,f.y-.75,f.z-.9),.46),((0,f.y-.75,f.z-.9),.46,(0,f.y-.95,f.z-2.1),.34),((0,f.y-.95,f.z-2.1),.34,(0,f.y-1.45,f.z-2.75),.26),((0,f.y-1.45,f.z-2.75),.26,(0,f.y-1.85,f.z-2.35),.20)],.11,4)
    for s in(-1,1):
        fuse(h,M,[((s*1.75,hp.y+.55,hp.z+.05),(1.05,.16,1.35),(0,0,s*.45)),((s*1.55,hp.y+.45,hp.z-.75),(.6,.14,.7),(0,0,s*.45))],.10,5);sph((s*1.76,hp.y+.40,hp.z),(.80,.12,1.05),M2,(0,0,s*.45),h);tube([(s*.52,f.y+.05,f.z-.25),(s*.62,f.y-.65,f.z-.55),(s*.58,f.y-1.2,f.z-.15)],[.17,.15,.02],m_('#f4ecd8','paint'),h,8,6);tube([(s*.3,hp.y-1.0,hp.z+.55),(s*.75,hp.y-.85,hp.z+.62)],[.08,.04],m_('#5a5a62','hair'),h,3,4)
    b=x['b'];o=lathe([(1.6,.0),(1.62,-.05),(1.80,-.9),(1.78,-.95)],m_('#b83a3a','fabric'),(0,.2,1.05),(0,0,0),b,40);o.scale=(1.0,.92,1);sph((0,.2,1.05),(1.55,1.45,.80),m_('#b83a3a','fabric'),par=b,sub=4);tor((0,.2,.18),1.76,.09,m_('#f2b83a','gold'),(0,0,0),b,(1,.92,1));return D
def giraffe():
    D=quad(1.55,.85,.90,3.3,.27,(4.3,1.32,.44),(.50,.55,.50),(.50,.27,.25,.16),('side',.42),('rope',1.1),('#e8b450','#f4dca0'),(.18,'#7a4a1e'),0,'#6a4020',1.1,vox=.12,nose=None);x=fin(D);h=x['h'];hp=x['hp'];Sp=m_('#a85a24');R_=random.Random(5)
    for i in range(46):a=R_.uniform(0,6.28);y=R_.uniform(-1.6,1.7);k=max(0,1-(y/2.0)**2)**.5;sph((.85*k*cos(a)*1.0,y,.92*k*sin(a)+.02),(R_.uniform(.14,.26),R_.uniform(.18,.32),R_.uniform(.14,.24)),Sp,par=x['b'],sub=2)
    for i in range(34):k=R_.uniform(.02,.93);a=R_.uniform(0,6.28);y=-cos(1.32)*4.3*k;z=sin(1.32)*4.3*k;r=.55-.12*k;sph((r*.90*cos(a),y+r*.90*sin(a),z),(.14,.14,.21),Sp,par=h,sub=2)
    for s in(-1,1):cyl((s*.18,hp.y+.10,hp.z+.68),.07,.06,.45,m_('#e8b450'),par=h,n=10);sph((s*.18,hp.y+.10,hp.z+.95),.12,Sp,par=h,sub=2);sph((s*.12,x['fr'].y-.20,x['fr'].z+.10),(.05,.04,.04),m_('#4a2a1a'),par=h,sub=2);[tube([(s*(.33+.05*j),hp.y-.46,hp.z+.26+.02*j),(s*(.42+.06*j),hp.y-.58,hp.z+.36+.03*j)],[.025,.012],m_('#3a2014'),h,2,3) for j in range(3)]
    tufts3(h,'#8a4a1e',[((0,-cos(1.32)*4.3*k+.42,sin(1.32)*4.3*k),(0,1,.3)) for k in[i/16 for i in range(17)]],.35,.11,2);tor((0,-cos(1.32)*3.6-.02,sin(1.32)*3.6),.46,.11,m_('#d8402a','fabric'),(.2,0,0),h,n=26);return D
def pig():
    D=quad(1.35,.90,.88,.62,.25,(.25,.1,.78),(.74,.62,.70),(.30,.36,.34,.12),('point',.52),('curl',.9),('#f2a8a8','#f8c4bc'),(.14,'#3a7a9a'),1.,'#8a5a50',1.,vox=.10,nose=None);x=fin(D);f=x['fr'];cyl((0,f.y-.26,f.z),.36,.38,.14,m_('#f08a90'),(pi/2,0,0),x['h'],24);[sph((s*.13,f.y-.33,f.z+.02),(.06,.04,.09),m_('#a84a54'),par=x['h'],sub=2) for s in(-1,1)];W=m_('#f6f0e2','fabric');tube([(-.75,x['hp'].y+.05,x['hp'].z-.3),(-.70,x['hp'].y+.05,x['hp'].z+.55),(0,x['hp'].y+.05,x['hp'].z+.86),(.70,x['hp'].y+.05,x['hp'].z+.55),(.75,x['hp'].y+.05,x['hp'].z-.3)],[.12]*5,W,x['h'],8,6);return D
def dog():
    D=quad(1.25,.55,.58,1.15,.21,(.50,.95,.42),(.52,.50,.48),(.42,.24,.22,.14),('flop',.55),('up',.8),('#6a4a34','#c89a6a','#c89a6a'),(.14,'#6a5a3a'),0,'#4a3424',1.1,vox=.08);x=fin(D);tor((0,-1.15,.62),.44,.10,m_('#a8302c','leather'),(.7,0,0),x['b'],n=24);h=x['h'];hp=x['hp'];sph((0,hp.y+.05,hp.z+.30),(.55,.52,.32),m_('#a8aeb8','metal',r=.35),par=h);return D
def bull():
    D=quad(2.0,1.15,1.20,1.35,.38,(.45,.35,.98),(.80,.78,.78),(.42,.46,.40,.24),('side',.55),('rope',1.2),('#4a2c20','#c8a88a'),(.16,'#8a5a1e'),0,'#1c1414',1.1,vox=.12,hump=.30,nose=None);x=fin(D);h=x['h'];hp=x['hp'];f=x['fr']
    for s in(-1,1):tube([(s*.45,hp.y+.05,hp.z+.62),(s*1.15,hp.y,hp.z+.80),(s*1.45,hp.y-.10,hp.z+1.35),(s*1.25,hp.y-.15,hp.z+1.75)],[.20,.18,.12,.015],m_('#ece0c8','leather'),h,10,6);sph((s*.2,f.y-.36,f.z+.04),(.08,.05,.07),m_('#3a2018'),par=h,sub=2)
    tor((0,f.y-.42,f.z-.16),.18,.045,m_('#d8a03c','gold'),(pi/2-.3,0,0),h,n=24);tufts3(h,'#1a1210',[((q*.14,hp.y-.35,hp.z+.70),(q*.1,-.7,.5)) for q in(-3,-2,-1,0,1,2,3)],.38,.11,5);return D
def cat():
    D=quad(1.0,.42,.42,.85,.15,(.35,.9,.33),(.52,.44,.46),(.12,.22,.16,.12),('point',.52),('up',1.05),('#2a2632','#5a4a7a'),(.17,'#8ad03a'),0,'#1c1a24',1.05,vox=.07,nose='#d88a9a',nose_s=.8);x=fin(D);tor((0,-.92,.42),.34,.07,m_('#8a9a4a','fabric'),(1.0,0,0),x['b'],n=22);H=m_('#3a3058','fabric');hp=x['hp'];lathe([(.52,0),(.34,.05),(.28,.4),(.15,.75),(.02,1.0)],H,(0,hp.y+.02,hp.z+.36),(-.10,0,0),x['h'],24);return D
def sheep():
    D=quad(1.15,.85,.78,.85,.17,(.35,.45,.45),(.48,.50,.46),(.28,.27,.25,.12),('side',.42),('nub',.28),('#f4ece0','#e8c8a8'),(.13,'#6a4a2a'),0,'#5a4034',1.1,vox=.10);x=fin(D);R_=random.Random(2);W=m_('#f8f2e6','hair')
    for i in range(95):
        u=V((R_.gauss(0,1),R_.gauss(0,1),R_.gauss(0,1))).normalized()
        if u.z>-.6:sph((u.x*.98,u.y*1.42,.05+u.z*.92),R_.uniform(.24,.36),W,par=x['b'],sub=2)
    hp=x['hp'];[sph((cos(i*.7)*.30,hp.y+.05+sin(i*.7)*.25,hp.z+.46),.20,m_('#7a4a24','hair'),par=x['h'],sub=2) for i in range(9)];return D
def goat():
    D=quad(1.1,.52,.55,1.15,.17,(.60,1.0,.32),(.42,.48,.42),(.42,.22,.20,.12),('side',.50),('nub',.16),('#d8c8a0','#f4ead4','#f4ead4'),(.14,'#c8a01a'),0,'#4a3a2a',1.05,vox=.08);x=fin(D);h=x['h'];hp=x['hp'];f=x['fr']
    for s in(-1,1):tube([(s*.16,hp.y+.02,hp.z+.36),(s*.26,hp.y+.20,hp.z+.85),(s*.42,hp.y+.60,hp.z+1.05),(s*.52,hp.y+.92,hp.z+.80)],[.12,.11,.08,.01],m_('#8a7a62','leather'),h,10,6)
    tufts3(h,'#c8984a',[((q*.06,f.y+.05,f.z-.18),(0,.1,-1)) for q in(-1,0,1)],.55,.09,3);S=m_('#e8c870','fabric');cyl((0,hp.y-.02,hp.z+.42),.62,.58,.06,S,(-.1,0,0),h,28);sph((0,hp.y-.02,hp.z+.44),(.34,.34,.26),S,par=h);return D
def rabbit():return (lambda D:(fin(D),D)[1])(quad(.80,.48,.52,.48,.17,(.22,.75,.36),(.50,.46,.46),(.10,.22,.18,.12),('long',.72),('nub',.24),('#f4e8e0','#f0b0b8','#ffffff'),(.16,'#8a4a3a'),0,'#f0dcd4',1.2,vox=.07,nose='#e87a8a',nose_s=.7))
def horse():
    D=quad(1.75,.78,.85,2.0,.25,(1.55,1.02,.52),(.44,.58,.50),(.72,.30,.28,.26),('point',.38),('none',0),('#f0ece4','#e8d4cc'),(.17,'#3a6ac0'),0,'#8a8078',1.15,vox=.10,nose=None);x=fin(D);h=x['h'];hp=x['hp'];C='#e8c060'
    tufts3(h,C,[((0,.42-1.0*k,.25+1.62*k),(.35 if i%2 else -.35,.8,.15)) for i,k in enumerate([j/22 for j in range(23)])],.75,.17,3);tufts3(h,C,[((q*.08,hp.y-.05,hp.z+.46),(q*.1,-.8,.2)) for q in(-1,0,1)],.55,.13,4);t=D['t'];tufts3(t,C,[((q*.07,.0,0),(q*.06,.7,-.7)) for q in(-2,-1,0,1,2)],2.0,.20,6);B=m_('#3a5aa8','fabric');sph((0,.05,.32),(.84,1.0,.66),B,par=x['b'],sub=4);tor((0,.05,.12),.90,.06,m_('#f2b83a','gold'),(0,0,0),x['b'],(1,1.12,1),n=30);[sph((s*.14,x['fr'].y-.22,x['fr'].z+.06),(.05,.04,.05),m_('#4a3a3a'),par=h,sub=2) for s in(-1,1)];return D
def bird(c,beak,s_,comb=None,neckl=.5,body=(.62,.85,.62),leg=.55,eyec='#c87a1a',hat=None):
    g=E((0,0,0));b=E((0,0,leg+body[2]*.8),(0,0,0),g);M=m_(c[0]);M2=m_(c[1]);D={'g':g,'b':b};pr={'g':None,'b':'g'};fuse(b,M,[((0,0,0),body),((0,body[1]*.8,.25),(.25,.5,.25))],.08,6);tufts3(b,c[1],[((q*.10,body[1]*1.1,.30),(q*.12,.9,.8)) for q in(-2,-1,0,1,2)],.75,.14,2)
    h=E((0,-body[1]*.62,body[2]*.45),(0,0,0),b);D['h']=h;pr['h']='b';fuse(h,M,[((0,.1,-.1),.34,(0,-.12,neckl),.24),((0,-.18,neckl+.12),.33)],.07,5);z=neckl+.12;tube([(0,-.42,z+.02),(0,-.72,z-.03),(0,-.90 if beak>.8 else -.80,z-.06)],[.13,.10*beak+.02,.02],m_('#f0a020','paint'),h,6,5)
    for s in(-1,1):eye(h,(s*.19,-.36,z+.10),.10,eyec,(s*.6,-1,0));w=E((s*body[0]*.92,-.05,.15),(0,0,0),b);D[f'w{(s+1)//2}']=w;pr[f'w{(s+1)//2}']='b';fuse(w,M2,[((s*.06,.15,-.12),(.13,.55,.34))],.07,4);l=E((s*.24,.05,leg+.1),(0,0,0),g);D[f'l{(s+1)//2}']=l;pr[f'l{(s+1)//2}']='g';cyl((0,0,-leg*.5),.05,.06,leg,m_('#f0a020','paint'),par=l,n=10);[tube([(0,0,-leg),(q*.16,-.26,-leg-.06)],[.05,.03],m_('#f0a020','paint'),l,2,4) for q in(-1,0,1)]
    if comb:[sph((0,-.30+i*.14,z+.36-.04*abs(i-1)),(.05,.10,.14),m_('#d8302a','paint'),par=h,sub=2) for i in range(4)];sph((0,-.52,z-.22),(.06,.08,.14),m_('#d8302a','paint'),par=h,sub=2)
    D['_pr']=pr;return D
def goose():return bird(('#f8f4ea','#e8e4dc'),1.,1,neckl=1.15,body=(.62,.95,.60),eyec='#3a7a9a')
def hen():return bird(('#c8783a','#8a4a22'),.7,1,True,.42)
def rooster():return bird(('#d8a040','#2f6a5a'),.8,1,True,.75,(.60,.80,.60),.75)
def chick():
    g=E((0,0,0));b=E((0,0,.78),(0,0,0),g);Y=m_('#ffcf3a','hair');Y2=m_('#ffb81e','hair');O=m_('#f28a1e','paint');D={'g':g,'b':b};pr={'g':None,'b':'g'};fuse(b,Y,[((0,.05,-.05),(.58,.62,.52)),((0,.5,.12),(.18,.22,.18))],.055,6)
    h=E((0,-.10,.36),(0,0,0),b);D['h']=h;pr['h']='b';fuse(h,Y,[((0,-.04,.36),(.54,.51,.50))],.05,4);down(h,['#ffd24a','#ffc832','#ffdc68'],330,lambda u:None if u.y<-.50 and u.z>-.62 else (u.x*.51,-.04+u.y*.48,.36+u.z*.47),.17,.050,1);down(b,['#ffc832','#ffbe28','#ffd24a'],460,lambda u:(u.x*.55,.05+u.y*.59,-.05+u.z*.49),.20,.055,3);tufts3(h,'#ffb020',[((q*.05,-.05,.82),(q*.35,.5,1)) for q in(-1,0,1)],.24,.055,4)
    for s in(-1,1):
        P=V((s*.235,-.445,.43));sph(tuple(P),(.135,.10,.165),m_('#1a1012','paint',r=.08),par=h);sph(tuple(P+V((-s*.0+.045,-.085,.065))),.045,mat('#ffffff','emit',s=2),par=h,sub=2);sph(tuple(P+V((-.045,-.085,-.06))),.022,mat('#ffe0a0','emit',s=2),par=h,sub=2);sph((s*.36,-.43,.25),(.09,.04,.06),m_('#ff9a5a','skin'),(0,0,s*.6),h,2)
        w=E((s*.54,0,.05),(0,0,0),b);D[f'w{(s+1)//2}']=w;pr[f'w{(s+1)//2}']='b';fuse(w,Y2,[((s*.05,.06,-.10),(.09,.28,.22)),((s*.06,.30,-.16),(.06,.16,.11))],.04,4);l=E((s*.20,.04,.42),(0,0,0),g);D[f'l{(s+1)//2}']=l;pr[f'l{(s+1)//2}']='g';cyl((0,0,-.18),.04,.045,.40,O,par=l,n=10);[tube([(0,.02,-.38),(q*.10,-.14,-.38),(q*.15,-.22,-.40)],[.045,.04,.025],O,l,4,4) for q in(-1,0,1)]
    tube([(0,-.48,.33),(0,-.60,.32),(0,-.70,.27)],[.10,.075,.015],O,h,6,6);k=E((0,-.50,.27),(0,0,0),h);D['k']=k;pr['k']='h';tube([(0,0,0),(0,-.09,-.01),(0,-.15,.01)],[.075,.055,.012],m_('#d8741a','paint'),k,6,5);D['_pr']=pr;return D
def phoenix():
    g=E((0,0,0));b=E((0,0,0),(0,0,0),g);D={'g':g,'b':b};pr={'g':None,'b':'g'};c=['#ff3a08','#ff6a10','#ffa020','#ffd850'];Mx=[m_(q,'paint') for q in c];fuse(b,Mx[0],[((0,0,0),(1.5,2.6,1.4)),((0,2.0,.1),(.9,1.6,.7)),((0,-1.6,.5),(1.15,1.3,1.1))],.16,8);r=random.Random(3)
    for i in range(260):
        u=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized();p=(u.x*1.45,u.y*2.6,u.z*1.35);ob(rb(.42,1.0,.05,.02,2),Mx[r.choice([0,0,1,1,2])],p,(r.uniform(-.2,.2)+.25*(1 if u.z<0 else -1),0,-u.x*.5),b)
    h=E((0,-2.2,.8),(0,0,0),b);D['h']=h;pr['h']='b';fuse(h,Mx[1],[((0,.3,-.2),1.0,(0,-1.3,1.5),.62),((0,-1.3,1.5),.62,(0,-1.7,2.7),.55),((0,-2.1,3.1),(.72,.90,.70))],.12,6)
    for i in range(120):k=r.random();a=r.uniform(0,6.28);y=lerp3(.3,-1.7,k);z=lerp3(-.2,2.7,k);q=.95-.40*k;ob(rb(.30,.75,.04,.02,2),Mx[r.choice([0,1,2,2])],(q*cos(a),y+.5*q*sin(a),z+.4*q*sin(a)),(-.9+.3*sin(a),0,-cos(a)*.5),h)
    G_=m_('#ffd850','paint');tube([(0,-2.85,3.15),(0,-3.6,3.05),(0,-4.0,2.55)],[.34,.24,.02],G_,h,8,6);[tube([(q*.10,-1.9,3.65),(q*.25,-1.5,4.5+.3*(2-abs(q))),(q*.45,-.6,5.2+.5*(2-abs(q)))],[.10,.13,.02],Mx[2 if q%2 else 3],h,8,5) for q in(-2,-1,0,1,2)]
    for s in(-1,1):sph((s*.50,-2.62,3.35),(.20,.16,.20),mat('#fff4c0','emit',s=6),par=h);sph((s*.56,-2.75,3.35),(.08,.08,.12),m_('#3a0a04','paint'),par=h);tube([(s*.25,-2.9,3.60),(s*.62,-2.5,3.62)],[.10,.05],Mx[0],h,3,4)
    for s in(-1,1): # wings : arm + hand, three rows of feathers
        k=(s+1)//2;w=E((s*1.2,-.9,.6),(0,0,0),b);x=E((s*6.2,-.6,0),(0,0,0),w);D[f'w{k}']=w;D[f'x{k}']=x;pr[f'w{k}']='b';pr[f'x{k}']=f'w{k}';fuse(w,Mx[0],[((0,0,0),(.9,.9,.6),(s*6.2,-.6,0),(.55,.6,.42))],.14,5);fuse(x,Mx[0],[((0,0,0),(.55,.6,.42),(s*6.5,.3,0),(.25,.3,.2))],.12,4)
        for par,n,x0,x1,L0,L1,a0,a1 in((w,13,.4,6.4,4.6,6.6,.05,.10),(x,15,.2,7.0,6.8,7.6,.10,1.25)):
            for i in range(n):
                k_=i/(n-1);X=lerp3(x0,x1,k_);L=lerp3(L0,L1,k_)*(1-.25*(k_ if par is x else 0)**3);an=lerp3(a0,a1,k_**1.3)
                for row,(f_,zz,mi) in enumerate(((1.,0,3),(.66,.14,2),(.36,.26,1))):
                    l=L*f_;o=lathe([(.02,0),(.30,.15*l),(.40,.55*l),(.26,.88*l),(.0,l)],Mx[mi],(s*X,.05,zz),(-pi/2,0,0),par,10);o.scale=(1.05,.10,1);o.rotation_euler=(-pi/2,0,-s*an)
    t=E((0,2.9,.1),(0,0,0),b);D['t']=t;pr['t']='b'
    for i in range(9):
        q=(i-4)/4;L=11-3.*abs(q)+(1.5 if i%2 else 0);tube([(q*.3,0,0),(q*1.6,L*.35,.5-.3*abs(q)),(q*3.2,L*.7,.2),(q*4.0,L,-.4)],[.24,.30,.22,.05],Mx[i%3],t,12,5);sph((q*4.0,L,-.4),(.55,.85,.14),Mx[3],(0,0,-q*.4),t,3);sph((q*4.0,L,-.32),(.28,.45,.14),mat('#2ad0e8','emit',s=3),(0,0,-q*.4),t,2)
    D['_pr']=pr;return D
lerp3=lambda a,b,k:a+(b-a)*k
def feather():
    g=E((0,0,0));C=['#ffb01e','#ffc030','#ffd24a','#ffe07a'];n=46
    for i in range(n):
        t=i/(n-1);w=.40*max(0,sin(pi*min(1,.10+.90*t)**.75))**.8*(1.02-.35*t);z=.28+1.55*t;y=.10*sin(t*pi)
        for s_ in(-1,1):
            if (i+s_)%17==5:continue
            tube([(0,y,z),(s_*w*.55,y+.03,z+.13),(s_*w,y+.06*sin(i),z+.32)],[.034,.036,.006],m_(C[min(3,int((1-abs(t-.4))*4))] if t>.12 else '#fff2c8','hair'),g,4,3)
    tube([(0,0,-.35),(0,.06,.5),(0,.10,1.1),(0,.0,1.95)],[.040,.034,.024,.006],m_('#fff4d0','paint'),g,8,5);return dict(g=g,_pr={'g':None})
AN=dict(bear=bear,foxa=lambda:fox(0),foxb=lambda:fox(1),tortoise=tortoise,lion=lion,rhino=rhino,elephant=elephant,giraffe=giraffe,pig=pig,dog=dog,bull=bull,cat=cat,sheep=sheep,goat=goat,rabbit=rabbit,horse=horse,goose=goose,hen=hen,rooster=rooster,chick=chick,phoenix=phoenix,feather=feather)
if __name__=='__main__':
    for n,f in AN.items():
        if ONLY and n not in ONLY:continue
        reset();exp_hero(f(),n);print(n,'ok',flush=True)
