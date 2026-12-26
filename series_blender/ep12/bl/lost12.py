# "The Hook" : a town made of things that fell from above. boots, teapots, bottles, tins, dice, books, an alarm clock ; kelp, an anchor whose chain goes up for ever
import sys,random
_t=open('/home/claude/bl/stump9.py').read();_t=_t[:_t.index("def floor_():")]
_t=_t.replace("'emit':8}","'emit':8,'kelp':120}").replace("'leather','emit')\")","'leather','emit','kelp')\")")
exec(_t);assert 'c=chunk(P)' in _gs;_g2=re.sub(r"dict\([a-z0-9.,=]*\)\.get\(c\[0\],3\.6\)","LIM.get(c[0],3.6)",_gs);assert _g2!=_gs,_gs[2500:4500];assert 'new.append((o,used))' in _g2;exec(_g2.replace('c=chunk(P)',"c=o.get('nm') or chunk(P)").replace('new.append((o,used))','new.append((o,used));NRM(o)'))
def NRM(o): # leaves take the light from above
    if o.name[2] in 'gk' and o.name!='chg0':n=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertex_normals.foreach_get('vector',n);n=n.reshape(-1,3)*.35;n[:,2]=abs(n[:,2])+1;n/=np.linalg.norm(n,axis=1)[:,None];o.data.normals_split_custom_set_from_vertices(n.tolist())
RIGX=1000
LIM.update(dict(i=6.,n=1.7,m=2.6,w=5.,g=1.5,h=.42,k=6.,a=5.,l=3.4,e=7.,t=2.2))
NM=[]
def chunk(P):
    x,y,z=P[:,0].mean(),P[:,1].mean(),P[:,2].mean()
    if x>RIGX-60:return 'h%d'%int((x-RIGX+30)//60)
    if NM:return NM[-1]
    r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8
    return 'n%d'%(a//2) if r<62 else 'm%d'%a if r<96 else 'w%d'%a
KP_=lambda c:mat(c,'kelp',var=0);SD=lambda c='#8a9a6a':mat(c,'plaster',var=0)
S1=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)))
POND=(-25,-4,10.5)
def HT(r):return 11*S1((r-58)/12)+13*S1((r-84)/16)+20*S1((r-125)/90)
def gz(x,y):
    r=math.hypot(x,y);d=math.hypot((x-POND[0]),(y-POND[1])*1.15);h=HT(r)
    n=nz_(x*.05,y*.05)*.5+.22*nz_(x*.21,y*.21,3);h+=n*min(1,max(0,r-6)/30)*(1+2.2*S1((r-60)/60))+S1((r-120)/120)*13*nz_(x*.012,y*.012,7)
    return h-2.4*(1-S1((d-POND[2]+2.2)/3.6))
class Sub: # a local frame inside the current one
    def __init__(s,A,p=(0,0,0),rz=0,rx=0,ry=0,k=1):s.A=A;s.m=Matrix.Translation(p)@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(rx,4,'X')@Matrix.Rotation(ry,4,'Y')@Matrix.Scale(k,4)
    def __enter__(s):s.o=s.A.M;s.A.M=s.o@s.m;return s.A
    def __exit__(s,*a):s.A.M=s.o
def rev(A,m,P,n=24,sx=1,sy=1,c=(0,0),a0=0,a1=2*pi,inn=0):
    f=m if callable(m) else (lambda j,i:m)
    for j in range(len(P)-1):
        (r0,z0),(r1,z1)=P[j],P[j+1]
        for i in range(n):
            a,b=a0+(a1-a0)*i/n,a0+(a1-a0)*(i+1)/n;p=lambda r,q,z:(c[0]+r*sx*cos(q),c[1]+r*sy*sin(q),z);k=(a+b)/2;o=((z1-z0)*cos(k),(z1-z0)*sin(k),-(r1-r0));o=[-v for v in o] if inn else o
            L=[p(r0,a,z0),p(r0,b,z0),p(r1,b,z1),p(r1,a,z1)]
            if r0<1e-4:L=[L[0],L[2],L[3]]
            elif r1<1e-4:L=L[:3]
            Q(A,f(j,i),o,*L)
def tubeA(A,m,P,R,n=9,fl=1.):
    P=[V(p) for p in P];M=len(P);rr=[]
    up=V((0,0,1.01))
    for i,p in enumerate(P):
        d=(P[min(M-1,i+1)]-P[max(0,i-1)]).normalized();x=d.cross(up)
        if x.length<.05:x=d.cross(V((0,1,.01)))
        x.normalize();y=x.cross(d);r=R[i] if hasattr(R,'__len__') else R;rr.append([p+x*r*cos(2*pi*k/n)+y*r*fl*sin(2*pi*k/n) for k in range(n)])
    f=m if callable(m) else (lambda i,k:m)
    for i in range(M-1):
        for k in range(n):a,b=rr[i],rr[i+1];q=(k+1)%n;c=(P[i]+P[i+1])/2;Q(A,f(i,k),(a[k]+b[q])/2-c,a[k],a[q],b[q],b[k])
    for e,s in((0,1),(M-1,-1)):Q(A,f(e,0),(P[1 if e==0 else M-2]-P[e])*-1,*rr[e])
def cv(P,n): # smooth curve through points
    P=[V(p) for p in P];o=[];m=len(P)-1
    for q in range(n+1):
        t=q/n*m;i=min(int(t),m-1);u=t-i;g=lambda k:P[max(0,min(m,k))];p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);o.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3))
    return o
WARM_=['#ffb45a','#ffa244','#ffc878','#ff9a3c'];TR=['#e8d8b8','#c8a878','#6a4630']
def wind(A,p,yaw,w,h,r,lod=0,lit=.85,rnd_=0,fl=.5):
    with Sub(A,p,yaw):
        g=EM(r.choice(WARM_),r.choice([2.2,3.,3.8])) if r.random()<lit else GL_();T=WD(TR[0] if lod<1 else TR[1])
        if rnd_:
            N=16 if lod<1 else 9
            for i in range(N):a,b=2*pi*i/N,2*pi*(i+1)/N;C=lambda q,an,y:(q*cos(an),y,q*sin(an));Q(A,g,(0,-1,0),C(w/2,a,-.05),C(w/2,b,-.05),(0,-.05,0));Q(A,GD('#c89a48'),(0,-1,0),C(w/2,a,-.3),C(w*.66,a,-.3),C(w*.66,b,-.3),C(w/2,b,-.3));lod<2 and Q(A,GD('#c89a48'),(cos(a),0,sin(a)),C(w*.66,a,-.3),C(w*.66,b,-.3),C(w*.66,b,.2),C(w*.66,a,.2))
            if lod<1:A.box(T,(0,-.12,0),(.10,.12,w),'xXy');A.box(T,(0,-.12,0),(w,.12,.10),'yZz')
            return
        arcQ(A,g,0,-.05,0,w,h,7 if lod<1 else 4)
        if lod<2:arcF(A,T,0,-.10,0,w,h,.24,.5,7 if lod<1 else 4);A.box(T,(0,-.4,-.14),(w+.8,.8,.24),'xXyZz')
        if lod<1:
            A.box(T,(0,-.10,h/2),(.10,.12,h),'xXy');A.box(T,(0,-.10,h*.5),(w,.12,.10),'yZz')
            if r.random()<fl: # box of sea flowers
                A.box(WD('#7a4a30'),(0,-.75,-.3),(w+.5,.7,.5));[A.cyl(FB(r.choice(['#e8609a','#f0a040','#f4e8d0','#c85ad0','#ff7a5a'])),(r.uniform(-.5,.5)*w,-.75+r.uniform(-.2,.2),-.05+r.uniform(0,.3)),.05,.32,6,.24) for _ in range(8)]
        if lod<1 and r.random()<.4:p_=A.M@V((0,-1.6,h*.5));lightp(tuple(p_),170)
