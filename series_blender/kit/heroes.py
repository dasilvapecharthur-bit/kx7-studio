import sys;sys.path.insert(0,'/home/claude/bl');from sky import *
import sky
from PIL import Image,ImageDraw
def face2(path,eye='n',mouth='smile',brow=0.,look=(0,0),hair='#2a1a14',lash=0,scar=0,frk=0,band=0):
    N=2048;im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im);u=N/100;ink=(26,16,18,255)
    def ln(P,w,c=ink):
        P=[(x*u,y*u) for x,y in P];d.line(P,fill=c,width=int(w*u),joint='curve');[d.ellipse((x-w*u/2,y-w*u/2,x+w*u/2,y+w*u/2),fill=c) for x,y in(P[0],P[-1])]
    el=lambda x,y,a,b,c:d.ellipse(((x-a)*u,(y-b)*u,(x+a)*u,(y+b)*u),fill=c);hc=tuple(int(int(hair[i:i+2],16)*.8) for i in(1,3,5))+(255,)
    for s in(-1,1):
        X=50+s*18+look[0]*2;Y=47-look[1]*2
        if eye=='closed':ln([(X-6+12*i/20,Y+3*sin(pi*i/20)) for i in range(21)],2.2)
        else:
            h=dict(n=8.2,wide=9.6,half=8.2)[eye];el(X,Y,5.3,h,ink);el(X+1.5,Y-h*.42,1.75,2.2,(255,255,255,255));el(X-1.5,Y+h*.42,.95,1.1,(255,255,255,170))
            if eye=='half':d.rectangle(((X-7)*u,(Y-h-1)*u,(X+7)*u,(Y-h*.28)*u),fill=(0,0,0,0));ln([(X-6.4,Y-h*.28),(X+6.4,Y-h*.28)],2.2)
        if lash:ln([(X+s*4.4,Y-6),(X+s*8.2,Y-9.2)],1.7);ln([(X+s*5.2,Y-3.4),(X+s*9,Y-5.4)],1.5)
        by=33;ln([(X-s*7.6+s*15.2*i/14,by+brow*4*(1-2*i/14)-1.8*sin(pi*i/14)) for i in range(15)],3.6,hc)
        if frk:[el(50+s*(27+a),61+b,1.1,1.1,(120,60,40,140)) for a,b in((0,0),(3.6,2.4),(-3,3))]
    if mouth=='smile':ln([(41.5+17*i/20,71+3.6*sin(pi*i/20)) for i in range(21)],2.1)
    elif mouth=='smirk':ln([(43+16*i/20,73-3.2*(i/20)**2+1.4*sin(pi*i/20)) for i in range(21)],2.1)
    elif mouth=='flat':ln([(44,72.5),(56,72.5)],2.1)
    if scar:ln([(72,26),(66,38)],1.5,(150,70,60,200))
    if band:d.rounded_rectangle((60*u,60*u,76*u,67*u),1.5*u,fill=(236,205,170,255));[el(64+i*4,63.5,.6,.6,(180,140,110,255)) for i in range(3)]
    im.resize((1024,1024),Image.LANCZOS).save(path);return path
