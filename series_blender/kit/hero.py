import sys;sys.path.insert(0,'/home/claude/bl');from heroes import *
import sky
def hero(p,rz,fc='/home/claude/bl/hero.png',hood=False,**fk):
    kw=dict(mouth='smirk',hair='#b98a3c',frk=1,band=1);kw.update(fk);s=Base(p,rz,face2(fc,**kw),'#f0c4a0','#23272f','#3c4250','#f2efe8',sole='#ff4a2e');m=s.m;D=m('#23272f');Nn=mat('#2fe6e0','emit',s=5)
    box((0,-.50,.62),(1.18,.16,.62),D,.12,par=s.b,seg=5);box((0,0,.10),(1.62,1.04,.24),m('#1a1d24'),.09,par=s.b)
    # hood down behind the neck, neon rim
    P=[(-.86,-.18,2.02),(-.70,-.52,1.86),(0,-.70,1.70),(.70,-.52,1.86),(.86,-.18,2.02),(.70,.62,2.18),(0,.92,2.26),(-.70,.62,2.18),(-.86,-.18,2.02)];tube(P,[.25,.25,.24,.25,.27,.34,.38,.34,.25],D,s.b,12,8)
    tube([(x*1.02,y-.10 if y<0 else y*1.0,z+.235) for x,y,z in P],[.034]*9,Nn,s.b,12,6);sph((0,.86,1.72),(.72,.36,.58),D,(.25,0,0),s.b,4)
    [tube([(q*.24,-.80,1.72),(q*.26,-.62,1.4),(q*.25,-.56,1.05)],[.035]*3,m('#f2efe8'),s.b) for q in(-1,1)]
    for q,(a,f) in zip((-1,1),s.arm):box((q*.325,0,-.42),(.03,.12,1.0),Nn,.01,par=a);box((q*.29,0,-.30),(.03,.12,.72),Nn,.01,par=f);box((0,0,-.66),(.60,.66,.16),m('#1a1d24'),.05,par=f)
    r=random.Random(5);H=m('#d9a648','hair');sph((0,.08,1.12),(.75,.70,.42),H,par=s.h,sub=4)
    # hair that sticks out under the cap : sides, neck, and a tuft through the strap opening
    for q in(-1,1):
        for i in range(6):y=-.42+i*.19;tube([(q*.62,y,1.24),(q*.76,y+.02,1.06),(q*(.80+.05*(i%2)),y+.10,.86-.05*(i%3))],[.15,.13,.01],H,s.h,6,5)
    for i in range(9):x=-.56+i*.14;tube([(x,.55,1.10),(x*1.05,.74,.86),(x*1.1,.84,.52+.07*(i%3))],[.15,.14,.01],H,s.h,6,5)
    for i in range(9):x=-.50+i*.125;tube([(x*.8,-.50,1.50),(x*.95-.02,-.76,1.50+.06*(i%2)),(x-.10,-.88,1.24+.07*((i*2)%3)),(x-.17,-.80,1.10+.06*(i%3))],[.13,.14,.11,.01],H,s.h,8,5)
    # backwards cap
    C=m('#e8432a','fabric');Ck=m('#b52f1c','fabric');Wh=m('#f4efe4','fabric');N1=28;N2=12;v=[];f=[]
    for a in range(N2+1):
        e=a/N2*pi/2
        for b in range(N1):
            t=b*2*pi/N1;v.append((cos(t)*cos(e)**.72*.84,sin(t)*cos(e)**.72*.80+.05,1.27+sin(e)*.60))
    f=[(a*N1+b,a*N1+(b+1)%N1,(a+1)*N1+(b+1)%N1,(a+1)*N1+b) for a in range(N2) for b in range(N1) if not(a<4 and 18<=b<=23)]
    o=ob(mesh('cap',v,f),C,par=s.h);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.07;so.offset=1;sb=o.modifiers.new('b','SUBSURF');sb.levels=sb.render_levels=1
    tor((0,.05,1.285),.84,.055,Ck,(0,0,0),s.h,(1,.955,1),48,10);sph((0,.05,1.90),(.085,.085,.05),Ck,par=s.h)
    for k in range(6):
        t=k*pi/3+.52;tube([(cos(t)*cos(e)**.72*.905,sin(t)*cos(e)**.72*.865+.05,1.27+sin(e)*.665) for e in[q*pi/2/8 for q in range(0 if not 4.<t%6.28<5.4 else 3,9)]],[.018]*(9 if not 4.<t%6.28<5.4 else 6),Ck,s.h,4,3)
    ar=[(cos(t)*.50,-.80+.10*abs(cos(t)),1.30+sin(t)*.33) for t in[pi*q/10 for q in range(11)]];tube(ar,[.05]*11,Ck,s.h,4,4)
    # brim, pointing back and slightly down
    v=[];f=[];n=20;m2=6
    for a in range(n+1):
        t=pi*a/n
        for b in range(m2+1):
            k=b/m2;x=cos(t)*.80;y0=.05+sin(t)*.76;v.append((x*(1+.02*k),y0+k*(.80*sin(t)**.75),1.29-.10*k-.16*(x/.8)**2*k-.10*k*k))
    f=[(a*(m2+1)+b,(a+1)*(m2+1)+b,(a+1)*(m2+1)+b+1,a*(m2+1)+b+1) for a in range(n) for b in range(m2)];o=ob(mesh('brim',v,f),C,par=s.h);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.09;so.offset=0;sb=o.modifiers.new('b','SUBSURF');sb.levels=sb.render_levels=1
    text('X',(0,.05,1.5),.01,Wh,par=s.h) if 0 else None
    K=m("#f2b21c","paint",r=.25)
    for q in(-1,1):cyl((q*.54,-.86,1.60),.27,.25,.22,K,(pi/2-.35,0,q*.55),s.b,36,.06);cyl((q*.60,-.985,1.56),.13,.13,.04,Nn,(pi/2-.35,0,q*.55),s.b,24,.01)
    return s