def door(A,p,yaw,w,h,r,lod=0):
    with Sub(A,p,yaw):
        c=WD(r.choice(['#c8402c','#2f7a8a','#e0a030','#3a7a4a','#7a3a6a','#e8dcc0']));arcQ(A,c,0,-.06,0,w,h,7);T=WD(TR[0])
        if lod<2:arcF(A,T,0,-.14,0,w,h,.34,.6,9 if lod<1 else 5);A.box(SN('#7a7a70'),(0,-1.0,-.05),(w+1.4,1.9,.4),'xXyZ')
        if lod<1:
            [A.box(WD('#2e1d18'),(q*w*.25,-.1,h*.42),(.07,.08,h*.78),'y') for q in(-1,0,1)];A.cyl(GD(),(w*.34,-.3,h*.42),.14,.24,8)
            A.box(WD('#3a2620'),(w/2+1.0,-.7,h*.95),(.14,1.4,.14));q=A.M@V((w/2+1.0,-1.3,h*.82));LAN.append([round(v,3) for v in q]+[int(r.random()*4),.95]);q=A.M@V((w/2+1.0,-2.4,h*.6));lightp(tuple(q),420)
def barn(A,x,y,z,r,n=7,s=.4,yaw=0): # barnacles
    for _ in range(n):k=s*r.uniform(.5,1.2);A.cyl(SN(r.choice(['#d8d4c4','#c0c4b8','#e4dcd0'])),(x+r.uniform(-1.2,1.2),y+r.uniform(-.3,.1),z+r.uniform(-.8,.8)),k,k*1.2,6,k*.45)
PC=['#d8352a','#f0b41e','#2a7a5a','#2f62a8','#e86a2a','#8a3f8a','#e8e0cc','#2a9a9a']
# ---- the houses ; local frame, front toward -y ; each about 12 wide, 16 high
def boot(A,r,lod,c=None):
    c=c or r.choice(PC[:6]);n=24 if lod<1 else 16 if lod<2 else 10;M=PN(c);D='#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.62) for i in(1,3,5));H=r.uniform(15,19);s=r.choice([-1,1]);R0=4.6
    rev(A,lambda j,i:PN(D) if j in(5,) else M,[(R0*1.02,1.),(R0*1.06,3.5),(R0*1.0,6),(R0*.97,H*.55),(R0*1.05,H*.82),(R0*1.16,H-1.3),(R0*1.22,H-1.25),(R0*1.22,H),(R0*1.06,H),(R0*1.0,H-1.2)],n,1,.92)
    # the foot
    K=9 if lod<1 else 6;m=12 if lod<1 else 8
    def sec(t):
        x=-1+t*13.2;w=(4.25+.75*sin(t*pi*.9))*(1-max(0,(t-.72)/.28)**2.4)**.5 if t<1 else 0;h=(6.6-2.3*S1(t*1.5)+.5*sin(t*pi))*(1-max(0,(t-.78)/.22)**2.6)**.5 if t<1 else 0;return[(s*x,w*sg_(cos(pi*q/m),.8),1.+h*max(0,sin(pi*q/m))**.75) for q in range(m+1)]
    sg_=lambda v,e:math.copysign(abs(v)**e,v);SS=[sec((i/K)**.85*.995) for i in range(K+1)]
    for i in range(K):
        for q in range(m):a,b=SS[i],SS[i+1];Q(A,M,(s*.2*(i/K),(a[q][1]+a[q+1][1]),a[q][2]+a[q+1][2]-2),a[q],a[q+1],b[q+1],b[q])
    # sole
    B=[(s*(-5.2),y) for y in(-2.6,2.6)];ol=[(s*(-1+t*13.6),(4.55+.75*sin(t*pi*.9))*(1-max(0,(t-.72)/.28)**2.4)**.5) for t in[i/12*.999 for i in range(13)]];rim=[(s*(-4.9*cos(q)-.6),4.9*sin(q)) for q in[pi/2*(1-i/5) for i in range(5)]]
    out=[(x,-y) for x,y in ol]+[(x,y) for x,y in ol[::-1]]+[(x,y) for x,y in rim]+[(x,-y) for x,y in rim[::-1]];Sm=PN('#2a2622' if c!='#2a7a5a' else '#e8dcc0')
    for i in range(len(out)):
        a,b=out[i],out[(i+1)%len(out)];cx=s*3;Q(A,Sm,((a[0]+b[0])/2-cx,(a[1]+b[1])/2,0),(*a,-.8),(*b,-.8),(*b,1.15),(*a,1.15));Q(A,Sm,(0,0,1),(*a,1.15),(*b,1.15),(cx,0,1.15))
    door(A,(0,-R0*.96,1.2),0,2.9,5.4,r,lod);wind(A,(s*6.4,-4.6,2.6),0,1.9,2.6,r,lod)
    for i,(a,z) in enumerate(((-.62,8.2),(.55,10.4),(-.25,H-5.2),(1.45,8.6),(-1.4,11))):
        if lod<2 or i<3:wind(A,(R0*1.03*sin(a),-R0*.95*cos(a),z),a,1.7,2.5,r,lod,rnd_=i==2)
    if lod<2:A.box(PN(D),(0,-R0*1.02,H-.6),(2.,.5,3.0),'xXyZz');barn(A,s*9,-3.4,1.6,r,8)
    k=FB(r.choice(['#e8d8b0','#d8604a','#3a6a7a']));rev(A,lambda j,i:k if i%2 else FB('#f4ead0'),[(R0*1.5,H-.4),(R0*.9,H+2.6),(0,H+6.4)],16 if lod<2 else 8);A.cyl(GD(),(0,0,H+6.2),.3,1.4,6,.05)
    with Sub(A,(R0*.7,1.2,H+.5)):A.cyl(MT('#5a4a44'),(0,0,0),.6,4.6,8);A.cyl(MT('#3a3434'),(0,0,4.6),.95,.5,8,.3)
    return H
def teapot(A,r,lod):
    c,c2=r.choice([('#e8e4d6','#2f62a8'),('#d8604a','#f4e4c0'),('#2a8a8a','#f0e0b8'),('#e8b84a','#8a3a2a')]);n=26 if lod<1 else 16 if lod<2 else 10;R0=6.6;M=PN(c);N_=PN(c2)
    P=[(3.6,.0),(3.9,.6),(5.4,1.8),(6.5,4.2),(6.7,6.6),(6.2,8.8),(5.0,10.6),(3.6,11.5),(3.7,11.9)];rev(A,lambda j,i:N_ if j in(0,7) or (j==4 and i%2) or (j==3 and not i%2 and 0) else M,P,n)
    rev(A,lambda j,i:N_ if j==1 else M,[(3.9,11.9),(3.8,12.3),(3.0,13.2),(1.5,14.0),(.7,14.4)],n);rev(A,GD(),[(.6,14.3),(1.2,15.0),(1.25,15.6),(.7,16.3),(0,16.5)],12)
    s=r.choice([-1,1]);tubeA(A,lambda i,k:N_ if i>5 else M,cv([(s*5.2,0,3.4),(s*8.2,0,4.6),(s*9.6,0,7.6),(s*11.6,0,10.2)],8),[1.9,1.75,1.5,1.3,1.15,1.0,.95,.95,1.1],10 if lod<1 else 7)
    tubeA(A,N_,cv([(-s*5.6,0,9.2),(-s*8.8,0,9.9),(-s*9.9,0,7.4),(-s*8.6,0,4.4),(-s*6.0,0,3.4)],10),.62,8 if lod<2 else 5)
    f=lambda a,z,R_:(R_*sin(a),-R_*cos(a),z);door(A,(0,-5.7,.5),0,2.9,5.0,r,lod)
    for i,(a,z,q) in enumerate(((-.72,4.4,6.5),(.72,4.4,6.5),(0,7.0,6.62),(-1.25,6.4,6.5),(1.25,6.4,6.5))):wind(A,f(a,z-.6,q),a,1.8,2.3,r,lod,rnd_=i==2)
    if lod<2:barn(A,-s*4,-4.4,1.0,r,7)
    with Sub(A,(1.8,1.4,12.6)):A.cyl(MT('#5a4a44'),(0,0,0),.55,3.6,8);A.cyl(MT('#3a3434'),(0,0,3.6),.9,.45,8,.3)
    return 13