class Base:
    def __init__(s,p,rz,fc,skin,top,legs,shoe,glove=None,sole='#f2efe8',tk='fabric',sleeve=None,wt=1.):
        g=s.g=E(p,(0,0,rz));m=lambda c,k='fabric',**o:mat(c,k,var=0,**o);s.m=m;T=m(top,tk);L=m(legs);Sh=m(shoe,'leather');So=m(sole,'leather');s.Sk=Sk=m(skin,'skin');Gl=m(glove,'leather') if glove else Sk;SL=m(sleeve,tk) if sleeve else T
        b=s.b=E((0,0,2.45),(0,0,0),g);bm=rb(1.72*wt,.98,1.92,.20,5).copy()
        for v in bm.vertices:k=(v.co.z+.96)/1.92;v.co.x*=.88+.16*k
        ob(bm,T,(0,0,.96),par=b)
        h=s.h=E((0,0,1.96),(0,0,0),b);cyl((0,0,.06),.34,.34,.3,Sk,par=h);box((0,0,.80),(1.34,1.22,1.30),Sk,.30,par=h,seg=8);fm=ob(mesh('f',[(-.64,0,-.64),(.64,0,-.64),(.64,0,.64),(-.64,0,.64)],[(0,1,2,3)]),facemat(fc),(0,-.617,.82),par=h);uv=fm.data.uv_layers.new();[setattr(uv.data[i],'uv',q) for i,q in enumerate(((0,0),(1,0),(1,1),(0,1)))]
        ob(rb(.17,.17,.15,.07,5),Sk,(0,-.635,.72),par=h)
        for q in(-1,1):box((q*.69,.03,.76),(.14,.28,.34),Sk,.065,par=h,seg=4)
        s.arm=[];s.leg=[]
        for q in(-1,1):
            a=E((q*(1.03*wt+.16),0,1.72),(0,q*.10,0),b);box((0,0,-.42),(.62,.68,1.12),SL,.20,par=a,seg=6);f=E((0,0,-.92),(-.22,0,0),a);box((0,0,-.30),(.56,.62,.86),SL,.18,par=f,seg=6);s.arm.append((a,f));box((0,-.01,-.92),(.46,.50,.46),Gl,.17,par=f,seg=6)
            for i in range(3):tube([(-.15+i*.15,-.10,-1.05),(-.155+i*.155,-.15,-1.24),(-.15+i*.15,-.27,-1.32)],[.095,.09,.065],Gl,f,6,6)
            tube([(-q*.2,-.10,-.82),(-q*.33,-.22,-.98),(-q*.30,-.33,-1.10)],[.095,.09,.065],Gl,f,6,6)
            l=E((q*.44*wt,0,2.52),(0,0,0),g);box((0,0,-.62),(.76,.82,1.36),L,.18,par=l,seg=5);box((0,0,-1.52),(.70,.76,.98),L,.16,par=l,seg=5);box((0,-.16,-2.22),(.80,1.20,.40),Sh,.17,par=l,seg=6);box((0,-.16,-2.44),(.86,1.28,.18),So,.07,par=l,seg=3);s.leg.append(l)
            [box((0,-.52+.12*i,-2.03),(.36,.05,.05),So,.02,(.5,0,0),l) for i in range(3)]
E0=None
def hoodie(p,rz): # 1 : boy, oversized dark hoodie, neon piping, headset
    s=Base(p,rz,face2('/home/claude/bl/h1.png',mouth='smirk',hair='#15100f'),'#8a5636','#23272f','#3c4250','#f2efe8',sole='#ff4a2e');m=s.m;D=m('#23272f');Nn=mat('#2fe6e0','emit',s=5)
    box((0,-.50,.62),(1.18,.16,.62),D,.12,par=s.b,seg=5);box((0,0,.10),(1.62,1.04,.24),m('#1a1d24'),.09,par=s.b)
    tube([(-.86,-.18,2.02),(-.70,-.52,1.86),(0,-.70,1.70),(.70,-.52,1.86),(.86,-.18,2.02),(.62,.55,2.30),(0,.78,2.42),(-.62,.55,2.30),(-.86,-.18,2.02)],[.25]*9,D,s.b,12,8);[tube([(q*.24,-.80,1.72),(q*.26,-.62,1.4),(q*.25,-.56,1.05)],[.035]*3,m('#f2efe8'),s.b) for q in(-1,1)]
    for q,(a,f) in zip((-1,1),s.arm):box((q*.325,0,-.42),(.03,.12,1.0),Nn,.01,par=a);box((q*.29,0,-.30),(.03,.12,.72),Nn,.01,par=f);box((0,0,-.66),(.60,.66,.16),m('#1a1d24'),.05,par=f)
    H=m('#15100f','hair');box((0,-.02,1.36),(1.28,1.20,.22),H,.10,par=s.h,seg=4)
    bm=rb(1.86,1.44,1.94,.52,9);ob(bm,D,(0,.26,.86),par=s.h);tube([(-.80,-.40,.06),(-.90,-.46,.80),(-.72,-.50,1.52),(0,-.52,1.76),(.72,-.50,1.52),(.90,-.46,.80),(.80,-.40,.06)],[.15]*7,D,s.h,12,8);tube([(-.80,-.55,.12),(-.90,-.61,.80),(-.72,-.65,1.52),(0,-.67,1.76),(.72,-.65,1.52),(.90,-.61,.80),(.80,-.55,.12)],[.032]*7,Nn,s.h,12,6)
    K=m('#f2b21c','paint',r=.25);tube([(-1.0,.1,.8),(-1.0,.1,1.5),(0,.1,1.98),(1.0,.1,1.5),(1.0,.1,.8)],[.085]*5,K,s.h,12,6)
    for q in(-1,1):cyl((q*1.04,.1,.78),.34,.31,.28,K,(0,q*pi/2,0),s.h,36,.07);cyl((q*1.20,.1,.78),.15,.15,.04,Nn,(0,pi/2,0),s.h,24,.01)
    return s
