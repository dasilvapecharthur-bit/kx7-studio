# "The Bell" : a white town on the back of something. bell tower, terraces, domes, stairs, jetties of cloud boats
import sys
_z=open("/home/claude/bl/city6.py").read();_i=_z.index("ORG={");_j=_z.index("EMW=");_h=_z[:_i]
exec(_h[:_h.index("import numpy as np\ndef chunk")].replace("dict(b=9,t=9,l=9,p=22).get(c[0],3.6)","dict(r=.62,b=.60,n=2.6,m=4.6,f=8,w=14).get(c[0],3.6)").replace("o.name=='chpit'","o.name=='chra'"));import numpy as np
exec(_z[_z.index("class Acc:"):_j])
S1=lambda x:(lambda k:k*k*(3-2*k))(max(0,min(1,x)))
RG=[(27,0),(46,-7),(64,-15),(83,-24),(103,-34),(124,-45),(146,-57)] # inner radius of each terrace, its height
def H(r):
    h=0
    for a,z in RG:
        if r>=a:h=z
    return h
BZ=46. # floor of the belfry
def chunk(P):
    x,y,z=P[:,0].mean(),P[:,1].mean(),P[:,2].mean();r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8
    if x>350:return 'ra'
    if r<11.5 and z>BZ-1.5 and z<BZ+17:return 'b0'
    return 'n%d'%(a//2) if r<46 else 'm%d'%a if r<92 else 'f%d'%a if r<175 else 'w%d'%(a//2)
ACS={}
def acc(x,y,b=0):
    r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8;k=(0 if r<46 else 1 if r<92 else 2 if r<175 else 3,a)
    if k not in ACS:ACS[k]=Acc((0,0))
    return ACS[k]
def Q(A,m,out,*P):
    a,b,c=V(P[0]),V(P[1]),V(P[2]);n=(b-a).cross(c-a);A.q(m,*(P if n.dot(V(out))>=0 else P[::-1]))
PT=lambda c:mat(c,'plaster',var=0);WD=lambda c='#5a3a24':mat(c,'wood',var=0);SN=lambda c='#cfc4b0':mat(c,'stone',var=0);PN=lambda c:mat(c,'paint',var=0);FB=lambda c:mat(c,'fabric',var=0);EM=lambda c,s:mat(c,'emit',s=s);MT=lambda c='#4a4038':mat(c,'metal',var=0);GD=lambda c='#d8a03c':mat(c,'gold',var=0)
WALL=['#f6f0e2']*5+['#f2e6d0','#fbf6ea','#efe2cc','#f0d8c0','#e6eae4','#f4dcc8'];TEAL=['#2f8a86','#3a9a94','#2a7a80','#4aa8a0','#5a8fb0'];COP=['#5aa898','#4a9a8c','#6ab4a2'];DOOR=['#2f7f8a','#3a6aa8','#d8703a','#c8903a','#4a8a6a','#7a5aa0'];LIT=['#ffbe6a','#ffaa50','#ffd08a'];FLO=['#e85a9a','#f08ab8','#d8487a','#f0b030','#f4f0e6','#c85ad0']
def arcQ(A,m,x,y,z,w,h,n=7,out=(0,-1,0)): # flat arched panel facing -y
    P=[(x-w/2,y,z),(x+w/2,y,z)]+[(x+w/2*cos(a),y,z+h-w/2+w/2*sin(a)) for a in[pi*i/n for i in range(n+1)]];Q(A,m,out,*P)
def arcF(A,m,x,y,z,w,h,t=.28,d=.3,n=7): # its frame
    A.box(m,(x-w/2-t/2,y,z+(h-w/2)/2),(t,d,h-w/2),'xXy');A.box(m,(x+w/2+t/2,y,z+(h-w/2)/2),(t,d,h-w/2),'xXy');c=z+h-w/2
    for i in range(n):
        a,b=pi*i/n,pi*(i+1)/n;r0=w/2;r1=w/2+t;p=lambda r,a,yy:(x+r*cos(a),yy,c+r*sin(a));Q(A,m,(0,-1,0),p(r0,a,y-d/2),p(r1,a,y-d/2),p(r1,b,y-d/2),p(r0,b,y-d/2));Q(A,m,(cos(a),0,sin(a)),p(r1,a,y-d/2),p(r1,b,y-d/2),p(r1,b,y+d/2),p(r1,a,y+d/2))
def dome(A,m,x,y,z,r,h=None,n=16,k=5,rib=None):
    h=h or r;f=lambda j,i:(x+r*cos(j*pi/2/k)*cos(i*2*pi/n),y+r*cos(j*pi/2/k)*sin(i*2*pi/n),z+h*sin(j*pi/2/k))
    for j in range(k):
        for i in range(n):P=[f(j,i),f(j,i+1),f(j+1,i+1),f(j+1,i)];A.q(m if not rib or i%4 else rib,*(P if j<k-1 else P[:3]))
def flowers(A,x,y,z,s,r,n=9):
    for i in range(n):a=r.uniform(0,6.3);q=r.uniform(0,s);c=FB(r.choice(['#3f8a4a','#5aa050','#4a9458'])) if i%3==0 else FB(r.choice(FLO));k=r.uniform(.28,.5)*s*.8;A.cyl(c,(x+q*cos(a),y+q*sin(a)*.6,z+r.uniform(-.3,.4)*s),k,k*1.1,6,k*.45)
def bougain(A,x,y,z,w,r,c=None):
    c=c or r.choice(FLO[:3]);n=int(w*5)
    for i in range(n):
        u=r.uniform(-.5,.5);d=abs(r.gauss(0,.5));k=r.uniform(.22,.44);A.cyl(FB('#4a8a4a' if r.random()<.28 else c),(x+u*w,y-.25-r.random()*.45,z-d*2.0*(1.2-abs(u))),k,k*1.0,5,k*.4)
def cube(x,y,z,rz,w,d,h,r,lod,door=False,top='flat',col=None):
    A=acc(x,y);A.at((x,y,z),rz);wall=PT(col or r.choice(WALL));y0=-d/2;tc=PN(r.choice(DOOR))
    A.box(wall,(0,0,h/2-3),(w,d,h+6),'xXyY');t=.42
    if lod<2:
        A.box(wall,(0,0,h),(w,d,.1),'Z');[A.box(wall,(e*(w/2-t/2),0,h+.35),(t,d,.8),'xXyYZ') for e in(-1,1)];[A.box(wall,(0,e*(d/2-t/2),h+.35),(w,t,.8),'xXyYZ') for e in(-1,1)]
    else:A.box(wall,(0,0,h),(w,d,.1),'Z')
    n=max(1,int(w/3.6));fl=max(1,int(h/6.6))
    for f in range(fl):
        zz=1.9+f*6.6
        for i in range(n):
            X=(i-(n-1)/2)*w/n
            if f==0 and door and i==n//2:
                arcQ(A,tc,X,y0-.06,0,2.7,5.4);
                if lod<2:arcF(A,SN('#d8ccb4'),X,y0-.10,0,2.7,5.4);A.box(SN('#d8ccb4'),(X,y0-.8,.1),(3.8,1.6,.4),'xXyZ')
                if lod<1:
                    [A.box(WD('#4a3020'),(X+q*.68,y0-.12,2.4),(.08,.08,4.6),'y') for q in(-1,0,1)];A.cyl(GD(),(X+.8,y0-.3,2.4),.13,.2,8);A.box(EM('#ffb85a',9),(X+2.3,y0-.7,5.0),(.5,.5,.75));A.box(MT(),(X+2.3,y0-.7,5.5),(.75,.75,.16));A.box(MT(),(X+2.3,y0-.35,5.65),(.12,.8,.12))
                    if r.random()<.7:[(A.cyl(PN(r.choice(['#c8643a','#2f7f8a','#e0b050'])),(X+q*2.2,y0-1.0,0),.55,.9,10,.72),flowers(A,X+q*2.2,y0-1.0,1.35,.8,r,10)) for q in(-1,1)]
                    if r.random()<.6:bougain(A,X,y0-.1,6.6,w*.7,r)
                continue
            if r.random()<.16:continue
            lit=r.random()<.60;g=EM(r.choice(LIT),r.choice([1.1,1.7,2.4])) if lit else mat('#234a5c','paint',r=.08,var=0);ww=min(1.9,w/n*.5);hh=3.2;arcQ(A,g,X,y0-.05,zz,ww,hh,5)
            if lod<2:arcF(A,SN('#e4d8c0') if lod else wall,X,y0-.10,zz,ww,hh,.24,.34,5);A.box(SN('#d8ccb4'),(X,y0-.35,zz-.15),(ww+.9,.7,.24))
            if lod<1:
                A.box(tc,(X,y0-.12,zz+1.4),(.11,.1,2.9),'xXy');A.box(tc,(X,y0-.12,zz+1.5),(ww,.1,.11),'yZz')
                if r.random()<.65:[A.box(tc,(X+e*(ww*.5+ww*.36+.12),y0-.16,zz+1.25),(ww*.6,.14,2.5)) for e in(-1,1)]
                if r.random()<.5:A.box(WD('#8a5a34'),(X,y0-.7,zz-.2),(ww+.7,.8,.5));[flowers(A,X+q*ww*.4,y0-.75,zz+.2,.55,r,4) for q in(-1,0,1)]
    for e in(-1,1): # sides
        if lod<2:
            for f in range(fl):
                for q in(-.25,.25):
                    if r.random()<.45:zz=3.3+f*6.6;m=EM(r.choice(LIT),1.6) if r.random()<.5 else mat('#234a5c','paint',r=.08,var=0);Q(A,m,(e,0,0),(e*(w/2+.04),q*d-.75,zz-1.2),(e*(w/2+.04),q*d+.75,zz-1.2),(e*(w/2+.04),q*d+.75,zz+1.2),(e*(w/2+.04),q*d-.75,zz+1.2));[A.box(SN('#e4d8c0'),(e*(w/2+.08),q*d+u*.85,zz),(.3,.2,2.6),'xXyY') for u in(-1,1)]
    if top=='dome':
        c=PN(r.choice(COP+TEAL[:3]));R_=min(w,d)*.42;A.cyl(wall,(0,0,h),R_*1.06,1.5,16,None,0);dome(A,c,0,0,h+1.5,R_,R_*1.05,16 if lod<2 else 10,5 if lod<2 else 3,PN('#e8d8b0') if lod<1 else None);A.cyl(GD(),(0,0,h+1.4+R_*1.05),.16,1.2,6,.05);A.cyl(GD(),(0,0,h+2.2+R_*1.05),.34,.4,8,.2)
    elif top=='flat' and lod<2:
        k=r.random()
        if k<.30: # washing line
            for q in(-1,1):A.box(WD('#7a5a3a'),(q*w*.38,0,h+1.8),(.2,.2,3.6),'xXyY')
            for i in range(5):X=-w*.32+i*w*.16;c=FB(r.choice(['#f4efe4','#e8a03a','#3a8a94','#d86a6a','#f0d8a0','#5a7ab8']));P=[(X-.6,0,h+3.4),(X+.6,0,h+3.4),(X+.65,-.25,h+1.6),(X-.55,-.2,h+1.7)];A.q(c,*P);A.q(c,*P[::-1])
        elif k<.55: # pergola
            for q in(-1,1):[A.box(WD('#8a6a48'),(q*w*.34,u*d*.3,h+1.7),(.28,.28,3.4),'xXyY') for u in(-1,1)]
            [A.box(WD('#9a7a54'),(0,-d*.34+i*d*.17,h+3.5),(w*.86,.2,.24)) for i in range(5)];[bougain(A,-w*.3+i*w*.2,-d*.2+r.random()*d*.3,h+4.0,2.4,r) for i in range(4)]
        elif k<.75:[(A.cyl(PN(r.choice(['#c8643a','#e0b050','#2f7f8a'])),(r.uniform(-.36,.36)*w,r.uniform(-.3,.3)*d,h),.5,.8,8,.65),) for i in range(4)];A.box(wall,(w*.25,d*.2,h+1.2),(1.5,1.5,2.4));A.box(SN('#c8b89a'),(w*.25,d*.2,h+2.5),(1.9,1.9,.3))
        else:A.box(wall,(-w*.2,d*.15,h+1.6),(w*.4,d*.45,3.2),'xXyYZ')
def home(x,y,z,rz,r,lod):
    w=r.uniform(8.5,12.5);d=r.uniform(8,10.5);k=r.random();c=r.choice(WALL);h=r.choice([7.4,7.4,13.6,13.6,14.2])
    cube(x,y,z,rz,w,d,h,r,lod,True,'dome' if k<.24 and h<8 or k<.12 else 'none' if k>.62 else 'flat',c)
    if k>.62: # a smaller cube on top, set back
        w2,d2=w*r.uniform(.5,.68),d*.62;ox=r.choice([-1,1])*(w-w2)/2*.8;oy=(d-d2)/2*.7;X=x+ox*cos(rz)-oy*sin(rz);Y=y+ox*sin(rz)+oy*cos(rz);cube(X,Y,z+h,rz,w2,d2,r.choice([5.2,6.2]),r,lod,False,'dome' if r.random()<.55 else 'flat',c);A=acc(x,y).at((x,y,z+h),rz)
        if lod<2:t=.42;W=PT(c);[A.box(W,(e*(w/2-t/2),0,.35),(t,d,.8),'xXyYZ') for e in(-1,1)];A.box(W,(0,-(d/2-t/2),.35),(w,t,.8),'xXyYZ')
    if lod<1 and r.random()<.5: # outside stairs
        A=acc(x,y).at((x,y,z),rz);W=PT(c);e=r.choice([-1,1])
        for i in range(8):A.box(W,(e*(w/2+.9),-d/2+1.0+i*.9,(i+1)*.42),(1.8,.95,(i+1)*.84),'xXyZ')
def lamp(x,y,z,s=1,k=9):
    A=acc(x,y).at((x,y,z));A.cyl(MT('#2f4a4c'),(0,0,0),.42*s,.5*s,8,.30*s);A.cyl(MT('#2f4a4c'),(0,0,.4*s),.13*s,5.0*s,8,.10*s);A.box(EM('#ffb85a',k),(0,0,5.9*s),(.7*s,.7*s,.95*s));A.box(MT('#2f4a4c'),(0,0,6.5*s),(1.05*s,1.05*s,.18*s));A.cyl(MT('#2f4a4c'),(0,0,6.6*s),.42*s,.5*s,6,.05)
def tree(x,y,z,s,r,k=0):
    A=acc(x,y).at((x,y,z),r.uniform(0,6));A.cyl(WD('#7a5a3c'),(0,0,-1),.42*s,(5.0 if not k else 2.2)*s,7,.26*s,0)
    if k:[A.cyl(FB(['#3a7a58','#468a62','#31694c'][i%3]),(0,0,(1.0+i*2.1)*s),(1.25-.18*i)*s,2.7*s,8,(.9-.2*i)*s) for i in range(4)];A.cyl(FB('#3a7a58'),(0,0,9.4*s),.62*s,2.0*s,7,.05)
    else:
        G=r.choice([['#6a9a5a','#7cab64','#5a8a50'],['#e08ab0','#f0a8c4','#d0709c'],['#e8a84a','#f0bc60','#d8923a']])
        for i,(a,b,c,q) in enumerate(((0,0,5.2,2.3),(1.6,.5,4.6,1.6),(-1.5,.6,4.8,1.6),(.2,-1.5,4.5,1.7),(.1,.5,6.7,1.5))):
            m=FB(G[i%3]);R0=q*s;f=lambda t,p:(a*s+R0*cos(t)*cos(p),b*s+R0*cos(t)*sin(p),c*s+R0*sin(t)*.85)
            for la in range(5):
                for lo in range(9):t0,t1=-pi/2+la*pi/5,-pi/2+(la+1)*pi/5;p0,p1=lo*2*pi/9,(lo+1)*2*pi/9;ps=[f(t0,p0),f(t0,p1),f(t1,p1),f(t1,p0)];A.q(m,*(ps[1:] if la==0 else ps[:3] if la==4 else ps))
SA=[k*pi/4+pi/8*0-pi/2 for k in range(8)] # streets that climb to the tower
def nearst(a,r,w=4.2):return min(abs(math.atan2(sin(a-s),cos(a-s))) for s in SA)*r<w
def ground():
    N=128
    for i,(r0,z) in enumerate(RG):
        r1=RG[i+1][0] if i<len(RG)-1 else 160;z1=RG[i+1][1] if i<len(RG)-1 else -150;r00=0 if i==0 else r0
        for k in range(N):
            a,b=2*pi*k/N,2*pi*(k+1)/N;am=(a+b)/2;c=lambda r,a:(r*cos(a),r*sin(a));m=SN(['#cfc2aa','#d8ccb4','#c6b89e'][(k*7+i)%3])
            for q in range(3 if i else 7):
                s0=r00+(r1-r00)*q/(3 if i else 7);s1=r00+(r1-r00)*(q+1)/(3 if i else 7);A=acc((s0+s1)/2*cos(am),(s0+s1)/2*sin(am)).at((0,0,0));P=[(*c(s0,a),z),(*c(s1,a),z),(*c(s1,b),z),(*c(s0,b),z)];A.q(SN(['#cfc2aa','#d8ccb4','#c6b89e','#d2c6b0'][(k*7+i+q*5)%4]),*(P if s0>0 else P[1:3]+[(0,0,z)] if 0 else [P[0],P[1],P[2]] if s0==0 else P))
            if i==len(RG)-1:continue
            A=acc(r1*cos(am),r1*sin(am)).at((0,0,0));ww=PT('#efe6d4') if k%2 else PT('#e8dcc6');A.q(ww,(*c(r1,a),z1-1),(*c(r1,b),z1-1),(*c(r1,b),z),(*c(r1,a),z))
            if not nearst(am,r1,4.5): # parapet and arches of the terrace wall
                A.at((r1*cos(am),r1*sin(am),z),am);L=2*pi*r1/N;A.box(PT('#f6f0e2'),(-.3,0,.55),(.6,L+.05,1.1),'xXyYZ')
                if k%4==0 and i<4:
                    A.at((r1*cos(am),r1*sin(am),z1),am+pi/2);arcQ(A,mat('#3a5a64','paint',r=.4,var=0) if k%8 else EM('#ffb060',.9),0,-.06,0,3.0,(z-z1)*.72);arcF(A,SN('#d8ccb4'),0,-.1,0,3.0,(z-z1)*.72,.35,.4)
        if i<len(RG)-1: # stairs down
            for s in SA:
                n=int((z-z1)/.62);run=1.05
                for q in range(n):
                    rr=r1+q*run;zz=z-(q+1)*(z-z1)/n;A=acc(rr*cos(s),rr*sin(s)).at((rr*cos(s),rr*sin(s),zz),s);A.box(SN('#e0d6c0' if q%2 else '#d4c8b0'),(run/2,0,(z-z1)/n/2-2),(run,7.6,(z-z1)/n+4),'XZ');A.box(PT('#f6f0e2'),(run/2,4.1,.9),(run+.02,.7,2.0),'yYXZ');A.box(PT('#f6f0e2'),(run/2,-4.1,.9),(run+.02,.7,2.0),'yYXZ')
def cliff(): # rock under the town
    N=96;prof=[(160,-57),(163,-62),(158,-70),(166,-80),(172,-92),(180,-108),(192,-126)]
    f=lambda j,k:(lambda r,z,a:((r+7*noise.noise(V((cos(a)*4,sin(a)*4,z*.06)))+3*noise.noise(V((cos(a)*13,sin(a)*13,z*.2))))*cos(a),(r+7*noise.noise(V((cos(a)*4,sin(a)*4,z*.06)))+3*noise.noise(V((cos(a)*13,sin(a)*13,z*.2))))*sin(a),z))(*prof[j],2*pi*(k%N)/N)
    for j in range(len(prof)-1):
        for k in range(N):P=[f(j,k),f(j+1,k),f(j+1,k+1),f(j,k+1)];A=acc(P[0][0]*1.05,P[0][1]*1.05).at((0,0,0));A.q(SN(['#8a9088','#7c857e','#959a90'][(k*5+j*3)%3]) if (k+j*3)%7 else FB('#6a8a5a'),*P)
def tower():
    A=acc(5,5).at((0,0,0));W=PT('#f8f3e8');St=SN('#ddd0b8');h=BZ;w=15
    for q in range(5):z0=q*h/5;ww=w+ (1.6-.32*q);A.box(W if q%2==0 else PT('#f2ebdc'),(0,0,z0+h/10),(ww,ww,h/5),'xXyYZ');A.box(St,(0,0,z0+h/5-.35),(ww+.9,ww+.9,.7))
    for e in(-1,1):
        for q in(-1,1):
            for i in range(20):A.box(St,(e*(w/2+.75-.03*i),q*(w/2+.75-.03*i),1.0+i*2.25),(1.5 if i%2 else 1.1,1.5 if i%2 else 1.1,1.9))
    for k in range(4):
        A.at((0,0,0),k*pi/2);y=-w/2-.85
        if k==0:arcQ(A,PN('#2f7f8a'),0,y-.1,0,4.4,8.0);arcF(A,St,0,y-.2,0,4.4,8.0,.6,.7,9);[A.box(WD('#3a2a20'),(q*1.0,y-.18,3.4),(.12,.12,6.2),'y') for q in(-1,0,1)];[A.box(St,(0,y-1-q*.9,.7-q*.35),(7-.0*q,1.0,.4+.0*q)) for q in range(2)]
        arcQ(A,EM('#ffc070',1.8),0,y+.2,14,2.2,5.0);arcF(A,St,0,y+.15,14,2.2,5.0,.4,.5)
        # great clock-like rose with the marks of the nights
        A.box(St,(0,y+.45,29.5),(8.8,.5,8.8),'xXyYzZ')
        for i in range(24):a=2*pi*i/24;b=2*pi*(i+1)/24;p=lambda r,a,yy:(r*cos(a),yy,29.5+r*sin(a));Q(A,PN('#2f8a86') if i%2 else PN('#e8dcc0'),(0,-1,0),p(1.4,a,y+.12),p(3.9,a,y+.12),p(3.9,b,y+.12),p(1.4,b,y+.12));Q(A,GD(),(0,-1,0),p(0,0,y+.1),p(1.5,a,y+.1),p(1.5,b,y+.1))
        for q in(-1,1):arcQ(A,mat('#234a5c','paint',r=.08,var=0),q*4.6,y+.5,38.4,1.5,4.2);arcF(A,St,q*4.6,y+.42,38.4,1.5,4.2,.3,.4)
def belfry(): # seen from very near : bevelled pieces
    g=E((0,0,BZ));r=random.Random(12);St=lambda:SN(r.choice(['#d8ccb6','#cabd a4'.replace(' ',''),'#e0d6c2','#c4b69c']))
    # floor : worn stones round, planks in the middle
    for i in range(10):
        for j in range(10):
            x,y=-6.75+i*1.5,-6.75+j*1.5
            if abs(x)<4.4 and abs(y)<4.4:continue
            box((x,y,-.2),(1.46,1.46,.42),St(),.06,(r.uniform(-.008,.008),r.uniform(-.008,.008),0),g)
    for i in range(12):
        for j in range(2):box((-4.13+i*.75,-2.25+j*4.5+(i%3)*.0,-.18),(.71,4.44,.38),WD(r.choice(['#8a6240','#7a5434','#966c48','#6c4a30'])),.04,(0,r.uniform(-.006,.006),0),g)
    # four corner pillars and arches
    for e in(-1,1):
        for q in(-1,1):
            for k in range(9):s=2.6 if k%2 else 2.45;box((e*6.35,q*6.35,.62+k*1.24),(s,s,1.2),St(),.10,(0,0,r.uniform(-.01,.01)),g)
            box((e*6.35,q*6.35,.2),(3.0,3.0,.5),St(),.10,par=g);box((e*6.35,q*6.35,9.6),(3.1,3.1,.5),St(),.10,par=g)
    for k in range(4):
        h=E((0,0,0),(0,0,k*pi/2),g);n=11
        for i in range(n):a=pi*(i+.5)/n;box((4.75*cos(a),-6.5,6.6+4.1*sin(a)),(1.5,2.0,1.45),St(),.09,(0,-a+pi/2,0),h)
        for i in range(8):box((-6.3+i*1.8,-6.6,11.7),(1.76,2.0,1.6),St(),.09,par=h)
        for i in range(6):[box((q*(5.0+(5-i)*.0),-6.6,9.6+.0),(1.2,1.6,1.8),St(),.08,par=h) for q in(-1,1)] if i==0 else None
        box((0,-7.05,.45),(9.8,.9,.34),SN('#e6dcc8'),.08,par=h);[cyl((-3.9+i*1.3,-7.0,-.0+.2),.30,.22,.55,SN('#d8ccb6'),par=h,n=12) for i in range(7)] # low sill to sit on
        box((0,-6.7,12.9),(17.0,2.6,.8),SN('#e6dcc8'),.12,par=h)
        for i in range(11):box((-7.5+i*1.5,-7.85,12.35),(.6,.8,.5),SN('#cabda4'),.06,par=h)
    # beams, wheel, bell frame
    W_=WD('#5a3c26');[box((e*4.6,0,11.6),(1.0,14,1.1),W_,.10,par=g) for e in(-1,1)];[box((0,e*4.6,10.7),(14,1.0,1.0),W_,.10,par=g) for e in(-1,1)];[box((e*2.0,0,12.6),(.7,14,.8),WD('#6a4a30'),.08,par=g) for e in(-1,1)]
    for e in(-1,1):
        box((e*3.9,0,9.7),(.9,1.6,1.4),MT('#5a4a3a'),.10,par=g);[box((e*4.6,q*2.6,9.4),(.55,.55,4.8),W_,.06,(q*.75,0,0),g) for q in(-1,1)]
    box((0,0,14.2),(13.6,13.6,.5),WD('#8a6a4a'),.05,par=g)
    [box((-6.2+i*1.55,0,13.85),(.5,13.4,.4),WD('#4a3020'),.05,par=g) for i in range(9)]
    # years of nights : chalk marks on the inside of the pillars
    ch=PN('#f8f6f0');CK=PN('#5a6a6c')
    for e,q in((-1,1),(1,1)):
        box((e*4.98,q*6.35,4.4),(.12,2.2,5.6),CK,.02,par=g);box((e*6.35,q*4.98,4.4),(2.2,.12,5.6),CK,.02,par=g)
        for i in range(9):
            for j in range(4):
                for t in range(5):
                    y=q*6.35-.85+j*.46+t*.075;z=6.75-i*.58
                    if t<4:box((e*4.90,y,z),(.03,.022,.36),ch,.0,par=g,seg=1);box((e*6.35-.85+j*.46+t*.075,q*4.90,z),(.022,.03,.36),ch,.0,par=g,seg=1)
                    else:box((e*4.90,q*6.35-.85+j*.46+.11,z),(.03,.34,.028),ch,.0,(.6,0,0),g,1);box((e*6.35-.85+j*.46+.11,q*4.90,z),(.34,.03,.028),ch,.0,(0,.6,0),g,1)
    # life of a bell ringer : chair, crate, lantern, tools, plants, blanket, ladder
    c=E((4.4,3.6,0),(0,0,-.7),g);[box((x,y,.75),(.18,.18,1.5),WD('#7a4e2c'),.04,par=c) for x in(-.7,.7) for y in(-.6,.6)];box((0,0,1.55),(1.75,1.5,.18),WD('#9a6a3c'),.05,par=c);[box((x,.62,2.7),(.18,.16,2.4),WD('#7a4e2c'),.04,par=c) for x in(-.7,.7)];[box((0,.62,2.3+i*.55),(1.4,.10,.34),WD('#9a6a3c'),.04,par=c) for i in range(3)];box((0,.0,1.70),(1.5,1.3,.16),FB('#3a918e'),.07,par=c);box((0,.50,2.6),(1.5,.14,1.3),FB('#e8b84a'),.06,(-.08,0,0),c)
    b=E((-4.5,4.2,0),(0,0,.3),g);box((0,0,.8),(1.9,1.4,1.6),WD('#8a6240'),.06,par=b);[box((0,-.74,.4+i*.55),(1.95,.08,.42),WD('#a87c50'),.03,par=b) for i in range(3)];cyl((-.3,0,1.95),.30,.26,.55,PN('#c8643a'),(pi,0,0),b,18);cyl((.5,.1,1.85),.22,.2,.4,PN('#e8dcc0'),(pi,0,0),b,16);tor((.75,.1,1.85),.14,.05,PN('#e8dcc0'),(pi/2,0,0),b)
    for x,y,z,s in((-4.9,-4.6,0,1.),(5.0,-3.9,0,.85)):l=E((x,y,z),(0,0,.4),g,s);cyl((0,0,.12),.5,.5,.24,GD(),par=l,n=20);box((0,0,.85),(.62,.62,1.2),EM('#ffb050',11),.10,par=l);[box((q*.36,w*.36,.85),(.09,.09,1.3),GD(),.02,par=l) for q in(-1,1) for w in(-1,1)];cyl((0,0,1.6),.5,.22,.35,GD(),par=l,n=20);tor((0,0,2.0),.26,.05,GD(),(pi/2,0,0),l)
    d=E((5.2,5.2,0),(0,0,0),g);[box((-3.2+q*.0+x*.55,-.0,4.4),(.14,.14,9.4),WD('#7a5434'),.03,(.10,0,0),d) for x in(-1,1)];[box((-3.2,-.45+.10*(4.4-(.6+i*.95))+.4,.6+i*.95),(1.1,.13,.13),WD('#966c48'),.03,par=d) for i in range(9)]
    for x,y,s in((-5.2,1.8,1.),(-5.3,.7,.7),(5.3,.8,.9)):
        cyl((x,y,.42*s),.42*s,.32*s,.8*s,PN('#c8643a' if s>.8 else '#2f7f8a'),(pi,0,0),g,18)
        for i in range(9):a=i*.7+x;tube([(x,y,.75*s),(x+cos(a)*.3*s,y+sin(a)*.3*s,1.5*s),(x+cos(a)*.75*s,y+sin(a)*.7*s,(1.3+.4*(i%3))*s)],[.05*s,.08*s,.015],FB(['#4a8a4a','#5a9a54'][i%2]),g)
    [sph((-5.2+.7*cos(i*1.3),1.8+.6*sin(i*1.3),1.55+.2*(i%3)),(.13,.13,.13),FB(FLO[i%5]),par=g,sub=2) for i in range(7)]
    tube([(0,3.8,12),(0,3.8,9.4)],[.04,.04],MT(),g,2);box((0,3.8,8.7),(.7,.7,1.0),EM('#ffb858',12),.08,par=g);cyl((0,3.8,9.35),.55,.2,.35,GD(),par=g,n=18);box((0,3.8,8.15),(.8,.8,.12),GD(),.03,par=g)
    # small bells along the arches, roof dome
    for k in range(4):
        h=E((0,0,0),(0,0,k*pi/2),g)
        for q in(-1,1):tube([(q*5.9,-7.7,11.2),(q*5.9,-7.7,10.5)],[.05,.05],MT(),h,2);lathe([(.0,.62),(.18,.60),(.26,.40),(.30,.18),(.42,.0)],GD(),(q*5.9,-7.7,9.9),par=h,n=20)
def roof():
    A=acc(5,5).at((0,0,BZ+13.3));W=PT('#f8f3e8');St=SN('#ddd0b8');A.box(St,(0,0,.5),(17.4,17.4,1.0));A.cyl(W,(0,0,1),7.4,3.6,24,None,0);[ (A.at((0,0,BZ+13.3),i*pi/4),arcQ(A,EM('#ffc070',1.6),0,-7.45,1.5,1.7,2.7),arcF(A,St,0,-7.5,1.5,1.7,2.7,.3,.4)) for i in range(8)];A.at((0,0,BZ+13.3));A.cyl(St,(0,0,4.5),7.9,.6,24);dome(A,PN('#4a9a8c'),0,0,5.1,7.4,8.4,24,8,GD('#e0b050'));A.cyl(GD(),(0,0,13.2),.9,1.0,12,.6);A.cyl(GD(),(0,0,14.2),.25,3.4,8,.08);A.cyl(GD(),(0,0,15.0),.75,.9,12,.4)
    for e in(-1,1):
        for q in(-1,1):A.cyl(W,(e*7.4,q*7.4,1),.9,2.2,10,.8);dome(A,PN('#4a9a8c'),e*7.4,q*7.4,3.2,.95,1.3,10,4)
def mill(x,y,z,r):
    A=acc(x,y).at((x,y,z));W=PT('#f8f3e8');A.cyl(W,(0,0,-3),5.2,15,18,3.9,1);A.cyl(FB('#b88a5a'),(0,0,12),4.7,4.2,18,.2);a=math.atan2(y,x);A.at((x,y,z),a-pi/2+pi);arcQ(A,PN('#2f7f8a'),0,-5.1,0,2.0,4.2);[A.box(EM('#ffc070',2),(q*1.8,-4.35,7.5),(1.0,.3,1.4)) for q in(-1,1)]
MILLS=[]
def room_():
    exec(open('/home/claude/bl/rooms7.py').read().split("def bakery")[0].split("WD=lambda",1)[1].join(["WD=lambda",""]).replace("ST=lambda","ST=lambda",1),globals())
def build():
    reset();R.seed(8);r=random.Random(21);ground();cliff();tower();belfry();roof()
    # houses along every terrace
    for i,(r0,z) in enumerate(RG[1:],1):
        rr=r0+6.6;n=int(2*pi*rr/13.2);lod=0 if i<=2 else 1 if i<=4 else 2
        for k in range(n):
            a=2*pi*(k+.5*(i%2))/n
            if nearst(a,rr,9.2):continue
            if r.random()<.07:tree(rr*cos(a),rr*sin(a),z,r.uniform(.8,1.1),r,r.randrange(2));continue
            home(rr*cos(a),rr*sin(a),z,a-pi/2+pi+r.uniform(-.06,.06) if 0 else a+pi/2+r.uniform(-.06,.06),r,lod)
        for s in SA:
            for q in(-1,1):b=s+q*6.6/r0;lamp((r0+2)*cos(b),(r0+2)*sin(b),z,.9)
    # the square : lamps, trees, benches, stalls, fountain
    for k in range(8):
        a=k*pi/4+pi/8;lamp(24.4*cos(a),24.4*sin(a),0,1.05,10);tree(20.8*cos(a+.17),20.8*sin(a+.17),0,.78,r,0 if k%2 else 1)
        A=acc(23*cos(a),23*sin(a)).at((23.2*cos(a-.2),23.2*sin(a-.2),0),a-pi/2+pi);A.box(SN('#e0d6c0'),(0,0,.9),(4.2,1.2,.3));[A.box(SN('#cabda4'),(q*1.5,0,.4),(.5,1.0,.9)) for q in(-1,1)]
    for k,a in enumerate((-2.0,-1.12,-2.75,-.38,.45,2.7)):
        x,y=18.5*cos(a),18.5*sin(a);A=acc(x,y).at((x,y,0),a+pi/2);c=['#e8a03a','#3a9a94','#d8604a','#5a7ab8'][k%4]
        [A.box(WD('#8a6240'),(p*2.2,q*1.3,2.4),(.22,.22,4.8 if q>0 else 4.2),'xXyY') for p in(-1,1) for q in(-1,1)];A.box(WD('#a87c50'),(0,0,1.9),(4.6,2.8,.24));A.box(FB('#f4ead4'),(0,-1.42,1.1),(4.6,.06,1.5),'yY')
        for j in range(8):x0=-2.5+j*.625;m=FB(c if j%2 else '#f6efe0');P=[(x0,-2.1,4.1),(x0+.625,-2.1,4.1),(x0+.625,1.5,5.1),(x0,1.5,5.1)];A.q(m,*P);A.q(m,*P[::-1]);P=[(x0,-2.1,3.6),(x0+.625,-2.1,3.6),(x0+.625,-2.1,4.1),(x0,-2.1,4.1)];A.q(m,*P);A.q(m,*P[::-1])
        for j in range(14):A.cyl(PN(r.choice(['#e8703a','#f0b030','#6aa050','#c83a4a','#f0dca0','#8a5ab0'])),(-1.9+(j%7)*.63,-.7+(j//7)*.9,2.03),.28,.42,7,.16)
    # strings of lamps from the tower to the houses
    for k in range(8):
        a=k*pi/4+pi/8;p0=V((9*cos(a),9*sin(a),17));p1=V((44*cos(a),44*sin(a),9.5-7));n=18
        for u in range(1,n):
            t=u/n;p=p0.lerp(p1,t)-V((0,0,5*4*t*(1-t)*.5));A=acc(p.x,p.y).at(tuple(p));A.box(EM(['#ffc060','#ffb050','#ffe0a0'][u%3],8),(0,0,0),(.34,.34,.42));q=p0.lerp(p1,(u+1)/n)-V((0,0,5*4*(u+1)/n*(1-(u+1)/n)*.5));d=(q-p);A.at((0,0,0));A.q(MT(),tuple(p+V((0,0,.3))),tuple(q+V((0,0,.3))),tuple(q+V((0,0,.36))),tuple(p+V((0,0,.36))));A.q(MT(),tuple(p+V((0,0,.36))),tuple(q+V((0,0,.36))),tuple(q+V((0,0,.3))),tuple(p+V((0,0,.3))))
    # windmills on the outer terraces, jetties
    for a in(-2.35,-.8,.6,2.2,3.0):x,y=134*cos(a),134*sin(a);mill(x,y,-45,r)
    for a in(-1.9,-1.2,-.1,1.3,2.6,-2.8):
        for j in range(12):
            q=158+j*3.0;A=acc(q*cos(a),q*sin(a)).at((q*cos(a),q*sin(a),-57.2),a);A.box(WD(['#8a6240','#7a5434','#966c48'][j%3]),(0,0,0),(2.9,5.6,.4));[A.box(WD('#5a3c26'),(0,e*2.6,-6),(.5,.5,13),'xXyY') for e in(-1,1)] if j%3==0 else None
        lamp((158+33)*cos(a),(158+33)*sin(a),-57,1.1)
    [a.flush() for a in ACS.values()]
    grandroom()
    world(elev=15,rot=-150,strength=1.25,sune=5.2,ang=1.6,sunc='#ffb878',top='#5a86b8',mid='#d8a8a0',low='#ffbe84')
def grandroom():
    src=open('/home/claude/bl/rooms7.py').read();ns=dict(globals(),PL=PT,ST=SN,PT=PN);exec(src[src.index("def shell("):src.index("def bakery")],ns);sh,loaf,win,pot,arch,fire,cand=[ns[k] for k in('shell','loaf','windowr','pot','arch','fire','candle')]
    g=E((500,0,0));sh(g,'#f2e8d4','#3a8a86',('#9a6a44','#8a5c38','#a87850'));r=random.Random(5)
    # big bed under the window
    b=E((2.6,2.6,0),(0,0,0),g);W=WD('#7a4e2c');box((0,3.2,2.6),(5.4,.5,5.0),W,.18,par=b);box((0,-3.2,1.5),(5.4,.45,2.8),W,.16,par=b);[box((e*2.55,0,1.3),(.4,6.4,1.2),W,.10,par=b) for e in(-1,1)];[sph((e*2.5,q*3.2,5.3 if q>0 else 3.1),(.34,.34,.34),GD(),par=b) for e in(-1,1) for q in(-1,1)]
    box((0,0,1.75),(4.9,6.0,.9),FB('#f6f0e2'),.25,par=b);box((0,2.1,2.5),(3.9,1.7,.8),FB('#fbf8f0'),.34,(.18,0,0),b);box((0,-.85,2.35),(5.2,4.4,.55),FB('#3a918e'),.24,par=b)
    for i in range(6):
        for j in range(5):box((-2.05+i*.82,-2.6+j*.86,2.64),(.76,.80,.10),FB(['#e8b84a','#d8604a','#f4ead0','#5a7ab8','#8a5a9a','#5a9a6a'][(i*2+j*3)%6]),.05,par=b)
    win(g,-3.6,5.9,3.8,4.2,'#d8703a');box((-3.6,5.3,3.6),(5.2,1.6,.3),WD('#8a5a34'),.06,par=g);pot(g,(-5.0,5.3,3.75),.9,'#c8643a');pot(g,(-2.4,5.3,3.75),.7,'#2f7f8a','#6a9a4a')
    # stove with a kettle, pipe, table, shelves of small bells
    s=E((-7.0,3.6,0),(0,0,.0),g);box((0,0,1.9),(2.8,2.2,3.0),MT('#3a3a40'),.16,par=s);box((0,-1.12,1.9),(1.7,.12,1.5),EM('#ff8a30',7),.10,par=s);[box((-.6+i*.4,-1.2,1.9),(.12,.08,1.6),MT('#2a2a2e'),.02,par=s) for i in range(4)];[box((e*1.1,q*.8,.25),(.3,.3,.5),MT('#2a2a2e'),.05,par=s) for e in(-1,1) for q in(-1,1)];cyl((0,.3,7.2),.42,.42,7.6,MT('#3a3a40'),par=s,n=18);sph((.3,-.3,3.85),(.62,.62,.50),PN('#d8604a'),par=s);cyl((.3,-.3,4.35),.2,.12,.2,PN('#d8604a'),par=s,n=14);tube([(.8,-.3,3.8),(1.15,-.3,4.1),(1.3,-.3,4.35)],[.12,.10,.07],PN('#d8604a'),s)
    for z in(4.2,6.0,7.8):
        box((-9.0+.75,-1.2,z),(1.2,6.4,.18),WD('#7a4e2c'),.04,par=g)
        for i in range(7):q=r.uniform(.6,1.);lathe([(0,.95*q),(.22*q,.92*q),(.32*q,.60*q),(.38*q,.25*q),(.56*q,0)],mat(['#d8a03c','#c88a3a','#e0b860'][i%3],'gold',var=0),(-8.25,-3.9+i*.9,z+.1),par=g,n=20);tor((-8.25,-3.9+i*.9,z+.1+1.03*q),.10*q,.035,GD(),(pi/2,0,0),g)
    t=E((-2.6,-1.6,0),(0,0,.12),g);cyl((0,0,2.3),1.7,1.7,.22,WD('#a87c50'),par=t,n=32);cyl((0,0,1.1),.22,.4,2.2,WD('#6a4a30'),(pi,0,0),t,14);cyl((-.5,.3,2.62),.40,.30,.5,PN('#e8dcc0'),(pi,0,0),t,18);cyl((.6,-.2,2.55),.62,.46,.28,PN('#3a918e'),(pi,0,0),t,22);cand(t,(.1,.7,2.42),1.3);loaf((.7,.7,2.65),.8,t,0)
    n=E((6.6,4.6,0),(0,0,0),g);box((0,0,1.4),(1.7,1.6,2.8),WD('#8a5a34'),.08,par=n);cand(n,(-.3,.1,2.8),1.4);cyl((.45,-.2,3.05),.2,.17,.45,PN('#e8dcc0'),(pi,0,0),n,14)
    for k,c in enumerate(('#d8604a','#f4ead0','#3a918e','#e8b84a')):cyl((-.6,-2.6,.02+k*.012),4.4-.9*k,4.4-.9*k,.04,FB(c),par=g,n=48)
    # portraits of the ringers before him
    for i,(x,z) in enumerate(((-7.9,8.7),(-6.3,8.9),(-.4,7.4),(6.3,8.3),(8.0,8.0),(4.9,8.9))):s_=[1,.8,.95,.9,.8,.7][i];box((x,6.2,z),(1.5*s_,.16,1.9*s_),GD(),.06,par=g);box((x,6.10,z),(1.2*s_,.06,1.6*s_),FB(['#3a5a6a','#5a3a4a','#3a6a5a','#4a4a6a'][i%4]),.01,par=g);box((x,6.05,z-.45*s_),(.8*s_,.05,.6*s_),FB(['#2f4a7a','#6a3a3a','#3a5a3a'][i%3]),.08,par=g);box((x,6.03,z+.12*s_),(.5*s_,.05,.52*s_),mat(['#d8a283','#8a5638','#f0c4a4'][i%3],'skin',var=0),.10,par=g);box((x,6.02,z+.42*s_),(.56*s_,.05,.2*s_),FB(['#e8e4da','#3a2418','#a86a3a'][i%3]),.05,par=g)
    for x in(-5.5,.5,5.5):tube([(x,-2,10.4),(x,-2,8.8)],[.03,.03],MT(),g,2);sph((x,-2,8.45),(.42,.42,.46),EM('#ffbe60',15),par=g,sub=3);tor((x,-2,8.85),.36,.06,GD(),par=g)
    # coat stand, boots, rope coil
    box((7.9,-3.6,3.4),(.22,.22,6.8),WD('#6a4a30'),.05,par=g);box((7.7,-3.6,4.9),(.7,1.8,3.0),FB('#24406e'),.25,par=g);tor((6.9,-5.2,.25),.8,.2,FB('#c8a878'),par=g);tor((6.9,-5.2,.6),.72,.2,FB('#b89868'),par=g)
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    world(elev=38,rot=-60,strength=.30,sune=.75,ang=3,sunc='#a0d0ff',top='#0c2444',mid='#1e4a6e',low='#3a6a86')
    area((495,-11,10),(500,0,2.5),5,2600,'#ffcf9a');area((500-3.6,5.7,6.4),(501,-1,1),2.8,1500,'#8ac8ff')
    def pl(p,e,c,r=.4):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=p;s.collection.objects.link(o)
    pl((493.0,1.6,2.2),700,'#ff8a3a');pl((506.4,4.4,5.0),420,'#ffbe70');pl((497.5,-1.4,4.4),380,'#ffc070');[pl((500+x,-2,7.6),520,'#ffcf90') for x in(-5.5,.5,5.5)]
    pl((-4.3,-4.0,BZ+1.9),520,'#ffab50');pl((4.4,-3.3,BZ+1.7),430,'#ffab50');pl((0,3.8,BZ+8.6),420,'#ffb868')
    for k in range(8):a=k*pi/4+pi/8;pl((24.4*cos(a)*.97,24.4*sin(a)*.97,6.6),700,'#ffb060');[pl(((r0+2.6)*cos(b),(r0+2.6)*sin(b),z+5.6),420,'#ffb060') for r0,z in RG[1:4] for b in(SA[k]+6.6/r0,)]
if __name__=='__main__':
    import os;os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