def cups(A,r,lod):
    n=22 if lod<1 else 14 if lod<2 else 9;z=0;L=3 if r.random()<.6 else 2;R0=5.6;x=0;tl=0
    for k in range(L):
        c,c2=r.choice([('#f0ece0','#d8352a'),('#2a9a9a','#f4e4c0'),('#f0b41e','#7a3a2a'),('#8a3f8a','#f0d8e8'),('#f0ece0','#2f62a8')]);M=PN(c);N_=PN(c2);q=R0*(1-.10*k)
        with Sub(A,(x,0,z),r.uniform(-.2,.2),0,tl):
            rev(A,lambda j,i:N_ if j==4 or (j==2 and i%3==0) else M,[(q,0),(q*1.0,.5),(q*.97,2.2),(q*.88,4.4),(q*.70,5.9),(q*.62,6.1),(q*.60,6.7),(0,6.75)],n)
            s=r.choice([-1,1]);tubeA(A,N_,cv([(s*q*.86,-.4,4.7),(s*q*1.42,-.4,4.7),(s*q*1.5,-.4,2.6),(s*q*.96,-.4,1.2)],8),.5,7 if lod<2 else 5)
            if k==0:door(A,(0,-q*.97,0),0,2.7,4.6,r,lod);[wind(A,(q*.94*sin(a),-q*.94*cos(a),1.6),a,1.7,2.2,r,lod) for a in(-.85,.85)]
            else:[wind(A,(q*.94*sin(a),-q*.94*cos(a),1.5),a,1.7,2.4,r,lod,rnd_=(k==2)) for a in(-.55,.5,1.4,-1.4)]
        z+=6.6;x+=r.uniform(-.5,.5);tl+=r.uniform(-.05,.05)
    with Sub(A,(x,0,z)):
        A.cyl(FB('#5a8a5a'),(0,0,0),3.0,.5,10);[A.cyl(FB(r.choice(['#e8609a','#f0a040','#c85ad0','#7ab86a'])),(r.uniform(-2,2),r.uniform(-2,2),.3),.1,r.uniform(1.,2.2),6,.6) for _ in range(9 if lod<2 else 4)]
        A.cyl(MT('#5a4a44'),(1.2,1,0),.45,3.4,8);A.cyl(MT('#3a3434'),(1.2,1,3.4),.8,.4,8,.3)
    return z
def bottle(A,r,lod):
    c=r.choice(['#2f7a4a','#2a5a7a','#8a5a24','#3a8a7a']);n=20 if lod<1 else 14 if lod<2 else 8;M=PN(c);H=r.uniform(20,25);R0=4.4;lb=WD(r.choice(['#ece0c0','#e8c890','#d8d0c0']));P=[(R0*.95,0),(R0,.6),(R0,H*.18),(R0,H*.46),(R0,H*.60),(R0*.86,H*.67),(R0*.45,H*.75),(R0*.36,H*.80),(R0*.36,H*.94),(R0*.46,H*.945),(R0*.46,H*.985),(R0*.3,H*.985)]
    rev(A,lambda j,i:lb if j==2 else M,P,n);A.cyl(WD('#c8985a'),(0,0,H*.96),R0*.30,H*.09,10,R0*.36);door(A,(0,-R0-.0,.3),0,2.5,4.4 if H*.18>3.3 else 3.6,r,lod)
    for i in range(6):a=(-.75,.7,-.3,.9,-1.3,.2)[i];z=(H*.23,H*.27,H*.37,H*.44,H*.36,H*.52)[i];wind(A,(R0*sin(a),-R0*cos(a),z),a,1.5,2.0,r,lod,rnd_=i in(2,5))
    if lod<2:
        N=int(7) # a stair round it
        for i in range(16):a=-1.9+i*.24;q=R0+.7;z=.8+i*.62;A_=A;[None for _ in(0,)];
        rev(A,EM('#ffd07a',.9),[(R0*.37,H*.82),(R0*.37,H*.90)],n);barn(A,2.2,-R0*.8,.8,r,6)
    return H
def can(A,r,lod):
    n=24 if lod<1 else 14 if lod<2 else 9;L=r.choice([1,2,2]);z=0;MM=MT('#a8aca8');x=0
    for k in range(L):
        H=r.uniform(8,10);R0=5.0-.4*k;c,c2=r.choice([('#d8352a','#f4e8c8'),('#2a7a5a','#f0c84a'),('#2f62a8','#f4e8c8'),('#e8902a','#7a2a1a')])
        with Sub(A,(x,0,z),r.uniform(-.3,.3)):
            rev(A,lambda j,i:MM if j in(0,1,2,7,8,9) else PN(c2) if j in(4,5) else PN(c),[(R0*1.03,0),(R0*1.03,.35),(R0*.98,.5),(R0*.98,1.1),(R0*.98,H*.32),(R0*.98,H*.5),(R0*.98,H*.66),(R0*.98,H-1.1),(R0*.98,H-.5),(R0*1.03,H-.35),(R0*1.03,H),(R0*.9,H),(R0*.9,H-.4),(0,H-.4)],n)
            f=lambda a,zz:(R0*.98*sin(a),-R0*.98*cos(a),zz)
            if k==0:door(A,f(0,.3),0,2.8,4.9,r,lod);[wind(A,f(a,2.4),a,1.7,2.4,r,lod) for a in(-.75,.75,1.5)];wind(A,f(0,H-2.6),0,1.5,1.6,r,lod,rnd_=1)
            else:[wind(A,f(a,2.6),a,1.8,2.6,r,lod) for a in(-.62,.1,.8)]
        x+=r.uniform(-.6,.6);z+=H
    with Sub(A,(x,R0*.9,z),0,-1.05): # the lid, half open
        rev(A,MM,[(R0,0),(R0,.3),(R0*.86,.35),(0,.35)],n,1,1,(0,-R0));rev(A,MM,[(0,-.01),(R0,0)],n,1,1,(0,-R0))
    return z
def dice(A,r,lod):
    z=0;L=r.choice([1,2,3]);
    for k in range(L):
        s=8.6-1.3*k;c=r.choice(['#e8dfc8','#c8302a','#2a4a7a','#e8dfc8','#2a6a4a']);C=PN(c);pc='#ece4d0' if c!='#e8dfc8' else '#1c1a20'
        with Sub(A,(r.uniform(-.6,.6)*k,0,z+s/2),r.uniform(-.35,.35)*(1 if k else .3)):
            b=.7;h=s/2;A.box(C,(0,0,0),(s-2*b,s,s-2*b),'yY');A.box(C,(0,0,0),(s,s-2*b,s-2*b),'xX');A.box(C,(0,0,0),(s-2*b,s-2*b,s),'zZ')
            for u in(-1,1):
                for v in(-1,1):
                    g=h-b;Q(A,C,(u,v,0),(u*g,v*h,-g),(u*g,v*h,g),(u*h,v*g,g),(u*h,v*g,-g));Q(A,C,(u,0,v),(u*g,-g,v*h),(u*g,g,v*h),(u*h,g,v*g),(u*h,-g,v*g));Q(A,C,(0,u,v),(-g,u*g,v*h),(g,u*g,v*h),(g,u*h,v*g),(-g,u*h,v*g))
                    [Q(A,C,(u,v,w),(u*g,v*g,w*h),(u*g,v*h,w*g),(u*h,v*g,w*g)) for w in(-1,1)]
            def pip(p,yaw,lit):
                with Sub(A,p,yaw):
                    N=14 if lod<1 else 8;R_=s*.11;e=EM(r.choice(WARM_),3.) if lit else PN(pc)
                    for i in range(N):a,b_=2*pi*i/N,2*pi*(i+1)/N;Q(A,e,(0,-1,0),(R_*cos(a),-.05,R_*sin(a)),(R_*cos(b_),-.05,R_*sin(b_)),(0,-.05,0));lod<2 and Q(A,WD(TR[0]) if lit else PN(pc),(0,-1,0),(R_*cos(a),-.12,R_*sin(a)),(R_*1.3*cos(a),-.12,R_*1.3*sin(a)),(R_*1.3*cos(b_),-.12,R_*1.3*sin(b_)),(R_*cos(b_),-.12,R_*sin(b_)))
            q=s*.27;F={4:[(-q,q),(q,q),(-q,-q),(q,-q)],5:[(-q,q),(q,q),(-q,-q),(q,-q),(0,0)],3:[(-q,q),(0,0),(q,-q)],6:[(-q,q),(q,q),(-q,0),(q,0),(-q,-q),(q,-q)]}
            [pip((u,-h,v),0,1) for u,v in(F[r.choice([5,6,4])] if k else [(-q,q),(q,q),(0,q*.9)])];[pip((h,u,v),pi/2,r.random()<.5) for u,v in F[r.choice([3,4,5])]];[pip((-h,u,v),-pi/2,r.random()<.5) for u,v in F[r.choice([3,4,6])]]
            if k==0:door(A,(0,-h,-h+.3),0,2.6,4.6,r,lod)
        z+=s
    with Sub(A,(.5,1,z)):A.cyl(MT('#5a4a44'),(1,0,0),.5,3.,8);A.cyl(MT('#3a3434'),(1,0,3.),.85,.4,8,.3)
    return z
