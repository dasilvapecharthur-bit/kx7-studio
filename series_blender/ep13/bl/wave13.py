# "Four Knocks" : a town under a giant wave that froze a long time ago. terraces of houses inside the curl, houses hung from the ice, black pines at the mouth
import sys,random
_t=open('/home/claude/bl/stump9.py').read();_t=_t[:_t.index("def floor_():")]
_t=_t.replace("'emit':8}","'emit':8,'ice':120}").replace("'leather','emit')\")","'leather','emit','ice')\")")
exec(_t);exec(open('/home/claude/bl/stump9.py').read()[lambda s:slice(s.index("def fir("),s.index("def stall("))](open('/home/claude/bl/stump9.py').read()) if 0 else '')
_f=open('/home/claude/bl/stump9.py').read();exec(_f[_f.index("def fir("):_f.index("def lampp(")])
LIM.update(dict(r=.42,b=1.0,n=1.9,m=2.6,w=5.,h=.62,i=2.3,l=3.2,g=2.4))
RIGX=1000
def chunk(P):
    x,y,z=P[:,0].mean(),P[:,1].mean(),P[:,2].mean()
    if x>RIGX-30:return 'h%d'%int((x-RIGX+30)//60)
    if x>350:return 'ra'
    if NM:return NM[-1]
    r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8
    return ('n%d'%(a//2) if r<58 else 'm%d'%a) if z<14 else 'l%d'%a
NM=[]
ICE=lambda c='#a8ccd8':mat(c,'ice',var=0)
S1=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)))
nz_=lambda a,b,c=0.:noise.noise(V((a,b,c)))
def da(a,g):return abs(math.atan2(sin(a-g),cos(a-g)))
# ---- the wave : profile (radius, height), azimuth 0 = the back of the town (+y)
PF=[(63,-2.5),(70,1.5),(80,8),(89,18),(96,32),(101,50),(102,70),(98,90),(88,107),(73,118),(56,123),(40,121),(27,114),(17,104),(11,93)]
AM=2.02
def cat(P,t):
    n=len(P)-1;i=min(n-1,int(t*n));f=t*n-i;p=lambda k:P[max(0,min(n,k))];a,b,c,d=p(i-1),p(i),p(i+1),p(i+2);return tuple(.5*((2*b[k])+(-a[k]+c[k])*f+(2*a[k]-5*b[k]+4*c[k]-d[k])*f*f+(-a[k]+3*b[k]-3*c[k]+d[k])*f**3) for k in(0,1))
def KA(a):k=max(0,1-(abs(a)/AM)**3.2);return .16+.84*k**.8
def wv(a,t,o=0.):
    r,z=cat(PF,t);k=KA(a);r2,z2=cat(PF,min(1,t+.01));r1,z1=cat(PF,max(0,t-.01));nx,nz2=(z2-z1),-(r2-r1);l=math.hypot(nx,nz2) or 1;nx/=l;nz2/=l  # outward normal of the curl
    j=2.4*nz_(cos(a)*3.2,sin(a)*3.2,t*3)+1.1*abs(nz_(a*7,t*5,2))+.55*sin(t*46+3*nz_(a*2,t*4,7)+a*3)*(t>.05)+1.3*max(0,sin(a*21+2*sin(t*4+a*2)))**3*(t>.12)
    j=j*min(1,t*9)-o;r=63+(r-63)*k+nx*j*-1*1.0;z=z*k+nz2*j*-1;b=a+.10*sin(t*2.6)*0+.0;return(r*sin(b),r*cos(b),z)
def RW(z,a=0): # inner radius of the wall at a height
    k=KA(a);b=None
    for i in range(141):
        t=.02+i/140*.6;r,zz=cat(PF,t)
        if zz*k>=z:return 63+(r-63)*k
    return 63+39*k