def pz(s,al=(0,0,0),ar=(0,0,0),h=(0,0,0),b=(0,0,0),ll=0,lr=0):
    for (A,F),q,e in zip(s.arm,(al,ar),(1,-1)):A.rotation_euler=(q[0],e*q[1],0);F.rotation_euler=(q[2],0,0)
    s.h.rotation_euler=h;s.b.rotation_euler=b;s.leg[0].rotation_euler=(ll,0,0);s.leg[1].rotation_euler=(lr,0,0);return s
if __name__=='__main__':
    reset();sky._c.clear();city();jet((3,112,46),(0,0,.35))
    for i in range(80):a=R.uniform(0,6.28);q=60+R.random()**.7*400;cloud((q*cos(a),40+q*sin(a),-50-R.uniform(0,14)),R.uniform(1.0,2.2),i,R.uniform(0,6),.6)
    pz(hero((-.2,-2.6,0),.12),(-.25,.16,-1.1),(-.1,.14,-.35),(-.04,.03,.10),(0,0,.05),.06,-.06)
    world(elev=30,rot=-118,strength=1.0,sune=4.6,ang=1.6,sunc='#ffc79a',top='#3a3fa8',mid='#e07a9a',low='#ffc078');haze((60,110,170),'#ffb49a',.06);area((-6,-14,9),(0,-2.6,4),7,420,'#ffe2cc');area((5,3,10),(0,-2.6,5),5,560,'#ff7ab0');area((-7,2,8),(-1,-2.6,4),4,420,'#4fe0e8')
    A=sys.argv[1:];render('/home/claude/bl/'+A[0],int(A[1]),int(A[2]),int(A[3]),cam=((.3,-16.5,3.9),(0,0,4.1)),lens=52,fst=1.8,focus=13.7,exp=.25)