def lampion(A,r,lod): # a ship's lantern
    n=20 if lod<1 else 12 if lod<2 else 8;B=GD('#b8863a') if r.random()<.6 else MT('#8a3a2a');rev(A,B,[(5.4,0),(5.4,1.2),(4.6,2.2),(4.4,6.2),(4.9,6.6),(4.9,7.2),(4.0,7.4)],n);rev(A,EM('#ffb858',1.5),[(3.7,7.2),(4.2,10),(4.2,13),(3.7,15.6)],n)
    for i in range(8):a=2*pi*i/8+.39;tubeA(A,B,cv([(4.4*cos(a),4.4*sin(a),7),(4.9*cos(a),4.9*sin(a),10),(4.9*cos(a),4.9*sin(a),13),(4.3*cos(a),4.3*sin(a),16)],6),.22,5)
    [rev(A,B,[(4.8,z),(5.1,z+.2),(4.8,z+.4)],n) for z in(9.6,12.8)];rev(A,B,[(4.4,15.4),(5.2,15.8),(5.0,16.4),(3.0,18.6),(2.2,19.0),(2.2,20.6),(2.9,20.8),(1.2,22.0),(0,22.2)],n);tubeA(A,B,[(2.6*cos(t),0,23.4+2.6*sin(t)) for t in[-.9+i*(pi+1.8)/12 for i in range(13)]],.26,6)
    door(A,(0,-4.75,.4),0,2.6,4.6,r,lod);[wind(A,(4.62*sin(a),-4.62*cos(a),2.8),a,1.5,2.1,r,lod) for a in(-.9,.9)];p=A.M@V((0,-6.5,11));lightp(tuple(p),1300 if lod<2 else 2400,'#ffb058',2.)
    return 22
def suitcase(A,r,lod):
    c=r.choice(['#8a4a2a','#2a5a5a','#9a3a34','#c89a5a']);W,D,H=12.5,7.5,10.5;L_=WD(c);DKc=WD('#3a2418');G=GD('#c8a050');A.box(L_,(0,0,H/2),(W,D,H-1.),'xXyY');A.box(L_,(0,0,H/2),(W-1,D-.6,H),'Z')
    for u in(-1,1):Q(A,L_,(u,0,1),(u*W/2,-D/2,H-.5),(u*W/2,D/2,H-.5),(u*(W/2-.5),D/2-.3,H),(u*(W/2-.5),-D/2+.3,H));A.box(DKc,(u*3.6,0,H/2),(1.0,D+.24,H+.24),'xXyYZ');A.box(G,(u*3.6,-D/2-.2,H*.70),(1.5,.24,1.2));[A.box(G,(u*(W/2-.35),-D/2+.1,z),(1.1,.5,1.1)) for z in(.6,H-.6)]
    A.box(DKc,(0,0,H*.62),(W+.1,D+.1,.22),'xXyY');tubeA(A,DKc,cv([(-2.2,0,H),(-1.9,0,H+1.7),(0,0,H+2.1),(1.9,0,H+1.7),(2.2,0,H)],10),.42,7)
    door(A,(0,-D/2,.1),0,2.7,4.9,r,lod);[wind(A,(x,-D/2,z),0,1.6,2.2,r,lod) for x,z in((-5.1,1.8),(5.1,1.8),(-1.6,H*.68),(1.6,H*.68),(-5.1,H*.66),(5.1,H*.66))]
    for x,y,k,cc in((-5.3,5.2,1.1,'#e8c84a'),(1.6,5.6,.9,'#d8e4e8'),(5.2,5.0,1.0,'#e87a5a')): # stickers
        N=10;[Q(A,FB(cc),(0,-1,0),(x+k*cos(2*pi*i/N),-D/2-.06,y+k*.8*sin(2*pi*i/N)),(x+k*cos(2*pi*(i+1)/N),-D/2-.06,y+k*.8*sin(2*pi*(i+1)/N)),(x,-D/2-.06,y)) for i in range(N)] if lod<2 else None
    with Sub(A,(4.4,1.4,H)):A.cyl(MT('#5a4a44'),(0,0,0),.5,3.4,8);A.cyl(MT('#3a3434'),(0,0,3.4),.9,.4,8,.3)
    with Sub(A,(-3.8,0,H),r.uniform(-.3,.3)):A.box(WD('#c8a878'),(0,0,1.8),(4.6,5,3.6),'xXyYZ');wind(A,(0,-2.5,.8),0,1.8,2,r,lod);[Q(A,FB('#d8604a'),(q,0,1),(q*2.9,-3.1,3.2),(q*2.9,3.1,3.2),(0,3.1,5.6),(0,-3.1,5.6)) for q in(-1,1)];Q(A,WD('#c8a878'),(0,-1,0),(-2.3,-2.5,3.6),(2.3,-2.5,3.6),(0,-2.5,5.4))
    return H+4
def radio(A,r,lod):
    c=r.choice(['#7a3a24','#e8d8b0','#2a7a7a']);W,D,H=13,7,11;C=WD(c) if c=='#7a3a24' else PN(c);n=12
    pr=[(-W/2,0)]+[(-W/2,H-4)]+[(-W/2+4-4*cos(a),H-4+4*sin(a)) for a in[pi/2*i/6 for i in range(1,7)]]+[(W/2-4+4*sin(a),H-4+4*cos(a)) for a in[pi/2*i/6 for i in range(0,7)]]+[(W/2,0)]
    for (x0,z0),(x1,z1) in zip(pr,pr[1:]):Q(A,C,(-(z0-z1),0,(x1-x0)) if 0 else ((z1-z0)*-1,0,(x1-x0)),(x0,-D/2,z0),(x1,-D/2,z1),(x1,D/2,z1),(x0,D/2,z0))
    for y,o in((-D/2,-1),(D/2,1)):[Q(A,C,(0,o,0),(x0,y,z0),(x1,y,z1),(0,y,4)) for (x0,z0),(x1,z1) in zip(pr,pr[1:])]
    G=GD('#c8a050');F_=FB('#d8c090');N=22 if lod<1 else 12
    for i in range(N):a,b=2*pi*i/N,2*pi*(i+1)/N;C_=lambda q,an,y:(-2.9+q*cos(an),y,6.6+q*sin(an));Q(A,F_,(0,-1,0),C_(2.7,a,-D/2-.05),C_(2.7,b,-D/2-.05),C_(0,0,-D/2-.05));Q(A,G,(0,-1,0),C_(2.7,a,-D/2-.2),C_(3.15,a,-D/2-.2),C_(3.15,b,-D/2-.2),C_(2.7,b,-D/2-.2))
    [A.box(WD('#5a3a24'),(-2.9,-D/2-.12,6.6+q*.85),(2*(max(0,2.6**2-(q*.85)**2))**.5,.12,.2),'yZz') for q in(-2,-1,0,1,2)] if lod<2 else None
    A.box(EM('#ffc060',2.6),(3.3,-D/2-.05,8.0),(4.2,.1,1.7),'y');A.box(G,(3.3,-D/2-.08,9.0),(4.7,.3,.26));A.box(G,(3.3,-D/2-.08,7.0),(4.7,.3,.26));A.box(PN('#c8302a'),(4.1,-D/2-.14,8),(.16,.1,1.7),'y')
    [A.box(PN('#3a2418'),(3.3-1.6+i*.8,-D/2-.12,8.35),(.08,.06,.6),'y') for i in range(5)] if lod<2 else None
    door(A,(2.6,-D/2,.1),0,2.5,4.6,r,lod);wind(A,(-4.9,-D/2,.9),0,1.7,2.0,r,lod);wind(A,(5.1,-D/2,1.5),0,1.5,2.0,r,lod);tubeA(A,MT('#b8bcc0'),[(5,1,H-1),(8.5,1,H+11)],[.22,.1],6);A.box(EM('#ff4a30',12),(8.5,1,H+11.2),(.5,.5,.5));[wind(A,(q*W/2,1,3),q*pi/2,1.8,2.6,r,lod) for q in(-1,1)]
    return H