def wave():
    N,J=300,96;I_=ICE();NM.append('i')
    for s in range(6):
        NM[-1]='i%d'%s;a0=-AM+2*AM*s/6;n=N//6;v=[wv(a0+2*AM/6*i/n,j/J) for j in range(J+1) for i in range(n+1)];ob(mesh('wv',v,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1)[::-1] for j in range(J) for i in range(n)]),I_)
        # back of the wave, coarse
        th=lambda t:46*(1-t)**1.4+3.0;m=14;j2=30;v=[wv(a0+2*AM/6*i/m,j/j2,th(j/j2)) for j in range(j2+1) for i in range(m+1)];ob(mesh('wb',v,[(j*(m+1)+i,j*(m+1)+i+1,(j+1)*(m+1)+i+1,(j+1)*(m+1)+i)[::-1] for j in range(j2) for i in range(m)]),I_)
        v=[wv(a0+2*AM/6*i/n,1.) for i in range(n+1)]+[wv(a0+2*AM/6*i/n,1.,th(1.)) for i in range(n+1)];ob(mesh('wl',v,[(i,i+1,n+2+i,n+1+i) for i in range(n)]),I_)
        # claws of foam : curved horns of ice, in families
        r=random.Random(40+s)
        for q in range(13):
            a=a0+2*AM/6*(q+r.uniform(.1,.9))/13;k=KA(a);L=r.uniform(6,19)*k;t0=r.uniform(.93,1.0);p=V(wv(a,t0));inw=V((-sin(a),-cos(a),0));sd=V((cos(a),-sin(a),0));P=[];cu=r.uniform(.5,1.2);tw=r.uniform(-.4,.4)
            for i in range(7):u=i/6;P.append(p+inw*L*(.55*u-.25*u*u*cu*2)+V((0,0,-1))*L*(.15*u+.85*u*u)+sd*L*tw*u*u)
            R0=L*.17+.35
            def horn(P,R0,m=8):
                v=[];M=len(P)
                for i,c in enumerate(P):
                    d=(P[min(M-1,i+1)]-P[max(0,i-1)]).normalized();x_=d.cross(V((0,0,1.01))).normalized();y_=d.cross(x_);R_=R0*(1-i/(M-1))**.75+.03;v+=[tuple(c+x_*R_*cos(2*pi*b/m)+y_*R_*sin(2*pi*b/m)) for b in range(m)]
                ob(mesh('cl_',v,[(i*m+b,i*m+(b+1)%m,(i+1)*m+(b+1)%m,(i+1)*m+b) for i in range(M-1) for b in range(m)]),I_)
            horn(P,R0)
            for e in range(r.randint(1,3)):i=r.randint(1,4);b0=P[i];l=L*r.uniform(.22,.45);dd=(sd*r.choice([-1,1])*.8+inw*.5+V((0,0,-.9)));horn([b0+dd*l*u*(1-.2*u)+V((0,0,-l*.5*u*u)) for u in(0,.25,.5,.75,1.)],R0*.55,6)
        for q in range(26): # icicles under the curl
            a=a0+2*AM/6*r.random();t=r.uniform(.70,.95);p=wv(a,t);l=r.uniform(2,9)*KA(a);A=ICA;A.at((0,0,0));A.cyl(I_,(p[0],p[1],p[2]-l+.5),.03,l,6,l*.09+.1,0)
    NM.pop()
# ---- a house with a face : door for a mouth, two windows for eyes, brows of slate
PAL=[('#a04030','#f0e0c4','#2f3a48'),('#c88a30','#5a3222','#3a2a30'),('#3a5a86','#e8dcc4','#2c2a3c'),('#5a7a4a','#f0e4c8','#4a2e28'),('#8a4a72','#f0dcd0','#2e2c40'),('#2f7a7a','#f4e4c0','#4a2a26'),('#c86a48','#f4ead8','#33343e'),('#7a5a9a','#f0e0d8','#2e2a3a'),('#d8b080','#6a3428','#38465a'),('#6a3a34','#d8b888','#2a3440')]
def warp(A0,A1,p0,rz,f): # moves what was just drawn in A1 ; local coordinates
    iM=(Matrix.Translation(p0)@Matrix.Rotation(rz,4,'Z')).inverted();M=iM.inverted()
    for m,(v,fc) in A1.d.items():
        if m not in A0.d:A0.d[m]=([],[])
        V0,F0=A0.d[m];n=len(V0);V0.extend(tuple(M@V(f(*(iM@V(q))))) for q in v);F0.extend(tuple(n+i for i in q) for q in fc)