def pilot(p,rz): # 2 : boy, bomber jacket with shearling, goggles, messy blond
    s=Base(p,rz,face2('/home/claude/bl/h2.png',mouth='smile',hair='#b98a3c',frk=1,band=1),'#f0c4a0','#6a3b22','#39455c','#3a2418',tk='leather',sole='#d9b98a');m=s.m;F=m('#f0e2c6');Lh=m('#6a3b22','leather')
    r=random.Random(5);[sph((cos(a)*.66,sin(a)*.52-.04,1.96+.10*sin(a)),.23+r.uniform(-.03,.03),F,par=s.b,sub=3) for a in[i*6.28/18 for i in range(18)]];box((0,-.485,1.0),(.42,.08,1.75),m('#e9e2d2'),.04,par=s.b);[box((q*.24,-.52,1.0),(.10,.08,1.8),m('#d8a03c','gold'),.03,par=s.b) for q in(-1,1)];box((0,0,.08),(1.62,1.06,.30),m('#3a2418'),.10,par=s.b);[box((q*.56,-.51,.66),(.44,.08,.40),Lh,.06,par=s.b) for q in(-1,1)];cyl((.55,-.52,1.36),.17,.17,.05,m('#d8482f','paint'),(pi/2,0,0),s.b)
    for a,f in s.arm:[sph((cos(t)*.24,sin(t)*.27,-.68),.14,F,par=f,sub=2) for t in[i*6.28/10 for i in range(10)]]
    H=m('#d9a648','hair');sph((0,.06,1.26),(.74,.70,.44),H,par=s.h,sub=4)
    for i in range(46):
        a=r.uniform(-pi,pi);e=r.uniform(.1,1.4);n=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
        if n.y<-.4 and n.z<.5:continue
        q=V((n.x*.66,n.y*.62+.06,n.z*.42+1.24));L=r.uniform(.30,.50);t=(n+V((-.25,-.15,.35))).normalized();tube([q-n*.1,q+t*L*.5,q+t*L+V((-.10,-.05,-.06))],[.17,.13,.01],H,s.h,6,5)
    for i in range(6):x=-.52+i*.2;tube([(x,-.40,1.44),(x-.05,-.66,1.42),(x-.16,-.72,1.20+.05*(i%2))],[.15,.13,.01],H,s.h,6,5)
    Bs=m('#d8a03c','gold');tor((0,.03,1.34),.72,.06,m('#2a1a14','leather'),(-.22,0,0),s.h,(1,.95,1));[(tor((q*.29,-.70,1.50),.23,.065,Bs,(pi/2-.4,0,0),s.h),sph((q*.29,-.69,1.50),(.21,.06,.21),m('#ff9a3c','paint',r=.05),(-.4,0,0),s.h)) for q in(-1,1)];return s