KIND=[boot,teapot,bottle,dice,cups,can,suitcase,lampion,radio]
def lampp(x,y,z,a,s=1.): # a spoon, bent, holding a light
    A=acc(x,y).at((x,y,z),a);M_=MT('#a8b0b0');P=cv([(0,.2,-.6),(0,0,4*s),(0,-.3*s,7.4*s),(0,-1.4*s,8.8*s),(0,-2.6*s,8.5*s)],9);tubeA(A,M_,P,[.26*s,.24*s,.2*s,.18*s,.16*s,.15*s,.15*s,.16*s,.17*s,.12*s],6);A.cyl(M_,(0,.1,-.3),.9*s,.8*s,10,.4*s);p=A.M@V((0,-2.6*s,7.5*s));LAN.append([round(v,3) for v in p]+[0,1.5*s]);p=A.M@V((0,-2.6*s,5.4*s));lightp(tuple(p),900)
def coral(x,y,s,r,lod=0):
    z=gz(x,y);A=acc(x,y).at((x,y,z-.3),r.uniform(0,6));c=r.choice(['#e8604a','#f08a5a','#e8609a','#c85ab0','#f0b04a','#7a5ad0']);M=FB(c);M2=FB(r.choice(['#f8d0b0','#ffd8e0']))
    def br(p,d,l,rr,k):
        e=p+d*l;tubeA(A,M,[p,p.lerp(e,.5)+V((r.uniform(-.1,.1),r.uniform(-.1,.1),0))*l,e],[rr,rr*.85,rr*.66],5 if lod else 6)
        if k==0:A.cyl(M2,tuple(e-V((0,0,rr*.4))),rr*.75,rr*1.2,6,rr*.5);return
        for q in range(r.choice([2,3])):an=r.uniform(0,2*pi);d2=(d+V((cos(an),sin(an),.25))*r.uniform(.5,.9)).normalized();br(e,d2,l*r.uniform(.62,.85),rr*.66,k-1)
    for q in range(2):br(V((r.uniform(-.5,.5)*s,r.uniform(-.5,.5)*s,0)),V((r.uniform(-.4,.4),r.uniform(-.4,.4),1)).normalized(),2.1*s,.42*s,3 if lod<1 else 2)
def fan(x,y,s,r):
    A=acc(x,y).at((x,y,gz(x,y)-.3),r.uniform(-.8,.8));c=FB(r.choice(['#c85ad0','#e8609a','#f0a040','#5ab8c8']))
    for i in range(15):
        a=-1.15+i*2.3/14;L=s*(4.6-1.2*abs(a)+.5*sin(i*2.3));P=cv([(0,0,0),(sin(a)*L*.4,.1*sin(i),cos(a)*L*.45),(sin(a*1.1)*L,.25*sin(i*1.7),cos(a*1.1)*L)],4);tubeA(A,c,P,[.20*s,.16*s,.13*s,.10*s,.05*s],4)
        [Q(A,c,(0,-1,0),tuple(P[k]),tuple(P[k]+V((.75*s*cos(a),0,.4*s))),tuple(P[k]+V((.70*s*cos(a),0,.58*s)))) for k in(1,2,3)]
def kelp(x,y,h,r,A,lod=0):
    z=gz(x,y);A.at((x,y,z-.4));cs=['#3f6a34','#5a7a34','#2f5a3a','#7a8a3a'];c=KP_(r.choice(cs));c2=KP_(r.choice(cs));ph=r.uniform(0,6);n=max(4,int(h/(2.6 if lod<1 else 5)));a0=r.uniform(0,6);P=[V((.05*h*sin(t*3+ph)*t,.05*h*cos(t*2.4+ph)*t,h*t)) for t in[i/n for i in range(n+1)]]
    for i in range(n):
        w0,w1=.18*(1-i/n)+.07,.18*(1-(i+1)/n)+.07
        for d in((1,0),(0,1)):q=V((d[0],d[1],0));A.q(c,tuple(P[i]-q*w0),tuple(P[i]+q*w0),tuple(P[i+1]+q*w1),tuple(P[i+1]-q*w1))
        for k in range(2):
            a=a0+i*2.1+k*pi+r.uniform(-.3,.3);L=(2.0+1.9*sin(pi*(i+.6)/n))*(1+h/70);W=.34*L*.5;u=V((cos(a),sin(a),0));s=V((-sin(a),cos(a),0));p=P[i];m=p+u*L*.5+V((0,0,L*.42));e=p+u*L+V((0,0,L*.30));A.q(c2,tuple(p),tuple(m-s*W),tuple(e));A.q(c2,tuple(p),tuple(e),tuple(m+s*W))
def grass():
    r=random.Random(77);G=[KP_(c) for c in('#6ab862','#7ec862','#58a86c','#a0cc62','#4e9a64')];A=GRS;A.at((0,0,0));n=0
    while n<46000:
        q=62*r.random()**.62;a=r.uniform(0,2*pi);x,y=q*cos(a),q*sin(a);d=math.hypot(x-POND[0],(y-POND[1])*1.15)
        if d<POND[2]-.3:continue
        dn=.5+.5*nz_(x*.12,y*.12,5)
        if r.random()>.45+.75*dn:continue
        z=gz(x,y);h=(.26+.42*dn+.22*r.random())*(1.6 if d<POND[2]+2 else 1);b=r.uniform(0,pi);w=.075+.05*r.random();l=r.uniform(-.35,.35);u=V((cos(b),sin(b),0));p=V((x,y,z-.05));A.q(G[r.randrange(5)],tuple(p-u*w),tuple(p+u*w),tuple(p+V((l*cos(b*3),l*sin(b*3),h))));n+=1
    for _ in range(900): # little lights in the grass
        q=10+48*r.random();a=r.uniform(0,2*pi);x,y=q*cos(a),q*sin(a)
        if math.hypot(x-POND[0],(y-POND[1])*1.15)<POND[2]+.5:continue
        z=gz(x,y);h=r.uniform(.5,1.1);A.q(G[1],(x-.05,y,z),(x+.05,y,z),(x,y,z+h));c=FB(r.choice(['#f8e8f0','#ff9ab8','#ffd070','#b89aff','#8ae0e8']));[A.q(c,(x,y,z+h),(x+.20*cos(t),y+.20*sin(t),z+h+.10),(x+.20*cos(t+.9),y+.20*sin(t+.9),z+h+.10)) for t in[i*1.2566 for i in range(5)]]
def ground():
    N=220;Rs=[0]+[.9*i for i in range(1,72)];q=Rs[-1]
    while q<300:q*=1.035;Rs.append(q)
    def ob_(R0,nm,M_):
        v=[];f=[]
        for j,q in enumerate(R0):
            for k in range(N):a=2*pi*k/N;v.append((q*cos(a),q*sin(a),gz(q*cos(a),q*sin(a))))
        f=[(j*N+k,(j+1)*N+k,(j+1)*N+(k+1)%N,j*N+(k+1)%N) for j in range(len(R0)-1) for k in range(N)];ob(mesh('gr',v,f),M_)['nm']=nm
    ob_(Rs[:72],'g0',SD('#6a9450'));ob_(Rs[71:],'e1',SD('#a89a72'))