def house(A_,p,rz,w,d,h,pal,r,lod=0,rig=0,lit=.8,seed=0):
    A=Acc((0,0));A.at(p,rz);wl,tr,rf=pal;C=PT(wl);T=WD(tr) if lod<2 else WD(tr);DK_=WD('#2e1d18');S=SNW();yf=-d/2;ez=h*.60;ew=w*.215;eh=ew*1.28;ex=w*.225;dw,dh=min(3.5,w*.33),min(6.4,h*.50)
    st=SN('#6a6670');A.box(st,(0,0,.35),(w+.5,d+.5,1.5 if not rig else 1.1),'xXyYZ'+('z' if rig else ''));A.box(C,(0,0,.9+(h-.9)/2),(w,d,h-.9),'xXyY')
    if rig:A.box(WD('#3a2620'),(0,0,.0),(w-.4,d-.4,.3),'z')
    if lod<2:
        for q in(-1,1):
            for u in(-1,1):
                if lod<1 or u<0:
                    n=int(h/1.25)
                    for i in range(n):k=(i%2);A.box(T if lod<1 else T,(q*(w/2-(.55 if k else .38)+.10),u*(d/2-(.38 if k else .55)+.10),1.1+i*(h-1.0)/n+.5),((1.1 if k else .76),(.76 if k else 1.1),(h-1.0)/n-.12),'xXyYZz' if lod<1 else 'xXyY')
        A.box(T,(0,yf-.05,h-.25),(w+.4,.5,.55),'yZzxX');A.box(T,(0,yf-.04,ez-1.1),(w*.98,.22,.26),'yZz') if lod<1 else None
    if lod<1: # a few bare bricks in the plaster
        for i in range(16):
            x=r.uniform(-w*.42,w*.42);z=r.uniform(1.6,h-1)
            if abs(x)<dw*.5+.9 and z<dh+2 or abs(abs(x)-ex)<ew*.5+.9 and abs(z-ez-eh*.4)<eh*.6+.6:continue
            [A.box(SN(['#8a5a4a','#7a4c40','#9a6a56'][(i+b)%3]),(x+(b%2)*.62-.3+.3*(b//2%2),yf-.01,z+(b//2)*.34),(.56,.14,.28),'yZxXz') for b in range(r.randint(2,5))]
        for q in(-1,1):
            for i in range(9):x=q*w/2;y=r.uniform(-d*.4,d*.4);z=r.uniform(1.6,h-1);[A.box(SN(['#8a5a4a','#7a4c40','#9a6a56'][(i+b)%3]),(x+q*.01,y+(b%2)*.62,z+(b//2)*.34),(.14,.56,.28),'xXyYZz') for b in range(3)]
    # mouth
    M_=mat('#150a0a','paint',r=.5,var=0);arcQ(A,M_,0,yf-.06,.9,dw,dh);arcF(A,T,0,yf-.14,.9,dw,dh,.46 if lod<2 else .36,.46,9 if lod<1 else 5)
    if not rig:
        dc=WD(r.choice(['#c8402c','#2f6a8a','#e0a030','#3a7a4a','#7a3a6a','#d8d0b8']));arcQ(A,dc,0,yf-.16,.95,dw-.1,dh-.1)
        if lod<1:[A.box(DK_,(q*dw*.25,yf-.2,.9+dh*.42),(.06,.06,dh*.78),'y') for q in(-1,0,1)];tor_=GD();A.cyl(tor_,(0,yf-.32,.9+dh*.62),.34,.10,12)
    if lod<2:
        [A.box(st,(0,yf-.75-k*.75,.55-k*.32),(dw+1.6+k*.5,.8,.42),'xXyZ') for k in range(2)];A.box(S,(-dw*.62-.2,yf-.8,.86),(.7,.9,.22),'xXyZ')
        X=dw/2+1.25;A.box(DK_,(X,yf-.55,dh+.4),(.14,1.1,.14));NOL or LAN.append(None)
        if not rig or 1:
            q=A.M@V((X,yf-1.05,dh+.25));LAN.append([round(v,3) for v in q]+[int(r.random()*3),1.05]) if not rig else None
            if not rig and lod<1:q=A.M@V((X,yf-2.0,dh-.6));lightp(tuple(q),330)
    # eyes
    for q in(-1,1):
        x=q*ex;g=mat('#0a0a12','paint',r=.4,var=0) if rig else (EM(r.choice(LITC),r.choice([2.0,2.8,3.6])) if (HL:=r.random())<lit else GL_())
        arcQ(A,g,x,yf-.05,ez-eh*.40,ew,eh,9 if lod<1 else 5);arcF(A,T,x,yf-.12,ez-eh*.40,ew,eh,.34 if lod<2 else .3,.40,9 if lod<1 else 5);A.box(T,(x,yf-.34,ez-eh*.40-.16),(ew+1.1,.8,.32),'xXyZz')
        if lod<2:A.box(S,(x,yf-.40,ez-eh*.40+.06),(ew+.9,.62,.20),'xXyZ')
        if lod<1 and not rig:A.box(T,(x,yf-.08,ez+eh*.08),(.12,.14,eh*.96),'xXy');A.box(T,(x,yf-.08,ez+eh*.05),(ew,.14,.12),'yZz')
        if lod<2: # brow : a small slate roof, tilted
            tl=(.10+.22*((seed*7)%5)/4)*q*(-1 if seed%3 else 1) if not rig else 0
            if not rig:c_,s_=cos(tl),sin(tl);hw=ew*.80;R_=WD(rf);z0=ez+eh*.60+.75;pt=lambda u,y,z:(x+u*c_-z*s_*.0,y,z0+u*s_+z);Q(A,R_,(0,-1,1),pt(-hw,yf-1.05,-.22),pt(hw,yf-1.05,-.22),pt(hw,yf,.36),pt(-hw,yf,.36));Q(A,R_,(0,-1,0),pt(-hw,yf-1.05,-.42),pt(hw,yf-1.05,-.42),pt(hw,yf-1.05,-.22),pt(-hw,yf-1.05,-.22));Q(A,S,(0,-1,1),pt(-hw*.95,yf-.98,.0),pt(hw*.95,yf-.98,.0),pt(hw*.95,yf,.58),pt(-hw*.95,yf,.58));Q(A,S,(0,-1,0),pt(-hw*.95,yf-.98,-.2),pt(hw*.95,yf-.98,-.2),pt(hw*.95,yf-.98,.0),pt(-hw*.95,yf-.98,.0))
    if lod<2 and not rig or rig: # windows on the sides
        for q in(-1,1):
            for u in((-.22,.24) if d>8 else (0,)):
                X=q*(w/2+.05);y=u*d;z=ez-.8;on=r.random()<.6;Q(A,EM(r.choice(LITC),2.2) if on else GL_(),(q,0,0),(X,y-.8,z),(X,y+.8,z),(X,y+.8,z+2.4),(X,y-.8,z+2.4));[A.box(T,(q*(w/2+.1),y+e*.92,z+1.2),(.3,.26,2.9),'xXyY') for e in(-1,1)];[A.box(T,(q*(w/2+.1),y,z+e),(.34,2.1,.26),'xXZz') for e in(-.1,2.5)]
    if rig: # the back of a moving house : small windows, a crooked beam, a barrel
        yb=d/2+.05
        for x,z,ww,hh in((-w*.24,h*.52,1.7,2.3),(w*.22,h*.60,1.5,2.0),(0,h*.16,1.6,1.5)):arcQ(A,EM('#ffb45a',2.4) if z>h*.3 else mat('#150a0a','paint',r=.5,var=0),x,yb,z,ww,hh,7,(0,1,0));arcF(A,T,x,yb+.05,z,ww,hh,.3,.36,7);A.box(S,(x,yb+.3,z-.12),(ww+.7,.6,.22));A.box(T,(x,yb+.06,z+hh*.5),(.12,.12,hh),'xXY')
        A.box(T,(0,yb,h*.44),(w*.98,.2,.34),'YZz');A.box(T,(0,yb,h-.25),(w+.4,.5,.55),'YZzxX');[A.box(SN(['#8a5a4a','#7a4c40','#9a6a56'][(i+b)%3]),(x_+(b%2)*.62,yb-.03,z_+(b//2)*.34),(.56,.14,.28),'YZxXz') for i,(x_,z_) in enumerate(((-3.6,3.0),(2.6,4.4),(-1.2,h*.85),(3.4,h*.32))) for b in range(5)]
    # roof : a pointed hat with a hollow back
    rh=w*r.uniform(.78,1.05) if not rig else w*.92;ov=1.25;y1,y2=yf-1.5,d/2+.9;R_=WD(rf);HP=[(w/2+ov,-.75),(w*.40,rh*.13),(w*.255,rh*.36),(w*.12,rh*.68),(0,rh)] if lod<2 else [(w/2+ov,-.75),(w*.22,rh*.40),(0,rh)]
    Q(A,C,(0,-1,0),(-w/2,yf,h),(w/2,yf,h),(w*.255,yf,h+rh*.36),(0,yf,h+rh),(-w*.255,yf,h+rh*.36));Q(A,C,(0,1,0),(-w/2,-yf,h),(w/2,-yf,h),(w*.255,-yf,h+rh*.36),(0,-yf,h+rh),(-w*.255,-yf,h+rh*.36))
    ts=.55
    for q in(-1,1):
        for (xa,za),(xb,zb) in zip(HP,HP[1:]):
            o=(q*(zb-za),0,(xa-xb));Q(A,R_,o,(q*xa,y1,h+za),(q*xa,y2,h+za),(q*xb,y2,h+zb),(q*xb,y1,h+zb));Q(A,R_,(-q*(zb-za),0,-(xa-xb)),(q*xa,y1,h+za-.3),(q*xa,y2,h+za-.3),(q*xb,y2,h+zb-.3),(q*xb,y1,h+zb-.3));Q(A,T if lod<2 else R_,(0,-1,0),(q*xa,y1-.03,h+za-.42),(q*xb,y1-.03,h+zb-.5),(q*xb,y1-.03,h+zb+.08),(q*xa,y1-.03,h+za+.08))
            # snow blanket, wavy lower edge on the first strip
            n=max(2,int((y2-y1)/(1.1 if lod<1 else 2.6)));f0=(xa,za)==HP[0]
            for i in range(n):
                a,b=y1-.1+(y2-y1+.2)*i/n,y1-.1+(y2-y1+.2)*(i+1)/n;e=[(.05+.22*abs(sin(k*1.9+seed)) if f0 else 0) for k in(i,i+1)];pt=lambda e_,y:(q*(xa+(xb-xa)*e_),y,h+za+(zb-za)*e_+ts);Q(A,S,o,pt(e[0],a),pt(e[1],b),(q*xb,b,h+zb+ts),(q*xb,a,h+zb+ts))
                if f0:
                    P0,P1=pt(e[0],a),pt(e[1],b);dn=lambda P_:(P_[0],P_[1],P_[2]-ts+.02);Q(A,S,(q,0,-.2),P0,P1,dn(P1),dn(P0))
                    if lod<1 and r.random()<.8 and not NOI:k=r.uniform(.5,1.7);A.cyl(ICE(),(q*xa,(a+b)/2,h+za-.2-k),.015,k,5,.13,0)
            Q(A,S,(0,-1,0),(q*xa*.985,y1-.11,h+za+.06),(q*xb,y1-.11,h+zb+.06),(q*xb,y1-.11,h+zb+ts),(q*xa*.985,y1-.11,h+za+ts))
        if lod<1 and (rig or 1):
            for j in range(9):u=(j+.5)/9;k=min(len(HP)-2,int(u*(len(HP)-1)));f=u*(len(HP)-1)-k;xa,za=HP[k];xb,zb=HP[k+1];A.box(R_,(q*(xa+(xb-xa)*f),y1-.02,h+za+(zb-za)*f-.05),(.16,.2,.5),'yxX') if 0 else None
    if lod<2:arcQ(A,(EM(r.choice(LITC),2.) if r.random()<.5 else GL_()) if not rig else GL_(),0,yf-.04,h+rh*.24,w*.13,w*.17,7);arcF(A,T,0,yf-.1,h+rh*.24,w*.13,w*.17,.26,.3,7)
    cx=w*.26;zc=h+rh*.30;A.box(SN('#7a5a50'),(cx,d*.12,zc+2.2),(1.7,1.7,5.4),'xXyY');A.box(SN('#5a4640'),(cx,d*.12,zc+4.9),(2.2,2.2,.5));A.box(S,(cx,d*.12,zc+5.3),(2.0,2.0,.4),'xXyYZ');A.box(SN('#5a4640'),(cx-.35,d*.12,zc+5.8),(.6,.6,.9),'xXyYZ') if lod<1 else None
    B=.035+.05*((seed*13)%7)/6;le=(((seed*5)%7)/6-.5)*.12*(0 if rig else 1);warp(A_,A,p,rz,lambda x,y,z:(x*(1+B*min(1.3,max(0,z)/h)+.045*sin(min(1,max(0,z)/h)*pi))+le*max(0,z),y*(1+.6*B*min(1.2,max(0,z)/h)),z+.012*x*sin(seed*2.1)*max(0,z)*.4*(0 if rig else 1)))
    return rh
NOL=1;NOI=0
def gz(x,y): # snow outside
    r=math.hypot(x,y)
    if y>-58:return 0. if r<60 else -.3
    k=S1((-y-60)/60);return k*(6.5*nz_(x*.016,y*.016)+2.2*nz_(x*.05,y*.05,4)+2.2)*(1-.75*math.exp(-(x/9)**2))+.25*nz_(x*.3,y*.3)*k
def ground():
    N=200;S=SNW();Rs=[0]+[1.5*i for i in range(1,46)];NM.append('g0');f=lambda q,k:(q*cos(2*pi*k/N),q*sin(2*pi*k/N),.10*nz_(q*cos(2*pi*k/N)*.4,q*sin(2*pi*k/N)*.4)+.05*nz_(q*cos(2*pi*k/N)*1.3,q*sin(2*pi*k/N)*1.3,3));v=[(0,0,0)]+[f(q,k) for q in Rs[1:] for k in range(N)];ob(mesh('gr',v,[(0,1+k,1+(k+1)%N) for k in range(N)]+[(1+(j-1)*N+k,1+j*N+k,1+j*N+(k+1)%N,1+(j-1)*N+(k+1)%N) for j in range(1,len(Rs)-1) for k in range(N)]),S)
    NM[-1]='g1';X=[-330+6.6*i for i in range(101)];Y=[-56-(i/70)**1.35*330 for i in range(71)];ob(mesh('gf',[(x,y,gz(x,y)-.02 if math.hypot(x,y)>64 else -.6) for y in Y for x in X],[(j*101+i,(j+1)*101+i,(j+1)*101+i+1,j*101+i+1) for j in range(70) for i in range(100)]),S);NM.pop()
def pine(x,y,s,r,lod=0): # black pine, bare trunk, heavy flat boughs
    z=gz(x,y);A=PNA[int(x>0)+2*int(y<-130)];A.at((x,y,z-.6),r.uniform(0,6));H=34*s;A.cyl(BK('#241a1c'),(0,0,0),1.15*s,H,9,.12*s,0);n=9 if lod<1 else 6
    for i in range(n):
        u=i/(n-1);z1=H*(.26+.70*u);R1=(8.6*(1-u)**.85+.7)*s;m=9 if lod<1 else 7;h=4.6*s*(1-.5*u);G=FB(['#14262a','#182e30','#101e24'][i%3])
        for k in range(m):
            a=2*pi*k/m+i*.7;b=a+2*pi/m*.92;l=R1*r.uniform(.75,1.12);tip=(l*cos((a+b)/2),l*sin((a+b)/2),z1-h*.42);A.q(G,(.3*cos(a),.3*sin(a),z1+h*.35),(l*.62*cos(a-.1),l*.62*sin(a-.1),z1-h*.10),tip);A.q(G,(.3*cos(a),.3*sin(a),z1+h*.35),tip,(l*.62*cos(b+.1),l*.62*sin(b+.1),z1-h*.10))
            if k%2==0 or lod<1:A.q(SNW(),(.3*cos(a),.3*sin(a),z1+h*.42),(l*.56*cos(a),l*.56*sin(a),z1+h*.02),(tip[0]*.86,tip[1]*.86,z1-h*.26));A.q(SNW(),(.3*cos(a),.3*sin(a),z1+h*.42),(tip[0]*.86,tip[1]*.86,z1-h*.26),(l*.56*cos(b),l*.56*sin(b),z1+h*.02))
def lampp(x,y,z,a,s=1.):
    A=acc(x,y).at((x,y,z),a);M_=WD('#2a2430');A.cyl(M_,(0,0,0),.5*s,.6*s,8,.3*s);A.box(M_,(0,0,4.2*s),(.32*s,.32*s,8.2*s),'xXyYZ');A.box(M_,(0,-.9*s,8.1*s),(.22*s,2.2*s,.22*s));A.box(SNW(),(0,-.9*s,8.28*s),(.36*s,2.3*s,.16*s));p=A.M@V((0,-1.75*s,7.75*s));LAN.append([round(v,3) for v in p]+[0,1.5*s]);p=A.M@V((0,-1.75*s,5.6*s));lightp(tuple(p),760)
def terrace(z,a0,a1,r,lod,n,nm,skip=()):
    S=SNW();W_=[WD('#4a3228'),WD('#5a3e30'),WD('#3e2a24')];m=int((a1-a0)*RW(z)/3.2)
    for k in range(m):
        a=a0+(a1-a0)*(k+.5)/m;R0=RW(z,a);
        if KA(a)*100<z+12:continue
        rr=R0-6.5;A=TER[nm];A.at((rr*sin(a),rr*cos(a),z),-a);L=(a1-a0)*rr/m+.25;A.box(W_[k%3],(0,.4,-.3),(L,14.5,.6),'yYZzxX');A.box(S,(0,2.4,.12),(L,9.5,.28),'yZ');A.box(DK(),(0,-6.6,-.75),(L,.5,.8),'yzZ')
        if k%2==0:A.box(DK(),(0,-6.4,1.5),(.22,.22,3.),'xXyY');P=[(-.3,-6.0,-.6),(.3,-6.0,-.6),(.3,6.4,-9.6),(-.3,6.4,-9.6)];Q(A,DK(),(0,-1,-1),*P);Q(A,DK(),(1,0,0),(.3,-6,-.6),(.3,-5,-.6),(.3,6.4,-8.8),(.3,6.4,-9.6));Q(A,DK(),(-1,0,0),(-.3,-6,-.6),(-.3,-5,-.6),(-.3,6.4,-8.8),(-.3,6.4,-9.6))
        A.box(DK(),(0,-6.4,2.9),(L,.16,.18));A.box(S,(0,-6.4,3.05),(L,.24,.14),'yZ');A.box(DK(),(0,-6.4,1.7),(L,.12,.14))
    for i in range(n):
        a=a0+(a1-a0)*(i+.5)/n+r.uniform(-.015,.015);R0=RW(z,a)
        if KA(a)*100<z+16 or i in skip:continue
        rr=R0-6.0;w=r.uniform(7.6,9.8);sd=r.randint(1,99);house(TER[nm],(rr*sin(a),rr*cos(a),z),-a+r.uniform(-.06,.06),w,7.6,r.uniform(8.5,12.5),PAL[sd%10],r,lod,0,.82,sd)
        if i%3==1:lightp(((rr-7.5)*sin(a),(rr-7.5)*cos(a),z+5),1500,'#ffa858',.8)
        if i%2:q=(rr-6.3);b=a+.055;LAN.append([round(q*sin(b),2),round(q*cos(b),2),z+3.6,i%3,1.3])
def lines():
    r=random.Random(8);E=[(-1.35,22),(-1.0,40),(-.72,22),(-.42,58),(-.15,40),(.18,22),(.42,58),(.7,40),(.98,22),(1.3,22)]
    pr=[(0,8),(1,7),(2,9),(3,6),(4,8),(5,1),(6,2),(3,9),(7,0)]
    for k,(i,j) in enumerate(pr):
        (a,z0),(b,z1)=E[i],E[j];ra,rb=RW(z0,a)-13,RW(z1,b)-13;p0=V((ra*sin(a),ra*cos(a),z0+7));p1=V((rb*sin(b),rb*cos(b),z1+7));L=(p1-p0).length;n=int(L/4.2);sag=min(13,L*.10);pt=lambda t:p0.lerp(p1,t)-V((0,0,sag*4*t*(1-t)))
        for u in range(n):
            q0,q1=pt(u/n),pt((u+1)/n);A=TER['l9'];A.at((0,0,0));
            if abs(q0.x)<30 and q0.z<42 and q0.y<64:continue
            for d in((0,0,.06),(.05,.05,0)):d=V(d);A.q(DK(),tuple(q0-d),tuple(q1-d),tuple(q1+d),tuple(q0+d));A.q(DK(),tuple(q0+d),tuple(q1+d),tuple(q1-d),tuple(q0-d))
            if u:LAN.append([round(v_,2) for v_ in q0]+[(u+k)%4,round(1.15+.45*((u*7+k)%3),2)])
            if u%7==3:lightp(tuple(q0-V((0,0,2.2))),1500,'#ffa858',.6)
def hang(): # houses hung under the curl like lamps
    r=random.Random(19)
    for i,(a,t,l,w) in enumerate([(-.85,.66,20,8.5),(-.52,.74,27,9),(-.2,.67,17,8),(.12,.78,30,9.5),(.42,.68,22,8.5),(.74,.75,17,8),(1.05,.66,20,8.5),(-1.15,.72,14,8),(.28,.86,14,7.5),(-.36,.88,13,7.5)]):
        x,y,z=wv(a,t);zz=z-l-w*2;A=TER['l8'];rz=math.atan2(x,-y+0)+r.uniform(-.3,.3) if 0 else -a+r.uniform(-.4,.4);sd=r.randint(1,99);h=w*1.1;NOL_=0;rh=house(A,(x,y,zz),rz,w,w*.85,h,PAL[sd%10],r,1,0,1.,sd);A.at((x,y,zz),rz);A.cyl(WD('#3a2620'),(0,0,-3.2),.4,3.4,8,w*.5);A.cyl(GD(),(0,0,-4.0),.35,.9,8,.2)
        for e in(-1,1):
            for u in(-1,1):p=V((x+e*w*.4*cos(rz),y+e*w*.4*sin(rz),zz+h+1));q=V((x,y,z+1));[A.at((0,0,0)).q(MT('#3a3a44'),tuple(p-d),tuple(q-d),tuple(q+d),tuple(p+d)) for d in(V((.10,0,0)),V((0,.10,0)),V((-.10,0,0)),V((0,-.10,0)))]
        lightp((x-10*sin(a)*0,y-6,zz+4),900,'#ffb060',.8);LAN.append([round(x,2),round(y,2),round(zz-3.6,2),0,2.4])
# ---- what the engine moves : a house in pieces, each far from the others
def rigs():
    global NOI
    r=random.Random(5);X=lambda i:(RIGX+60*i,0,0);NOI=1
    def new():A=Acc((0,0));RG_.append(A);return A
    A=new();house(A,X(0),0,12.4,10.6,13.4,('#a5402f','#f2e2c6','#27323f'),r,0,1,0,3)
    A=new();house(A,X(1),0,10.4,9.6,16.0,('#cf9230','#5a3020','#3a2a30'),r,0,1,0,5)
    A=new();house(A,X(2),0,14.0,10.6,11.4,('#3f5f8e','#eadcc2','#2c2a3c'),r,0,1,0,2)
    # thigh, shin, foot : beams, bricks and iron, joint at the origin, going down
    W1,W2=WD('#6a4530'),WD('#54362a')
    A=new().at(X(3));[A.box([W1,W2][(i+j)%2],((i-.5)*1.0,(j-.5)*1.0,-2.6),(.96,.96,5.6)) for i in(0,1) for j in(0,1)];[A.box(MT('#3a3a44'),(0,0,z),(2.25,2.25,.42)) for z in(-.9,-4.2)];A.cyl(MT('#2e2e38'),(0,0,-.6),1.5,1.2,12,1.5)
    A=new().at(X(4));[A.box(SN(['#8a5a4a','#7a4c40','#9a6a56','#6a4038'][(i*3+k)%4]),((i%2-.5)*.95,(i//2-.5)*.95,-.4-k*.62),(.90,.90,.56)) for k in range(8) for i in range(4)];A.box(W2,(0,0,-2.4),(1.5,1.5,5.4),'xXyY');[A.box(SN(['#8a5a4a','#7a4c40'][k%2]),((.12 if k%2 else -.12),0,-.4-k*.62),(2.0,2.0,.50)) for k in range(8)];A.box(MT('#3a3a44'),(0,0,-5.0),(2.3,2.3,.4));A.cyl(MT('#2e2e38'),(0,0,-.55),1.35,1.1,12,1.35)
    A=new().at(X(5));A.box(SN('#6a6670'),(0,-.3,-.45),(2.9,3.2,1.1));[A.box(W1 if k!=1 else W2,((k-1)*1.25,-2.5-.35*(k==1),-.62),(1.1,3.0,.95)) for k in range(3)];[A.box(MT('#c8ccd4'),((k-1)*1.25,-4.15-.35*(k==1),-.78),(.8,.7,.55)) for k in range(3)];A.box(W2,(0,1.7,-.62),(1.2,1.6,.9));A.box(SNW(),(0,-.3,.16),(2.6,2.4,.18))
    # door leaf, hinge at the origin, opens toward -y ; bounds x 0..3.5
    A=new().at(X(6));dw,dh=3.5,6.4;m=['#2f7f86','#2a7078','#358a90'];n=5
    for k in range(n):x0=k*dw/n;hh=dh-dw/2+math.sqrt(max(0,(dw/2)**2-((k+.5)*dw/n-dw/2)**2))-.12;A.box(WD(m[k%3]),(x0+dw/n/2,0,hh/2),(dw/n-.05,.26,hh))
    [A.box(WD('#24585e'),(dw/2,s*.17,z),(dw-.2,.12,.42)) for z in(1.0,3.6) for s in(-1,1)];[A.box(MT('#2a2a32'),(.75,-.26,z),(1.5,.08,.22)) for z in(1.0,3.6)];A.cyl(GD(),(dw-.5,-.42,2.5),.2,.3,10)
    # brow, lid
    A=new().at(X(7));R_=WD('#27323f');S=SNW();hw=2.25;Q(A,R_,(0,-1,1),(-hw,-1.25,-.22),(hw,-1.25,-.22),(hw,0,.42),(-hw,0,.42));Q(A,R_,(0,1,-1),(-hw,-1.25,-.42),(hw,-1.25,-.42),(hw,0,.1),(-hw,0,.1));Q(A,R_,(0,-1,0),(-hw,-1.25,-.42),(hw,-1.25,-.42),(hw,-1.25,-.22),(-hw,-1.25,-.22));Q(A,S,(0,-1,1),(-hw*.96,-1.18,.06),(hw*.96,-1.18,.06),(hw*.96,0,.72),(-hw*.96,0,.72));Q(A,S,(0,-1,0),(-hw*.96,-1.18,-.2),(hw*.96,-1.18,-.2),(hw*.96,-1.18,.06),(-hw*.96,-1.18,.06));[Q(A,m_,(q,0,0),(q*hw,-1.25,-.42),(q*hw,0,.1),(q*hw,0,t),(q*hw,-1.25,b)) for q in(-1,1) for m_,t,b in((R_,.42,-.22),)]
    NOI=0
exec(open('/home/claude/bl/room13.py').read())
def build():
    global ICA,PNA,TER,RG_,EMS
    reset();FM_.clear();R.seed(8);r=random.Random(33);LPS.clear();LAN.clear();RG_=[];ICA=Acc((0,0));PNA=[Acc((0,0)) for _ in range(4)];TER={k:Acc((0,0)) for k in('l1','l2','l3','l4','l8','l9')}
    ground();wave()
    # round the square : the place of the hero (azimuth 0) and its two neighbours stay empty, the engine puts moving houses there
    n=17
    for k in range(n):
        a=-1.92+3.84*k/(n-1)
        if abs(a)<.50:continue
        sd=k*3+1;q=48+1.2*sin(k*2);house(acc(q*sin(a),q*cos(a)),(q*sin(a),q*cos(a),0),-a+r.uniform(-.07,.07),r.uniform(9.6,11.2),9,r.uniform(11,15),PAL[(k*3)%10],r,0,0,.85,sd)
    for k in range(17):
        a=-1.75+3.5*k/16;q=62;R0=63;house(acc(q*sin(a),q*cos(a)),(q*sin(a),q*cos(a),4.5),-a+r.uniform(-.06,.06),r.uniform(9.,11),8,r.uniform(12,17),PAL[(k*7+2)%10],r,1,0,.8,k*5+2);A=acc(q*sin(a),q*cos(a)).at((q*sin(a),q*cos(a),0),-a);A.box(SN('#5a5a68'),(0,-.5,2.),(13.6,10,5.0),'xXyYZ');A.box(SNW(),(0,-.5,4.55),(13.6,10,.2),'Zy')
    terrace(20,-1.75,1.75,r,0,22,'l1');terrace(38,-1.55,1.55,r,1,22,'l2');terrace(57,-1.35,1.35,r,1,20,'l3');terrace(76,-1.1,1.1,r,2,16,'l4');lines();hang()
    for a in(-1.62,-1.05,-.60,.60,1.05,1.62):lampp(35*sin(a),35*cos(a),0,-a)
    for x,y in((-9.5,-52),(9.5,-52),(-9,-74),(9,-74)):lampp(x,y,gz(x,y),pi/2 if x<0 else -pi/2)
    r2=random.Random(12)
    for i in range(190):
        y=-r2.uniform(84,330);x=r2.uniform(-190,190)
        if abs(x)<13+(-y-84)*.02 or CL(x,y):continue
        pine(x,y,r2.uniform(.75,1.7),r2,0 if y>-170 else 1)
    for x,y,s in((-27,29,1.),(27,29,1.1),(-40,8,1.),(41,6,.9),(-44,-22,1.2),(45,-24,1.1)):fir(x,y,0,s*1.1,r2,0)
    rigs();[a.flush() for a in list(ACS.values())+PNA+[ICA]+RG_+list(TER.values())];room()
    while None in LAN:LAN.remove(None)
    EMS=[(m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in bpy.data.materials if m.use_nodes and m.name.startswith('emit')]
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v*.035
    world(elev=46,rot=-122,strength=.46,sune=1.9,ang=2.5,sunc='#a8d4ff',top='#0c2448',mid='#22507a',low='#3a6a8a')
CL=lambda x,y:any(math.hypot(x-a,y-b)<c for a,b,c in((-24,-112,13),(26,-120,13),(-6,-150,15),(-52,-138,13),(50,-150,13),(18,-178,14),(-34,-178,13),(-78,-118,12),(78,-122,12),(0,-215,16)))
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
    world(elev=46,rot=-122,strength=.33,sune=.95,ang=3,sunc='#a8d4ff',top='#0c2448',mid='#22507a',low='#3a6a8a')
    LPS.extend(ROOML);LPS.extend([((RIGX+60*i+dx,-15,z),e,'#ffc890',1.5) for i in range(8) for dx,z,e in((-9,5,1100),(10,9,900))]);LPS.extend([((RIGX+60*i-6,15,7),620,'#b8d0ff',1.5) for i in range(8)]);LPS.append(((RIGX+3.4,-7.6,6),240,'#ffae5c',.3))
    print('lampes',len(LPS),'lanternes',len(LAN),flush=True);json.dump(LAN,open(sys.argv[2]+'/lan.json','w'))
    for p,e,c,rr in LPS:l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=rr;o=bpy.data.objects.new('p',l);o.location=p;s.collection.objects.link(o)
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