def braids(p,rz): # 3 : girl, yellow parka, long black braids, tool belt
    s=Base(p,rz,face2('/home/claude/bl/h3.png',mouth='smile',hair='#16100f',lash=1),'#b87850','#f0b818','#2c3f52','#d8482f',wt=.94);m=s.m;Y=m('#f0b818','leather')
    bm=rb(1.76,1.10,1.0,.18,5).copy()
    for v in bm.vertices:k=(.5-v.co.z);v.co.x*=1+.16*k;v.co.y*=1+.14*k
    ob(bm,Y,(0,0,-.05),par=s.b);box((0,-.53,.9),(.14,.07,1.9),m('#e9e2d2'),.03,par=s.b);[box((0,-.58,.25+i*.42),(.24,.08,.12),m('#3a2418','wood'),.04,par=s.b) for i in range(4)];tube([(-.80,-.2,2.0),(-.5,-.55,1.86),(0,-.66,1.74),(.5,-.55,1.86),(.80,-.2,2.0),(.55,.6,2.26),(0,.80,2.36),(-.55,.6,2.26),(-.80,-.2,2.0)],[.22]*9,Y,s.b,12,8)
    box((0,0,.42),(1.74,1.12,.17),m('#5a3524','leather'),.04,par=s.b);[box((x,-.60,.20),(.34,.20,.42),m('#5a3524','leather'),.07,par=s.b) for x in(-.62,.60)];cyl((.60,-.62,.48),.05,.05,.5,m('#d8482f','paint'),par=s.b);cyl((-.62,-.62,.50),.04,.04,.5,St(),par=s.b)
    H=m('#1a1214','hair');sph((0,.10,1.22),(.76,.72,.50),H,par=s.h,sub=4);[tube([(q*.04,-.50,1.62),(q*.40,-.60,1.48),(q*.66,-.42,1.14),(q*.72,-.10,.80)],[.13,.17,.16,.10],H,s.h,10,6) for q in(-1,1)]
    for q in(-1,1):
        for i in range(11):sph((q*(.80+.12*sin(i*.35)),.05-.05*i*.4-.12,.62-i*.215),(.20-.004*i,.18,.155),H,(0,q*(.5 if i%2 else -.5),0),s.h,3)
        tor((q*.95,-.36,-1.72),.13,.06,mat('#2fe6e0','emit',s=3),(0,0,0),s.h);tube([(q*.95,-.36,-1.75),(q*.99,-.40,-2.0),(q*.94,-.42,-2.2)],[.13,.14,.01],H,s.h)
    return s