def coins():
    r=random.Random(3) # a path of coins and buttons from the south gate to the clock
    for i in range(150):
        t=i/150;y=-60+t*104;x=5.5*sin(y*.07)+r.uniform(-2.6,2.6);k=r.uniform(.5,1.05);z=gz(x,y);A=acc(x,y).at((x,y,z),r.uniform(0,6))
        if math.hypot(x-POND[0],y-POND[1])<POND[2]+1:continue
        if r.random()<.62:M=GD('#c8923a') if r.random()<.6 else MT('#b0b8b8');A.cyl(M,(0,0,-.1),k,.20,14);A.cyl(M,(0,0,.1),k*.78,.03,14)
        else:M=PN(r.choice(['#d8604a','#2a8a8a','#e8dcc0','#e8b84a','#5a5a9a']));A.cyl(M,(0,0,-.1),k,.22,14);A.cyl(M,(0,0,.12),k*.95,.07,14,k*.8);[A.cyl(PN('#1a1614'),(q*k*.22,u*k*.22,.14),k*.12,.07,6) for q in(-1,1) for u in(-1,1)]
def tower(): # an alarm clock on a pile of books
    A=TWR;r=random.Random(5);z=gz(0,66)-2.;y0=66;BC=['#8a2f2a','#2a5a7a','#d8a030','#3a6a4a','#6a3a6a','#c8602c']
    for k in range(6):
        W,D,H=30-1.8*k+r.uniform(-1,1),23-1.2*k,5.2+r.uniform(-.8,.8);A.at((r.uniform(-1,1),y0,z),r.uniform(-.14,.14));c=WD(BC[k]);pg=FB('#ece2c8');A.box(c,(0,0,.3),(W,D,.6));A.box(c,(0,0,H-.3),(W,D,.6));A.box(pg,(0,.4,H/2),(W-1.4,D-1.2,H-1.2),'xXyY')
        # spine toward us
        N=8
        for i in range(N):a,b=-pi/2+pi*i/N,-pi/2+pi*(i+1)/N;p=lambda q,x:(x,-D/2-1.4*cos(q),H/2+H/2*sin(q));Q(A,c,(0,-cos((a+b)/2),sin((a+b)/2)),p(a,-W/2),p(a,W/2),p(b,W/2),p(b,-W/2))
        for x in(-W*.36,-W*.30,W*.30,W*.36):
            for i in range(N):a,b=-pi/2+pi*i/N,-pi/2+pi*(i+1)/N;p=lambda q,x_:(x_,-D/2-1.52*cos(q),H/2+(H/2+.1)*sin(q));Q(A,GD(),(0,-cos((a+b)/2),sin((a+b)/2)),p(a,x-.35),p(a,x+.35),p(b,x+.35),p(b,x-.35))
        for i in range(5):
            if k==0 and i==2:door(A,(0,-D/2-1.5,.3),0,3.2,4.6,r,0);continue
            wind(A,((i-2)*W*.115,-D/2-1.5,H*.28),0,1.7,2.4,r,0,.8)
        for q in(-1,1):[wind(A,(q*(W/2-.6),y,1.2),q*pi/2,1.8,2.6,r,1,.6) for y in(-6,0,6)]
        for i in range(24):a=r.choice([-1,1]);A.box(FB('#c8b898'),(0,.4,.9+(i%8)*(H-1.8)/8),(W-1.3,D-1.1,.05),'xXy') if i<8 else None
        z+=H
    R0=11.;cz=z+R0+3.6;A.at((0,y0,0));C=PN('#c8302a');G=GD()
    with Sub(A,(0,0,cz),0,pi/2):
        n=48;rev(A,lambda j,i:G if j in(0,1,2) else C,[(R0*.90,5.1),(R0*1.0,5.4),(R0*1.04,4.6),(R0*1.0,4.0),(R0*1.03,2),(R0*1.03,-3),(R0*.9,-4.6),(R0*.5,-5.2),(0,-5.2)][::1],n,inn=1);rev(A,EM('#fff0cc',1.5),[(R0*.92,4.7),(0,4.7)],n,inn=1)
    f=-4.85
    for i in range(60):
        a=2*pi*i/60;b=i%5==0;L=1.5 if b else .6;r1=R0*.86
        with Sub(A,(r1*sin(a),f-.0,cz+r1*cos(a)),0,0,a):A.box(PN('#241c24'),(0,0,-L/2),(.42 if b else .14,.10,L),'y')
    # hands stay out : the engine draws them
    for q in(-1,1):
        with Sub(A,(q*R0*.62,0,cz+R0*.92),0,0,q*.55):A.cyl(MT('#b8bcc0'),(0,0,0),.35,2.2,8);rev(A,G,[(4.6,1.6),(4.7,2.2),(4.2,3.9),(2.8,5.2),(1.0,5.8),(.5,6.1),(.5,6.6),(0,6.7)],24);rev(A,MT('#4a3a2a'),[(0,2.2),(4.5,1.7)],24)
        tubeA(A,G,cv([(q*5.2,-1,cz-R0*.86),(q*7.2,-2,cz-R0*1.12),(q*8.2,-2.6,cz-R0-3.6)],6),[.9,.85,.8,.75,.7,.8,1.1],8)
    A.box(G,(0,0,cz+R0+3.2),(.6,.6,5.4));A.box(G,(0,0,cz+R0+5.6),(2.6,1.0,1.0));tubeA(A,G,[(5.0*cos(t),0,cz+R0*1.18+5.0*sin(t)*1.45) for t in[.0+i*pi/14 for i in range(15)]],.42,7)
    global CLK;CLK=[0,y0+f-.25,cz,R0];lightp((0,y0-14,cz),5200,'#ffe0a8',5.)
    for q in(-1,1):lightp((q*11,y0-18,z-14),2600,'#ffb058',2.)
def anchor():
    A=ANC;x,y=74,112;z=gz(x,y)-9;M=MT('#6a5248');M2=MT('#8a5a40');A.M=Matrix.Translation((x,y,z))@Matrix.Rotation(-.55,4,'Z')@Matrix.Rotation(-.10,4,'X')@Matrix.Rotation(-.26,4,'Y')
    tubeA(A,lambda i,k:M if (i+k)%5 else M2,[(0,0,8*i) for i in range(12)],[4.6,4.2,3.9,3.7,3.5,3.4,3.3,3.2,3.1,3.0,2.9,2.8],10)
    tubeA(A,lambda i,k:M if (i*3+k)%5 else M2,cv([(-34,0,34),(-31,0,18),(-19,0,5),(0,0,0),(19,0,5),(31,0,18),(34,0,34)],18),[1.2,2.2,2.8,3.2,3.6,4,4.3,4.6,4.8,5,4.8,4.6,4.3,4,3.6,3.2,2.8,2.2,1.2],10)
    for q in(-1,1):
        with Sub(A,(q*33,0,26),0,0,q*.25):[Q(A,M2,(0,o,0),(-6,o*1.2,-3),(6,o*1.2,-3),(4,o*1.0,6),(0,o*.6,14),(-4,o*1.0,6)) for o in(-1,1)];[Q(A,M,(u,0,0),(u*6,-1.2,-3),(u*6,1.2,-3),(u*4,1,6),(u*4,-1,6)) for u in(-1,1)];[Q(A,M,(u,0,1),(u*4,-1,6),(u*4,1,6),(0,.6,14),(0,-.6,14)) for u in(-1,1)]
    tubeA(A,WD('#5a4030'),[(-26,0,78),(-13,0,78.6),(0,0,79),(13,0,78.6),(26,0,78)],[2.0,2.6,3,2.6,2.0],8);tubeA(A,M,[(7*cos(t),0,93+7*sin(t)) for t in[2*pi*i/18 for i in range(19)]],1.5,8);p=A.M@V((0,0,99))
    r=random.Random(9)
    for i in range(60):t=r.uniform(4,84);a=r.uniform(0,6.3);A.cyl(SN(r.choice(['#d8d4c4','#c0c4b8'])),(4.*cos(a),4.*sin(a),t),1.0,1.1,6,.4)
    for i in range(5):q=(-15+i*7,3+i%2,z);wind(A,(q[0],-4.6,6.+4*abs(i-2)),0,2.2,3,r,1,1.)  # people live there too
    A.at((0,0,0));L=11.;P=p
    for i in range(34): # the chain, up and up
        zz=P.z+i*8.6;xx=P.x+3.0*sin(i*.35)-i*.5;yy=P.y+i*.3;A.at((xx,yy,zz),(i%2)*pi/2+.3);pts=[]
        for k in range(17):t=2*pi*k/16;pts.append((3.1*cos(t),0,5.7*sin(t)*(1 if abs(sin(t))<.9 else 1)));
        tubeA(A,M if i%3 else M2,pts,1.05,6)
