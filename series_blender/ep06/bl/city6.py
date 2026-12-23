# "The Hole" : a whole city on the clouds. plaza + shaft + pit (unique), 8 blocks and 2 street tiles (instanced by the film engine)
import sys;sys.argv=[sys.argv[0]]+sys.argv[1:]
_s=open('/home/claude/bl/bake5.py').read();_s=_s[:_s.index("def helm(")]
_s=_s.replace("c='room' if P[:,0].mean()<-150 else 'pier' if P[:,1].mean()<-10.4 and P[:,1].mean()>-90 and abs(P[:,0]).mean()<30 else 'far' if P[:,1].mean()>66 or abs(P[:,0]).mean()>30 or P[:,1].mean()<-14 else int((P[:,1].mean()+16)//ychunk)","c=chunk(P)")
_s=_s.replace("lim=maxe*(10 if c=='far' else 1)","lim=dict(b=9,t=9,l=9,p=22).get(c[0],3.6) if isinstance(c,str) else maxe")
_s=_s.replace("if not ps and o.name=='chroom'","if not ps and o.name=='chpit'")
exec(_s)
import numpy as np
def chunk(P):
    x,y=P[:,0].mean(),P[:,1].mean()
    if x>900:
        k=int((x-1000+30)//60)
        return f't{k}' if y>700 else f'l{k}' if y>300 else f'b{k}'
    if x<-300:return 'pit'
    r=(x*x+y*y)**.5
    if r<14 and P[:,2].mean()<-1.2:return 'shaft'
    return 'h%d'%((x>0)*1+(y>0)*2)
ORG={**{f'b{k}':(1000+60*k,0) for k in range(8)},**{f'l{k}':(1000+60*k,400) for k in range(8)},**{f't{k}':(1000+60*k,800) for k in range(3)}}
class Acc:
    def __init__(s,o,par=None):s.o=o;s.d={};s.M=Matrix.Identity(4)
    def at(s,p,rz=0):s.M=Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z');return s
    def q(s,m,*P):v,f=s.d.setdefault(m,([],[]));n=len(v);v.extend(tuple(s.M@V(p)) for p in P);f.append(tuple(range(n,n+len(P))))
    def box(s,m,p,d,faces='xXyYzZ'):
        x,y,z=p;a,b,c=d[0]/2,d[1]/2,d[2]/2;F=dict(X=[(a,-b,-c),(a,b,-c),(a,b,c),(a,-b,c)],x=[(-a,b,-c),(-a,-b,-c),(-a,-b,c),(-a,b,c)],y=[(-a,-b,-c),(a,-b,-c),(a,-b,c),(-a,-b,c)],Y=[(a,b,-c),(-a,b,-c),(-a,b,c),(a,b,c)],Z=[(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)],z=[(-a,b,-c),(a,b,-c),(a,-b,-c),(-a,-b,-c)])
        for k in faces:s.q(m,*[(x+u,y+v,z+w) for u,v,w in F[k]])
    def cyl(s,m,p,r,h,n=14,r2=None,cap=1):
        x,y,z=p;r2=r if r2 is None else r2
        for i in range(n):
            a,b=2*pi*i/n,2*pi*(i+1)/n;s.q(m,(x+r*cos(a),y+r*sin(a),z),(x+r*cos(b),y+r*sin(b),z),(x+r2*cos(b),y+r2*sin(b),z+h),(x+r2*cos(a),y+r2*sin(a),z+h))
        if cap:s.q(m,*[(x+r2*cos(2*pi*i/n),y+r2*sin(2*pi*i/n),z+h) for i in range(n)])
    def flush(s):
        for m,(v,f) in s.d.items():
            me=mesh('ac',[(a+s.o[0],b+s.o[1],c) for a,b,c in v],f,True);ob(me,m)
EMW=lambda r:mat(r.choice(WARM),'emit',s=r.choice([1.6,2.2,3.0]))
def lc(A,p,rz,L,c,r,lod=0,H=8.0,W=7.4,front=True,back=False):
    A.at(p,rz);C=paint(c,var=0);F=paint('#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.6) for i in(1,3,5)),var=0);y=-W/2
    if lod:
        A.box(C,(0,0,H/2),(L,W,H),'xXyYZ');n=max(1,int(L//5.6))
        for i in range(n):
            X=(i-(n-1)/2)*L/n
            if r.random()<.75:A.q(EMW(r) if r.random()<.62 else mat('#1d3242','paint',r=.06,var=0),*[(X+a*1.6,y-.12,4.6+b*1.35) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
        A.box(F,(0,y-.1,H-.2),(L,.3,.4),'yZz');return
    A.box(C,(0,0,H/2),(L-.3,W-.3,H-.2),'xXyYZz')
    for e in(-1,1):
        A.box(F,(e*(L/2-.15),y+.12,H/2),(.44,.44,H),'xXyY');A.box(F,(e*(L/2-.15),-y-.12,H/2),(.44,.44,H),'xXyY')
        for z in(.2,H-.2):A.box(F,(e*(L/2-.12),0,z),(.32,W-.5,.4),'xXZz')
    for z in(.2,H-.2):[A.box(F,(0,e*(W/2-.10),z),(L-.5,.34,.4),'yYZz') for e in(-1,1)]
    k=int(L/1.7)
    for e in(-1,1):
        for i in range(k):A.box(C,(-L/2+.9+i*(L-1.8)/(k-1),e*(W/2-.08),H/2),(.7,.24,H-.9),'xXyY')
    if not front:return
    n=max(1,int(L//5.6))
    for i in range(n):
        X=(i-(n-1)/2)*L/n;q=r.random()
        if q<.76:
            w=r.choice([2.9,3.5,4.1]);h=r.choice([2.6,3.1]);Z=4.6;lit=r.random()<.66;Fr=paint(r.choice(['#ece6d8','#2b3a48','#d9483a','#f2b21c']),var=0);A.q(EMW(r) if lit else mat('#1d3242','paint',r=.06,var=0),*[(X+a*w/2,y-.22,Z+b*h/2) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
            for e in(-1,1):A.box(Fr,(X+e*w/2,y-.24,Z),(.28,.36,h+.3),'xXyZz');A.box(Fr,(X,y-.24,Z+e*h/2),(w,.36,.28),'yZz')
            A.box(Fr,(X,y-.26,Z),(.13,.14,h),'xXy')
            if r.random()<.55:
                cc=r.choice(['#e2503c','#2f8f94','#f0b030','#e87aa0'])
                for j in range(7):
                    x0=X-w/2+j*w/7;x1=x0+w/7;M=mat(cc if j%2 else '#f6efe0','fabric',var=0);A.q(M,(x0,y-1.9,Z+h/2+.15),(x1,y-1.9,Z+h/2+.15),(x1,y-.2,Z+h/2+.95),(x0,y-.2,Z+h/2+.95));A.q(M,(x0,y-1.9,Z+h/2-.15),(x1,y-1.9,Z+h/2-.15),(x1,y-1.9,Z+h/2+.15),(x0,y-1.9,Z+h/2+.15))
            if r.random()<.5:
                A.box(St(),(X,y-1.25,.95),(w+1.2,2.1,.18),'xXyZz')
                for z in(1.9,2.6):A.box(Fr,(X,y-2.3,z),(w+1.2,.10,.10),'yZz')
                for j in range(5):A.box(Fr,(X-w/2-.5+j*(w+1.)/4,y-2.3,1.8),(.10,.10,1.7),'xXy')
                for j in range(2):A.cyl(paint(r.choice(['#d96a3c','#3f8f8a']),var=0),(X-1+j*2,y-1.5,1.04),.3,.6,8,.4);A.cyl(mat(r.choice(['#3f8a4a','#5aa352']),'fabric',var=0),(X-1+j*2,y-1.5,1.6),.75,1.1,7,.15)
        else:
            Fr=paint(r.choice(['#2f8f94','#e2503c','#ece6d8']),var=0);A.box(Dk(),(X,y-.2,3.0),(2.9,.24,5.6),'xXyZ');A.box(Fr,(X,y-.34,2.9),(2.4,.16,5.1),'xXyZ')
        if r.random()<.45:
            X2=X+L/n*.42;A.box(paint('#cfd3d2',var=0),(X2,y-.6,6.3),(1.8,.9,1.3));A.q(Dk(),*[(X2+a*.5,y-1.07,6.3+b*.5) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))])
def roof(A,x,y,z,r,lod):
    A.at((x,y,z));k=r.random()
    if k<.35:A.cyl(paint(r.choice(['#c8ccc8','#1f7a86','#d8482f']),var=0),(0,0,.8),1.9,3.8,10 if lod else 18);A.cyl(St(),(0,0,4.6),2.0,1.1,10 if lod else 18,.2);[A.box(Dk(),(a,b,.4),(.2,.2,.9)) for a in(-1.2,1.2) for b in(-1.2,1.2)]
    elif k<.6:A.box(Dk(),(0,0,5),(.18,.18,10),'xXyY');[A.box(Dk(),(0,0,5.5+j*1.2),(2.4-.4*j,.1,.1)) for j in range(4)];A.box(mat('#ff3020','emit',s=20),(0,0,10.1),(.4,.4,.4))
    elif k<.8:A.box(paint('#b8bdc0',var=0),(0,0,1.1),(3.6,2.6,2.2));A.cyl(Dk(),(0,0,2.2),.9,.3,12)
    else:
        for j in range(5):A.cyl(mat(r.choice(['#3f8a4a','#5aa352','#2f6f4a']),'fabric',var=0),(-2+j,r.uniform(-1,1),0),r.uniform(.7,1.2),r.uniform(1.6,3.2),7,.2)
HT=[5,8,12,4,6,16,7,10]
def block(k,lod,o):
    r=random.Random(100+k);A=Acc(o);n=HT[k];Hh=8.12;ring=[(s,-16.3,0) for s in(-10.4,10.4)]
    # perimeter of two containers a side, set back as it climbs
    for lv in range(n):
        z=lv*Hh+.1;back=0 if lv<4 else 4.5 if lv<9 else 8.5
        for sd in range(4):
            for j in(-1,1):
                if lv>2 and r.random()<.10+.02*lv:continue
                L=18.4 if back<2 else 12.2 if back<6 else 9.0;R_=16.3-back;u=j*(L/2+.25)+r.choice([0,0,.6,-.6]);q=-pi/2*0+sd*pi/2;x,y=cos(q)*u-sin(q)*-R_,sin(q)*u+cos(q)*-R_
                lc(A,(x,y,z),q,L,r.choice(CC),r,lod)
                if lv==n-1 or r.random()<.10:roof(A,x,y,z+8.0,r,lod)
        if back>2 and lv in(4,9):A.at((0,0,0));A.box(St(),(0,0,z-.1),(40-2*back+8,40-2*back+8,.3),'xXyYZ')
    A.at((0,0,0));A.box(Dk(),(0,0,n*Hh*.5),(24 if n<9 else 18,24 if n<9 else 18,n*Hh),'xXyYZ')
    if k==2 or k==5: # beacon crown
        z=n*Hh;A.cyl(paint('#d8482f',var=0),(0,0,z),5,8,20,3);A.cyl(mat('#ffcf8a','emit',s=6),(0,0,z+8),3.2,3,20);A.cyl(Dk(),(0,0,z+11),4,1.2,20,.3);A.box(Dk(),(0,0,z+22),(.5,.5,22),'xXyY');A.box(mat('#ff3020','emit',s=24),(0,0,z+33),(1.4,1.4,1.4))
        for j in range(6):A.box(mat(NEON[(j+k)%5],'emit',s=6),(0,0,z+13+j*2.6),(5-.6*j,.25,.25))
    if k==3:
        for a,b,c in((-9,-6,'#e2503c'),(8,7,'#2f8f94'),(9,-8,'#f0b030'),(-7,9,'#e87aa0')):
            A.at((a,b,n*Hh))
            for j in range(12):A.q(mat(c if j%2 else '#f6efe0','fabric',var=0),(7*cos(j*pi/6),7*sin(j*pi/6),2),(7*cos((j+1)*pi/6),7*sin((j+1)*pi/6),2),(0,0,8))
    if k==6:
        for a in(-7,7):
            for b in(-7,7):A.at((a,b,n*Hh));A.cyl(paint('#c8ccc8',var=0),(0,0,0),5.4,9,22);A.cyl(paint('#d8482f',var=0),(0,0,9),5.4,2.4,22,1.);A.cyl(paint('#d8482f',var=0),(0,0,4),5.5,1,22,cap=0)
    A.flush();ox,oy=o
    if not lod:
        S=[('NOODLES 24H',2.2),('SKY BAR',3.2),('HOTEL 9',3.0),('RAMEN',3.6),('CLOUD MARKET',2.0),('TOWER ONE',2.8),('FUEL',4.2),('CINEMA',3.4)]
        for sd in range(4):
            q=sd*pi/2;s,sz=S[(k+sd*3)%8];z=(2+(sd+k)%max(1,min(3,n-2)))*Hh;g=E((ox+20.9*sin(q),oy-20.9*cos(q),z),(0,0,q));neon(s,(0,0,0),sz*.8,NEON[(k+sd)%5],g,st=7)
        if k==4:jet((ox,oy,n*Hh+36),(0,0,.4),.62)
        if k==0:crane((ox+4,oy+4,n*Hh),.7,.75)
        if k==7:horn((ox,oy-9,n*Hh+3),0,2.6);horn((ox,oy+9,n*Hh+3),pi,2.6)
def tile(k,o):
    r=random.Random(k+7);A=Acc(o);P4=[mat(c,'metal',r=.42,var=0) for c in('#6a6f78','#7b7f86','#5c616b','#80786c')]
    for i in range(12):
        for j in range(12):
            x,y=-27.5+i*5,-27.5+j*5
            if k==2 or max(abs(x),abs(y))>18:A.box(P4[(i*3+j*5)%4],(x,y,-.12+r.uniform(-.02,.02)),(4.86,4.86,.24),'xXyYZ')
    A.box(Dk(),(0,0,-.6),(60,60,.6),'Z');A.box(paint('#4a4358',var=0),(0,0,-5),(60,60,8.6),'xXyYz')
    for e in(-1,1):
        for q in(0,1):
            for j in range(8):
                u=-24.5+j*7;p=(u,e*29.95,.02) if q else (e*29.95,u,.02);A.box(paint('#f2b21c',var=0),p,(3.2,.35,.06) if q else (.35,3.2,.06),'Z')
    if k<2:
        for e in(-1,1):
            for q in(0,1):A.box(paint('#a89c90',var=0),(0,e*20.6,.18) if q else (e*20.6,0,.18),(42.4,1.2,.36) if q else (1.2,42.4,.36))
        for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
            x,y=a*21.4,b*21.4;A.box(Dk(),(x,y,4.6),(.26,.26,9.2),'xXyY');A.box(Dk(),(x+a*1.2,y,9.1),(2.8,.3,.2));A.box(mat('#ffe0b0','emit',s=18),(x+a*2.2,y,8.93),(1.1,.5,.16))
        for j in range(7):
            x,y=r.choice([(-21.3,r.uniform(-17,17)),(21.3,r.uniform(-17,17)),(r.uniform(-17,17),-21.3),(r.uniform(-17,17),21.3)]);c=r.random()
            if c<.4:A.cyl(paint('#8a5a40',var=0),(x,y,.3),1.0,1.0,10,1.2);A.cyl(mat('#3f8a4a','fabric',var=0),(x,y,1.2),1.6,3.2,8,.2)
            elif c<.7:A.box(paint(r.choice(CC),var=0),(x,y,1.2),(1.7,1.7,1.7))
            else:A.box(paint('#d8482f',var=0),(x,y,2.),(1.3,1.3,3.4));A.box(mat('#7ae0ff','emit',s=3),(x,y,2.6),(1.36,1.36,1.2),'xXyY')
    A.flush()
HR=11.
def hero():
    M=[mat(c,'metal',r=.42) for c in('#6a6f78','#7b7f86','#5c616b','#80786c')]
    # plates in rings around the hole
    r0=HR+.2;k=0
    while r0<33:
        w=3.3;n=max(8,int(2*pi*(r0+w/2)/4.4))
        for i in range(n):
            a0=2*pi*(i+.02)/n+k*.13;a1=2*pi*(i+.98)/n+k*.13
            if k==0 and R.random()<.12:continue
            dz=R.uniform(-.03,.02);T=-.28;q=[]
            tl=(R.uniform(-.10,-.02) if k==0 else 0)
            v=[];
            for z in(0,T):
                for rr,zz in((r0+.05+ (R.uniform(0,.5) if k==0 else 0),tl),(r0+w-.05,0)):
                    for s in range(4):a=a0+(a1-a0)*s/3;v.append((rr*cos(a),rr*sin(a),z+dz+zz))
            f=[(0+s,1+s,5+s,4+s)[::-1] for s in range(3)]+[(s,s+1,s+9,s+8) for s in range(3)]+[(4+s,4+s+1,12+s+1,12+s)[::-1] for s in range(3)]+[(0,4,12,8),(3,11,15,7)];ob(mesh('pl',v,f,False),M[(i*3+k*5)%4])
            am=(a0+a1)/2
            if r0<30:
                for q1 in range(3):
                    for q2 in range(3):rr=r0+.7+q2*.95;aa=am+(q1-1)*1.1/rr;box((rr*cos(aa),rr*sin(aa),.02+dz),(.30,.08,.05),M[(i+k)%4],.02,(0,0,aa+(.78 if (q1+q2)%2 else -.78)))
        r0+=w;k+=1
    for i in range(-8,9):  # square part
        for j in range(-8,9):
            x,y=i*5,j*5
            if (abs(x)+2.5)**2+(abs(y)+2.5)**2>32.6**2:box((x,y,-.16),(4.86,4.86,.24),M[(i*3+j*5)%4],.05)
    box((0,0,-1.0),(80,80,.1),Dk(),0) if 0 else None
    # painted rings, hazard edge, low lights
    for rr,c in((HR+3.6,'#e9e2d2'),(HR+4.1,'#e9e2d2')):tor((0,0,.02),rr,.09,paint(c))
    for i in range(64):a=i*2*pi/64;box(((HR+.55)*cos(a),(HR+.55)*sin(a),.03),(.9,.86,.05),Yl() if i%2 else Dk(),.01,(0,0,a))
    for i in range(32):a=i*2*pi/32;sph(((HR+1.4)*cos(a),(HR+1.4)*sin(a),.14),(.18,.18,.15),mat('#46d8ff','emit',s=16),sub=2)
    # broken railing, warning signs, posts with chain
    for i in range(20):
        a=i*2*pi/20
        if i in(14,15,4,9,10):continue
        x,y=(HR+2.4)*cos(a),(HR+2.4)*sin(a);cyl((x,y,1.0),.09,.09,2.0,Yl(),n=10,b=0);sph((x,y,2.05),.16,mat('#ff5a3a','emit',s=8),sub=2)
        if i not in(13,3,8):b=(i+1)*2*pi/20;tube([(x,y,1.8),((HR+2.4)*cos((a+b)/2),(HR+2.4)*sin((a+b)/2),1.25),((HR+2.4)*cos(b),(HR+2.4)*sin(b),1.8)],[.05]*3,mat('#c23a2c','fabric'))
    for a,s,c in((-2.3,'THE HOLE','#ffb02e'),(-.75,'NO SWIMMING','#ff4030')):
        g=E(((HR+6)*cos(a),(HR+6)*sin(a),0),(0,0,a+pi/2));[cyl((e*2.0,0,2.4),.12,.12,4.8,Dk(),par=g,n=12) for e in(-1,1)];box((0,0,4.9),(5.4,.35,1.9),Dk(),.12,par=g);text(s,(0,-.24,4.9),.92 if len(s)<9 else .72,mat(c,'emit',s=8),(pi/2,0,0),g,.02)
    # square furniture
    for i in range(8):
        a=i*pi/4+pi/8;x,y=29*cos(a),29*sin(a);cyl((x,y,4.6),.16,.13,9.2,Dk(),n=14);sph((x,y,9.6),(.62,.62,.62),mat('#ffd9a0','emit',s=12),sub=2);tor((x,y,9.2),.4,.10,Yl());cyl((x,y,.4),.7,.5,.8,paint('#d8482f'),n=18)
        a+=pi/8;x,y=30.5*cos(a),30.5*sin(a);g=E((x,y,0),(0,0,a+pi/2));cyl((0,0,.7),1.7,1.9,1.4,paint(CC[i]),par=g,n=26);[plant((R.uniform(-.9,.9),R.uniform(-.9,.9),1.2),g,1.8) for _ in range(3)];[box((e*4.2,0,.9),(3.6,1.1,.2),mat('#8a5a34','wood'),.05,par=g) for e in(-1,1)];[box((e*4.2+q,0,.45),(.2,.9,.9),Dk(),.03,par=g) for e in(-1,1) for q in(-1.4,1.4)]
    for x,y,c in((-34,-20,'#e2503c'),(34,-14,'#2f8f94'),(-33,22,'#f0b030'),(33,25,'#e87aa0')):  # stalls
        g=E((x,y,0),(0,0,pi/2 if x<0 else -pi/2));box((0,0,1.4),(6,2.4,2.8),mat('#8a5a34','wood'),.10,par=g);[cyl((e*2.8,-1.0,3.4),.10,.10,6.4,Dk(),par=g,n=10) for e in(-1,1)]
        for q in range(9):box((-3.2+(q+.5)*6.4/9,-.6,6.3),(6.4/9,3.8,.1),mat(c if q%2 else '#f6efe0','fabric'),.02,(.3,0,0),g)
        for q in range(10):sph((-2.5+q*.55,-.7,3.0),(.26,.26,.26),paint(R.choice(['#e84f3c','#f2b21c','#5aa352'])),par=g,sub=2)
    # the four fronts on the square, full detail
    n=0
    SG=[('CITY HALL',1.6,NEON[2]),('BAKERY',1.6,NEON[0]),('SCHOOL 12',1.5,NEON[1]),('REPAIRS',1.7,NEON[4])]
    for sd in range(4):
        q=[pi,pi/2,0,-pi/2][sd];g0=E((0,0,0),(0,0,q))
        for lv in range(5):
            for j in(-1,1):
                x,y=j*9.45,41.2+(R.choice([0,0,-1.2,.8]) if lv else 0);c,s=cos(q),sin(q);cc=CC[(n*3+sd*2)%10];container((c*x-s*y,s*x+c*y,lv*8.12+.05),q,18.4,cc,n+3+sd*17,sign=SG[sd] if (lv==1 and j==-1) else ([('NOODLES 24H',1.05,NEON[2]),('SKY BAR',1.35,NEON[0]),('HOTEL 9',1.35,NEON[3]),('RAMEN',1.6,NEON[0])][sd] if lv==3 and j==1 else None));n+=1
    # city hall : steps, columns, clock, balcony (north side, +y)
    for q in range(5):box((-9.4,37.0-q*.0+q*.55-1.5,.22+q*.40),(15-q*.8,1.2,.42),mat('#b8a890','stone'),.06)
    box((-9.4,36.4,7.9),(16.6,3.4,.6),mat('#d8a03c','gold'),.12);[cyl((-16+q*4.4,35.6,4.6),.42,.50,6.2,mat('#e9e2d2','stone'),n=20) for q in range(4)]
    cyl((-9.4,36.9,13.4),2.7,2.7,.6,mat('#fff2d0','emit',s=2.6),(pi/2,0,0),n=20);tor((-9.4,36.7,13.4),2.8,.30,mat('#d8a03c','gold'),(pi/2,0,0));box((-9.4,36.45,14.3),(.22,.12,2.0),Dk(),.04);box((-8.8,36.45,13.4),(1.4,.12,.22),Dk(),.04)
    # garlands across the square, high
    for j in range(5):
        a=j*2*pi/5+.3;p0=V((39*cos(a),39*sin(a),17));b=a+2.5;p1=V((39*cos(b),39*sin(b),19));P=[tuple(p0.lerp(p1,u/22)-V((0,0,4*4*(u/22)*(1-u/22)))) for u in range(23)];tube(P,[.05]*23,Dk())
        for u in range(1,22):sph((P[u][0],P[u][1],P[u][2]-.35),(.22,.22,.27),mat(['#ffc25a','#ff5a8c','#46e0dc'][(u+j)%3],'emit',s=11),sub=2)
    # ---- the shaft : layers of older cities, going down
    A=Acc((0,0));r=random.Random(5)
    for lv in range(26):
        z=-1.6-lv*5.6;rad=HR+.2+r.uniform(-.2,.5);nseg=30;c=['#6a4a5a','#7b5a4a','#4a5a7a','#5a4a7a','#7a6a5a'][lv%5]
        for i in range(nseg):
            a0,a1=2*pi*i/nseg,2*pi*(i+1)/nseg;ra=rad+(r.uniform(.2,1.4) if r.random()<.35 else 0);m=paint(c,var=0) if r.random()<.7 else mat('#4d525c','metal',var=0);A.q(m,(ra*cos(a0),ra*sin(a0),z),(ra*cos(a0),ra*sin(a0),z-5.6),(ra*cos(a1),ra*sin(a1),z-5.6),(ra*cos(a1),ra*sin(a1),z))
            if r.random()<.16:am=(a0+a1)/2;A.at(((ra-.1)*cos(am),(ra-.1)*sin(am),z-2.8),am);A.box(EMW(r) if r.random()<.7 else Dk(),(0,0,0),(.2,1.3,1.5));A.at((0,0,0))
        for q in range(48):a0,a1=2*pi*q/48,2*pi*(q+1)/48;h=.35;ri=HR-.25;A.q(Dk(),(ri*cos(a0),ri*sin(a0),z+h),(ri*cos(a0),ri*sin(a0),z-h),(ri*cos(a1),ri*sin(a1),z-h),(ri*cos(a1),ri*sin(a1),z+h));A.q(Dk(),(ri*cos(a0),ri*sin(a0),z+h),(ri*cos(a1),ri*sin(a1),z+h),((ri+2)*cos(a1),(ri+2)*sin(a1),z+h),((ri+2)*cos(a0),(ri+2)*sin(a0),z+h))
        if lv%2==0:
            gl=mat(['#46d8ff','#2fe6e0','#8a5cff','#c04aff','#ff4ab0'][min(4,lv//5)],'emit',s=9)
            for q in range(48):a0,a1=2*pi*q/48,2*pi*(q+1)/48;ri=HR-.32;A.q(gl,(ri*cos(a0),ri*sin(a0),z+.10),(ri*cos(a0),ri*sin(a0),z-.10),(ri*cos(a1),ri*sin(a1),z-.10),(ri*cos(a1),ri*sin(a1),z+.10))
        for q in range(3):
            a=r.uniform(0,2*pi);A.at(((HR-.2)*cos(a),(HR-.2)*sin(a),z-2.8),a);A.box(mat(r.choice(['#a8683c','#7a3a30','#3a5a6a']),'metal',var=0),(0,0,0),(.5,.5,5.6));A.at((0,0,0))
    A.flush()
    # ---- the bottom : a cavern full of everything that was thrown in
    X=-400;v=[];f=[];nn=48;mm=14
    for j in range(mm+1):
        for i in range(nn):
            a=2*pi*i/nn;e=j/mm*pi*.5;rr=42*cos(e)**.55*(1+.10*sin(a*5+j)+.06*sin(a*11));z=34*sin(e)+1.6*sin(a*7+j*1.3)
            if j==mm:rr=HR
            v.append((X+max(rr,HR)*cos(a),max(rr,HR)*sin(a),z))
    f=[(j*nn+i,(j+1)*nn+i,(j+1)*nn+(i+1)%nn,j*nn+(i+1)%nn) for j in range(mm) for i in range(nn)];ob(mesh('cv',v,f,False),mat('#4a3a5a','stone'))
    N=40;v=[(X-42+84*i/N,-42+84*j/N,.9*noise.noise(V((i*.35,j*.35,0)))+(.0)) for i in range(N+1) for j in range(N+1)];ob(mesh('fl',v,[(i*(N+1)+j,(i+1)*(N+1)+j,(i+1)*(N+1)+j+1,i*(N+1)+j+1) for i in range(N) for j in range(N)]),mat('#5a4a60','stone'))
    for i in range(150):
        a=R.uniform(0,2*pi);d=R.uniform(20,38);h=(d-18)*.42*R.random();s=R.uniform(1,3.6);box((X+d*cos(a),d*sin(a),h+s*.3),(s*R.uniform(.6,1.6),s*R.uniform(.6,1.4),s*R.uniform(.4,1.2)),paint(R.choice(CC)) if R.random()<.7 else St(),.10,(R.uniform(-.7,.7),R.uniform(-.7,.7),R.uniform(0,3)))
    for i in range(7):a=i*.9+.3;d=33;container((X+d*cos(a),d*sin(a),-1),a+pi/2+R.uniform(-.4,.4),12.2,CC[i],i+80)
    for i in range(22):a=R.uniform(0,6.28);d=R.uniform(15,34);sph((X+d*cos(a),d*sin(a),1.0+(d-15)*.12),(.3,.3,.4),mat(R.choice(['#ffb45a','#46d8ff','#c04aff']),'emit',s=16),sub=2)
    sph((X,0,60),(HR*.8,HR*.8,1),mat('#9fe8ff','emit',s=14))
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    world(elev=38,rot=-60,strength=.30,sune=.5,ang=3,sunc='#9ab8ff',top='#141c66',mid='#4a2f9a',low='#a04a9a')
def build():
    reset();sky.R.seed(11);hero()
    for k in range(8):block(k,0,ORG[f'b{k}']);block(k,1,ORG[f'l{k}'])
    for k in range(3):tile(k,ORG[f't{k}'])
    for y0 in(0,400):box((1210,y0,-.4),(560,70,.6),mat('#6a6f78','metal'),0) if 0 else None
    world(elev=30,rot=-118,strength=1.0,sune=4.6,ang=1.6,sunc='#ffc79a',top='#3a3fa8',mid='#e07a9a',low='#ffc078')
if __name__=='__main__':
    go(build,sys.argv[2],night,int(sys.argv[1]))