def helmet(p,rz): # 4 : small explorer in a glass helmet, white suit
    s=Base(p,rz,face2('/home/claude/bl/h4.png',eye='wide',mouth='smile',hair='#7a3418',brow=-.2),'#e8b08a','#ece8de','#ece8de','#d8602a',glove='#d8602a',sole='#2a2f3a');m=s.m;W=m('#ece8de');O=m('#d8602a','paint');K=m('#2a2f3a','leather')
    box((0,.74,1.1),(1.3,.62,1.7),m('#d9d4c8','paint'),.18,par=s.b,seg=5);[cyl((q*.36,1.0,1.2),.22,.22,1.3,O,par=s.b,n=28,b=.08) for q in(-1,1)];box((0,-.52,1.22),(.92,.16,.62),m('#d9d4c8','paint'),.08,par=s.b);[cyl((-.28+i*.19,-.62,1.32),.065,.065,.05,mat(c,'emit',s=4),(pi/2,0,0),s.b,16,.01) for i,c in enumerate(('#ff4030','#ffb02e','#54ff9a'))];box((.06,-.61,1.10),(.5,.04,.14),mat('#2fe6e0','emit',s=2.5),.02,par=s.b);tube([(.42,-.55,1.1),(.86,-.45,.8),(.78,.4,.7)],[.07]*3,K,s.b)
    for a,f in s.arm:[tor((0,0,z),.33,.05,O,par=a) for z in(-.62,)];tor((0,0,-.62),.30,.06,K,par=f)
    for l in s.leg:tor((0,0,-1.1),.42,.05,O,par=l)
    tor((0,0,1.98),.80,.13,O,par=s.b);H=m('#8a3c1c','hair');r=random.Random(8);sph((0,.05,1.26),(.72,.68,.40),H,par=s.h,sub=4)
    for i in range(34):a=r.uniform(-pi,pi);e=r.uniform(.0,1.4);n=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)));q=V((n.x*.62,n.y*.60+.05,n.z*.38+1.24)) if not(n.y<-.4 and n.z<.35) else None;q and tube([q,q+n*.2+V((.05,-.04,.04)),q+n*.26+V((.16,-.06,-.03))],[.17,.12,.01],H,s.h,6,5)
    gl=bpy.data.materials.new('gl');gl.use_nodes=True;n=gl.node_tree.nodes;l=gl.node_tree.links;n.remove(n['Principled BSDF']);tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.98,1,1);gs=n.new('ShaderNodeBsdfGlossy');gs.inputs[1].default_value=.03;fr=n.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.35;mx=n.new('ShaderNodeMixShader');l.new(fr.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(gs.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0]);o=sph((0,.02,.92),(1.13,1.10,1.08),gl,par=s.h,sub=5);o.visible_shadow=False;o.visible_diffuse=False
    [cyl((q*1.08,.02,.9),.26,.22,.22,O,(0,q*pi/2,0),s.h,32,.06) for q in(-1,1)];cyl((.95,.3,2.0),.025,.02,1.0,K,(0,.25,0),s.h,8,0);sph((1.07,.3,2.5),.08,mat('#ff4030','emit',s=8),par=s.h,sub=2);return s
if __name__=='__main__':
    reset();sky._c.clear();city();jet((3,112,46),(0,0,.35))
    for i in range(80):a=R.uniform(0,6.28);q=60+R.random()**.7*400;cloud((q*cos(a),40+q*sin(a),-50-R.uniform(0,14)),R.uniform(1.0,2.2),i,R.uniform(0,6),.6)
    X=[-4.35,-1.45,1.45,4.35];hs=[f((x,-2.6,0),-x*.05) for f,x in zip((hoodie,pilot,braids,helmet),X)]
    P=[((-.1,.10,-.35),(.15,.22,-1.5)),((-.2,.15,-.5),(-.1,.15,-.3)),((.15,.35,-1.3),(-.1,.12,-.4)),((-.1,.16,-.35),(-2.2,-.5,-.6))]
    for h,(a,b) in zip(hs,P):
        for (A,F),q,e in zip(h.arm,(a,b),(1,-1)):A.rotation_euler=(q[0],e*q[1],0);F.rotation_euler=(q[2],0,0)
    for i,x in enumerate(X):cyl((x,-4.75,.12),.62,.62,.2,Dk(),(0,0,0),n=40);text(str(i+1),(x,-5.45,.75),1.0,mat(NEON[(1,2,0,4)[i]],'emit',s=6),(pi/2-.1,0,0),None,.05)
    world(elev=30,rot=-118,strength=1.0,sune=4.6,ang=1.6,sunc='#ffc79a',top='#3a3fa8',mid='#e07a9a',low='#ffc078');haze((60,110,170),'#ffb49a',.06);area((-6,-14,9),(0,-2.6,4),7,420,'#ffe2cc');area((5,3,10),(0,-2.6,5),5,560,'#ff7ab0');area((-7,2,8),(-2,-2.6,4),4,380,'#4fe0e8')
    A=sys.argv[1:];render('/home/claude/bl/'+A[0],int(A[1]),int(A[2]),int(A[3]),cam=((0,-22,4.6),(0,0,3.5)),lens=float(A[4]) if len(A)>4 else 50,fst=2.2,focus=19.2,exp=.25)