def lines(): # strings of glass floats between the roofs
    r=random.Random(8);E=[(-2.6,52,17),(-2.0,50,19),(-1.3,54,16),(-.6,50,20),(.0,60,28),(.6,50,20),(1.25,54,17),(1.95,50,19),(2.6,52,17)]
    for k in range(len(E)):
        for j in((k+1),(k+3)):
            if j>=len(E):continue
            a,q,z=E[k];b,q2,z2=E[j];p0=V((q*sin(a),q*cos(a),z));p1=V((q2*sin(b),q2*cos(b),z2));L=(p1-p0).length;n=int(L/4.6);s=min(9,L*.10);pt=lambda t:p0.lerp(p1,t)-V((0,0,s*4*t*(1-t)))
            for u in range(n):
                q0,q1=pt(u/n),pt((u+1)/n);A=TWR;A.at((0,0,0));[(A.q(DK(),tuple(q0-d),tuple(q1-d),tuple(q1+d),tuple(q0+d)),A.q(DK(),tuple(q0+d),tuple(q1+d),tuple(q1-d),tuple(q0-d))) for d in(V((0,0,.05)),V((.045,.045,0)))]
                if u:LAN.append([round(v,2) for v in q0]+[(u+k)%4,round(.8+.3*((u*7+k)%3),2)]);u%5==2 and lightp(tuple(q0-V((0,0,2))),700,'#ffb068',.6)
def umbrella(x,y,rz,s,r,cs):
    A=acc(x,y).at((x,y,gz(x,y)),rz);A.cyl(WD('#5a3a28'),(0,0,-1),.32*s,11*s,8,.2*s);n=32
    f=lambda j,i:((8.4*s*sin(j*.36))*(1)*cos(2*pi*i/n),(8.4*s*sin(j*.36))*sin(2*pi*i/n),(3.0+7.6*cos(j*.36)+(.55 if j==4 and i%4==2 else 0))*s)
    for j in range(4):
        for i in range(n):c=FB(cs[(i//4)%2]);P=[f(j,i),f(j,i+1),f(j+1,i+1),f(j+1,i)];P=P[1:] if j==0 else P;Q(A,c,(cos(2*pi*(i+.5)/n),sin(2*pi*(i+.5)/n),1),*P);Q(A,FB('#5a4a4a'),(-cos(2*pi*(i+.5)/n),-sin(2*pi*(i+.5)/n),-1),*[(a,b,c_-.12) for a,b,c_ in P])
    A.cyl(GD(),(0,0,10.6*s),.22*s,1.4*s,6,.04)
    A.box(WD('#8a6240'),(0,-2.6*s,1.9),(8*s,2.4*s,.3));A.box(FB(cs[0]),(0,-3.8*s,1.1),(8*s,.1,1.7),'yY')
    for i in range(18):A.cyl(PN(r.choice(['#e8703a','#f0b030','#e8609a','#c83a4a','#8ae0d0','#8a5ab0'])),(-3.6*s+(i%9)*.88*s,-3.2*s+(i//9)*1.1*s,2.05),.30,r.uniform(.3,.7),7,.18)
    for q in(-1,1):p=A.M@V((q*3.4*s,-3.6*s,5.4*s));LAN.append([round(v,3) for v in p]+[q%4,1.0]);p=A.M@V((q*3.4*s,-4.4*s,4.4*s));lightp(tuple(p),420)
# ---- boat and tackle box, for the engine ; one piece each, far from the others
def boat():
    A=Acc((0,0));RG_.append(A);A.at((RIGX,0,0));L=15.;n=14;m=26;W1,W2=WD('#a8683a'),WD('#8a5230');IN=WD('#b8804a')
    hw=lambda t:3.3*(max(0,1-abs(2*t-1)**2.6))**.62*(1.0 if t>.0 else 0);x=lambda t:(t-.5)*L;sh=lambda t:1.45+1.35*abs(2*t-1)**2.4
    def p(t,a,o=0.):w=hw(t)+o;c=cos(a);s=sin(a);return((w*(abs(c)**.75)*(1 if c>0 else -1)),x(t)*(1+.05*(abs(c))),-.9+(sh(t)+.9)*(1-abs(s)**1.0)**.72*(1) if 0 else -.9+(sh(t)+.9+o*.3)*abs(c)**1.6)
    AN=[pi*i/n for i in range(n+1)]
    for j in range(m):
        t0,t1=(j/m)*.996+.002,((j+1)/m)*.996+.002
        for i in range(n):
            a,b=AN[i],AN[i+1];o0=.10 if i<n/2 else 0;o1=0 if i<n/2 else .10;P=[p(t0,a,.12+o1*0+.10*(i%2)),p(t0,b,.12+.10*(i%2)),p(t1,b,.12+.10*(i%2)),p(t1,a,.12+.10*(i%2))];c=(cos((a+b)/2),0,-abs(sin((a+b)/2)));Q(A,W1 if (i+j//6)%2 else W2,c,*P);Q(A,IN if i%2 else WD('#a8703c'),(-c[0],0,-c[2]),p(t0,a,-.10),p(t0,b,-.10),p(t1,b,-.10),p(t1,a,-.10))
        for q in(0,pi):P=[p(t0,q,-.22),p(t0,q,.36),p(t1,q,.36),p(t1,q,-.22)];up=V((0,0,.18));T=WD('#5a3420');Q(A,T,(0,0,1),*[tuple(V(v)+up) for v in P]);Q(A,T,(cos(q),0,0),P[1],P[2],tuple(V(P[2])+up),tuple(V(P[1])+up));Q(A,T,(-cos(q),0,0),P[0],P[3],tuple(V(P[3])+up),tuple(V(P[0])+up))
        if j%4==2: # ribs
            for i in range(n):a,b=AN[i],AN[i+1];P=[p(t0,a,-.12),p(t0,b,-.12),p(t0+.012,b,-.12),p(t0+.012,a,-.12)];I=[p(t0,a,-.34),p(t0,b,-.34),p(t0+.012,b,-.34),p(t0+.012,a,-.34)];T=WD('#6a4028');c=(-cos((a+b)/2),0,1);Q(A,T,c,*I);Q(A,T,(0,-1,0),P[0],P[1],I[1],I[0]);Q(A,T,(0,1,0),P[3],P[2],I[2],I[3])
    for i in range(9):A.box(WD(['#9a6a40','#8a5a34'][i%2]),((i-4)*.56,0,-.28),(.52,L*.72,.12),'xXyYZ')
    for y,w in((-3.7,2.55),(.2,3.15),(4.1,2.45)):A.box(WD('#8a5230'),(0,y,.92),(2*w,1.5,.22));A.box(WD('#6a4028'),(0,y,.3),(.3,1.0,1.1))
    for q in(-1,1):A.box(MT('#5a5a60'),(q*3.25,1.9,1.75),(.22,.22,.6))
    # rope, bucket, lantern on a pole at the bow
    [A.cyl(FB('#d8c498'),(-1.3,5.4,-.18+i*.15),.75-.02*i,.16,16) for i in range(5)];rev_=lambda *a,**k:rev(A,*a,**k)
    with Sub(A,(1.5,-1.9,-.2)):rev(A,MT('#8aa0a8'),[(.55,0),(.80,1.3),(.84,1.35),(.76,1.35),(.5,.1),(0,.1)],20)
    A.cyl(WD('#5a3420'),(0,6.9,1.9),.10,4.2,8,.08);A.box(GD(),(0,6.5,6.1),(.10,.9,.10));A.box(EM('#ffc868',6),(0,6.1,5.45),(.42,.42,.6));[A.box(GD(),(0,6.1,z),(.62,.62,.1)) for z in(5.1,5.8)];LPS.append(((RIGX,5.4,5.2),240,'#ffb868',.4))
    # oars resting
    for q in(-1,1):tubeA(A,WD('#c8945a'),[(q*3.4,2.0,2.0),(q*8.2,-1.2,.7)],[.12,.12],7);tubeA(A,WD('#c8945a'),[(q*3.4,2.0,2.0),(q*.9,3.7,2.7)],[.12,.10],7);tubeA(A,WD('#d8504a'),[(q*8.2,-1.2,.7),(q*9.0,-1.75,.45),(q*10.2,-2.55,.0)],[.12,.42,.36],8,.25)
def tackle():
    A=Acc((0,0));RG_.append(A);A.at((RIGX+60,0,0));M=PN('#2a7a6a');W=WD('#c8985a');A.box(M,(0,0,.1),(3.4,2.0,.12));[A.box(M,(q*1.7,0,.55),(.10,2.0,.95)) for q in(-1,1)];[A.box(M,(0,q*1.0,.55),(3.4,.10,.95)) for q in(-1,1)];[A.box(W,(-1.7+i*.68,0,.5),(.05,1.95,.8)) for i in range(1,5)];A.box(W,(0,0,.5),(3.35,.05,.8))
    with Sub(A,(0,1.0,1.02),0,-1.25):A.box(M,(0,1.0,.05),(3.4,2.0,.12));[A.box(M,(q*1.7,1.0,.2),(.1,2.0,.3)) for q in(-1,1)]
    A.box(GD(),(0,-1.06,.8),(.5,.08,.35))
def weld(o):
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.004);bm.normal_update()
    sh=[e for e in bm.edges if len(e.link_faces)!=2 or e.link_faces[0].normal.dot(e.link_faces[1].normal)<.80]
    bmesh.ops.split_edges(bm,edges=sh);bm.to_mesh(o.data);bm.free()
RG_=[]
def build():
    global GRS,TWR,ANC,EMS
    reset();FM_.clear();R.seed(8);r=random.Random(12);LPS.clear();LAN.clear();RG_.clear();GRS=Acc((0,0));TWR=Acc((0,0));ANC=Acc((0,0));KL=[Acc((0,0)) for _ in range(8)]
    ground();coins();tower();anchor();lines()
    def put(k,x,y,z,rz,s,lod,r):
        A=acc(x,y);A.M=Matrix.Translation((x,y,z))@Matrix.Rotation(rz,4,'Z')@Matrix.Rotation(r.uniform(-.05,.05),4,'Y')@Matrix.Scale(s,4);return KIND[k](A,r,lod)
    seq=[0,1,5,3,2,6,4,7,0,8,1,2,3,0,5,4,7,6];n=17
    for i in range(n):
        a=-2.72+5.44*i/(n-1)
        if abs(a)<.27:continue
        q=51.5+1.4*sin(i*2);x,y=q*sin(a),q*cos(a);put(seq[i],x,y,gz(x,y)-.2,-a+r.uniform(-.06,.06),.98,0,r)
        b=a+.17;x,y=(q-6)*sin(b),(q-6)*cos(b);i%3==0 and lampp(x,y,gz(x,y),-b)
    for i in range(19):
        a=-2.75+5.5*i/18
        if abs(a)<.20:continue
        q=78+1.6*sin(i*3);x,y=q*sin(a),q*cos(a);put([2,0,4,1,7,3,8,0,5,2,1,6,0,3,4,2,7,1,5][i],x,y,gz(x,y)-.4,-a+r.uniform(-.1,.1),1.25,1,r);lightp((x*.88,y*.88,gz(x,y)+5),1300,'#ffa858',1.)
    for i in range(20):
        a=-2.7+5.4*i/19
        if abs(a)<.16:continue
        q=108+3*sin(i*3);x,y=q*sin(a),q*cos(a);put([0,2,1,3,4,2,0,7,5,1,2,0,3,4,1,2,0,5,7,1][i],x,y,gz(x,y)-.6,-a+r.uniform(-.15,.15),1.75,2,r)
    for a,q in((-1.9,38),(-.62,37),(.62,37),(1.9,38),(2.6,40),(-2.6,40)):x,y=q*sin(a),q*cos(a);lampp(x,y,gz(x,y),-a)
    umbrella(-31,24,.6,1.,r,['#d8352a','#f4ead0']);umbrella(33,18,-.75,1.1,r,['#2a8a9a','#f4ead0']);umbrella(30,-20,-1.6,.95,r,['#e8a030','#f4ead0'])
    r2=random.Random(31)
    for i in range(46):
        a=r2.uniform(0,2*pi);q=r2.choice([r2.uniform(40,46),r2.uniform(60,70),r2.uniform(88,99)]);x,y=q*cos(a),q*sin(a)
        if abs(x)<8 or math.hypot(x-POND[0],y-POND[1])<14:continue
        (coral if i%3 else fan)(x,y,r2.uniform(.7,1.15)*(1 if q<50 else 1.5),*([r2] if i%3==0 else [r2,0 if q<50 else 1]))
    for i in range(420): # the forest of kelp : near the opening, behind the houses, on the hills
        a=r2.uniform(0,2*pi);k=r2.random();q=r2.uniform(63,70) if k<.2 else r2.uniform(90,100) if k<.4 else r2.uniform(122,260);x,y=q*cos(a),q*sin(a)
        if abs(x)<9 and y<0 or (y>0 and abs(x)<20 and q<110):continue
        kelp(x,y,r2.uniform(9,17) if q<75 else r2.uniform(18,34) if q<105 else r2.uniform(34,86),r2,KL[int(a/(2*pi)*8)%8],0 if q<105 else 1)
    for i in range(26): # reeds by the pond
        a=r2.uniform(0,6.28);x,y=POND[0]+(POND[2]+.9)*cos(a),POND[1]+(POND[2]+.9)/1.15*sin(a)
        if x>POND[0]+3 and abs(y-POND[1])<7:continue
        kelp(x,y,r2.uniform(2.5,5),r2,KL[0])
    grass();boat();tackle()
    o0=set(bpy.data.objects);[a.flush() for a in list(ACS.values())+RG_];[weld(o) for o in bpy.data.objects if o not in o0]
    for nm,a in(('t0',TWR),('g2',GRS),('a0',ANC),*[('k%d'%i,k) for i,k in enumerate(KL)]):
        o0=set(bpy.data.objects);a.flush();[(o.__setitem__('nm',nm),nm[0] in 'ta' and weld(o)) for o in bpy.data.objects if o not in o0]
    json.dump(dict(clk=CLK),open(sys.argv[2]+'/info.json','w'));json.dump(LAN,open(sys.argv[2]+'/lan.json','w'))
    EMS=[(m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in bpy.data.materials if m.use_nodes and m.name.startswith('emit')]
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v*.12
    world(elev=38,rot=-130,strength=.95,sune=4.2,ang=2.5,sunc='#ffe0a0',top='#4a9ab0',mid='#a8d8b8',low='#ffe0a0')
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
    world(elev=58,rot=-122,strength=.40,sune=1.0,ang=3,sunc='#8adcf0',top='#1a6a80',mid='#1a4a70',low='#3a3a7a')
    print('lampes',len(LPS),'lanternes',len(LAN),flush=True)
    for p,e,c,rr in LPS:l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=rr;o=bpy.data.objects.new('p',l);o.location=p;s.collection.objects.link(o)
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
