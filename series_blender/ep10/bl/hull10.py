# "The Black Letter" : a harbour frozen in the ice. the houses are ships, stood upright, bow to the sky. a lighthouse carries the clock
import sys,os
_t=open('/home/claude/bl/stump9.py').read()
exec(_t[:_t.index("def floor_(")])
wmask=lambda *a,**k:None
exec(_t[_t.index("def fir("):_t.index("def tower(")]);exec(_t[_t.index("def strings("):_t.index("def outside(")])
_fl=_t[_t.index("def floor_("):_t.index("def bark(")].replace("WD('#a87a50')","SNW()").replace("'#4a3424','#54402c','#3e2c20'","'#3a4650','#44525c','#323e48'").replace("'#4a3424','#54402c'","'#3a4650','#44525c'");exec(_fl)
HUL=['#8a2f2a','#1f4a5e','#d8a030','#2f6a58','#c8602c','#3a4a7a','#e0d4bc','#6a2a3c','#4a7a8a','#a8452c','#28503c','#c8b890'];TRM=['#f0e4c8','#e8b84a','#c8402c','#e0d4bc','#5a8a94']
def ship(x,y,z,rz,w,h,r,lod=0,d=None,fs=1.,door=True,col=None):
    A=acc(x,y);A.at((x,y,z),rz);d=d or w*.62;yf=-d*.42;c=col or r.choice(HUL);t2=r.choice([q for q in TRM if q!=c]);H_=WD(c);dk=DK();trim=WD('#c8a878');deck=WD(r.choice(['#7a5a3c','#8a6844','#6a4c34','#94704a']));sm=lambda k:c if k%2 else '#%02x%02x%02x'%tuple(int(int(c[i:i+2],16)*.84) for i in(1,3,5))
    hw=lambda t:w/2*(1-max(0,t)**2.3)**.9*(1-.10*(1-min(1,t/.25))**2);dp=lambda t:d*(1-max(0,t)**2.6)**.8*(1-.12*(1-min(1,t/.25))**2)
    J=[0,.08,.18,.29,.4,.5,.6,.69,.77,.84,.9,.95,.985,1.] if lod<2 else [0,.2,.4,.6,.75,.87,.95,1.];n=12 if lod<1 else 10 if lod<2 else 7;ov=.16*fs
    def p(t,a,o=0.):return((hw(t)+o)*cos(a),yf+(dp(t)+o)*sin(a),h*t)
    # strakes, each one laps over the next
    for k in range(n):
        a,b=pi*k/n,pi*(k+1)/n;m=WD(t2) if k in(0,n-1) else WD(sm(k))
        q0,q1=(ov,0) if k<n/2 else (0,ov)
        for j in range(len(J)-1):
            u,v=J[j],J[j+1];mm=(a+b)/2;A.q(m,p(u,a,q0),p(u,b,q1),p(v,b,q1),p(v,a,q0))
            if lod<1:e=(a if k<n/2 else b);A.q(dk,p(u,e,0),p(u,e,ov),p(v,e,ov),p(v,e,0))
    # keel
    for j in range(len(J)-1):
        u,v=J[j],J[j+1];s=.22*fs;P=lambda t,q,o:(q*s,yf+dp(t)+o,h*t+(o*.6 if t>.9 else 0));[A.q(dk,P(u,q,-.1),P(u,q,.6*fs),P(v,q,.6*fs),P(v,q,-.1)) for q in(-1,1)];A.q(dk,P(u,-1,.6*fs),P(u,1,.6*fs),P(v,1,.6*fs),P(v,-1,.6*fs))
    # deck = front wall, planks
    nb=max(3,int(w/(1.05*fs))) if lod<2 else 3
    for i in range(nb):
        x0,x1=-w/2+i*w/nb,-w/2+(i+1)*w/nb;m=deck if i%2 else WD('#6e5038')
        T_=lambda X:max(0,(1-min(1,abs(X)/(w/2*.9999))**(1/.9)))**(1/2.3)
        a,b=T_(x0),T_(x1);mid=(x0+x1)/2;Q(A,m,(0,-1,0),(x0,yf+.12,0),(x1,yf+.12,0),(x1,yf+.12,h*b),(mid,yf+.12,h*T_(mid)),(x0,yf+.12,h*a)) if a>0 or b>0 else None
        if lod<1 and i:A.box(dk,(x0,yf+.08,h*a/2),(.06,.08,h*a),'y')
    # gunwale and its snow
    g=.42*fs
    for q in(-1,1):
        for j in range(len(J)-1):
            u,v=J[j],J[j+1];P=lambda t,o,yy:(q*(hw(t)+o),yf+yy,h*t+(o*1.2 if t>.97 else o*.3));m=trim if lod<2 else WD('#b89468')
            Q(A,m,(0,-1,0),P(u,-g*.6,-.34*fs),P(u,g*.7,-.34*fs),P(v,g*.7,-.34*fs),P(v,-g*.6,-.34*fs));Q(A,m,(q,0,.2),P(u,g*.7,-.34*fs),P(u,g*.7,.4*fs),P(v,g*.7,.4*fs),P(v,g*.7,-.34*fs));Q(A,dk,(-q,0,0),P(u,-g*.6,-.34*fs),P(u,-g*.6,.14),P(v,-g*.6,.14),P(v,-g*.6,-.34*fs))
            if u>.36:
                th=lambda t:.55*fs*min(1,(t-.30)*2.2);S=SNW();Y=-.42*fs;B=dp(u)*.75;B2=dp(v)*.75;f=lambda t,o,yy:(q*max(0,(hw(t)*(1 if yy<1 else .62)+o)),yf+yy,h*t+o*.9+(0 if t<.99 else .5*fs));o1,o2=g*.7+th(u),g*.7+th(v)
                Q(A,S,(0,-1,0),P(u,g*.55,Y),f(u,o1,Y),f(v,o2,Y),P(v,g*.55,Y));Q(A,S,(q,0,.6),f(u,o1,Y),f(u,o1*.8,B),f(v,o2*.8,B2),f(v,o2,Y))
    # floors : thwarts, windows
    fh=5.7*fs;fl=max(1,int(h*.84/fh))
    for f in range(fl):
        zb=f*fh;W=2*hw((zb+fh*.75)/h)-1.0*fs
        if f:
            Wb=2*hw(zb/h);A.box(trim if lod<2 else dk,(0,yf-.18*fs,zb),(Wb,.75*fs,.34*fs),'xXY');A.box(SNW(),(0,yf-.26*fs,zb+.25*fs),(Wb-.3,.8*fs,.22*fs),'xXYZ')
            if lod<1:[A.box(dk,(-Wb/2+.8+i*(Wb-1.6)/4,yf-.2,zb-.35),(.22,.6,.5)) for i in range(5)]
        n=max(1,int(W/(3.0*fs)));top=f>=fl-1
        for i in range(n):
            X=(i-(n-1)/2)*W/n
            if f==0 and i==n//2 and door:
                X=0;dc=WD(r.choice(['#c83a2c','#2f7a8a','#d89a34','#5a3a6a','#3a7a4a']));arcQ(A,dc,X,yf-.05,.55,2.5,4.7)
                if lod<2:arcF(A,trim,X,yf-.12,.55,2.5,4.7,.34,.4)
                if lod<1:
                    [A.box(dk,(X+q*.62,yf-.1,2.7),(.07,.08,4.0),'y') for q in(-1,0,1)];A.cyl(GD(),(X+.8,yf-.25,2.4),.14,.22,8);A.box(SN('#6a7680'),(X,yf-.9,.28),(3.9,1.6,.5));A.box(GD(),(X,yf-.12,1.75),(.95,.08,.24));lantern(A,X+2.15,yf-.75,4.7,.9);A.box(dk,(X+2.15,yf-.4,5.3),(.12,.9,.12));pp=A.M@V((X+2.15,yf-1.3,4.6));lightp(tuple(pp),210);A.box(dk,(X,yf-.55,5.55),(3.7,1.0,.2));A.box(SNW(),(X,yf-.6,5.75),(3.7,1.1,.26))
                    k=r.random()
                    if k<.55: # a life ring
                        for i_ in range(14):aa,bb=2*pi*i_/14,2*pi*(i_+1)/14;m=PN('#f0e8d8') if i_%7<4 else PN('#c83a2c');C=lambda rr,an:(X-2.55+rr*cos(an),yf-.22,3.4+rr*sin(an));Q(A,m,(0,-1,0),C(.42,aa),C(.78,aa),C(.78,bb),C(.42,bb));C2=lambda rr,an,yy:(X-2.55+rr*cos(an),yf+yy,3.4+rr*sin(an));Q(A,m,(cos(aa),0,sin(aa)),C2(.78,aa,-.22),C2(.78,bb,-.22),C2(.78,bb,.1),C2(.78,aa,.1))
                    else: # an oar against the wall
                        A.box(trim,(X-2.6,yf-.25,3.2),(.14,.14,5.6),'xXyY');A.box(WD(t2),(X-2.6,yf-.25,5.9),(.55,.10,1.7))
                continue
            if f==0 and n%2==0 and abs(X)<2.6*fs and door:X+=.9*fs*(1 if X>0 else -1)
            if top or (f and r.random()<.35): # porthole
                R0=min(1.0*fs,W/n*.36);zc=zb+fh*.52;e=EM(r.choice(LITC),r.choice([1.6,2.4,3.2])) if r.random()<.75 else GL_();N=14 if lod<2 else 7
                for i_ in range(N):aa,bb=2*pi*i_/N,2*pi*(i_+1)/N;C=lambda rr,an,yy:(X+rr*cos(an),yf+yy,zc+rr*sin(an));Q(A,e,(0,-1,0),C(R0,aa,-.05),C(R0,bb,-.05),(X,yf-.05,zc));lod<2 and Q(A,GD('#c89a48'),(0,-1,0),C(R0,aa,-.22),C(R0*1.28,aa,-.22),C(R0*1.28,bb,-.22),C(R0,bb,-.22));lod<1 and Q(A,GD('#c89a48'),(cos(aa),0,sin(aa)),C(R0*1.28,aa,-.22),C(R0*1.28,bb,-.22),C(R0*1.28,bb,.05),C(R0*1.28,aa,.05))
            else:win(A,X,yf-.05,zb+1.7*fs,min(1.9*fs,W/n*.46),2.6*fs,r,lod,WD(t2))
    # bowsprit lantern, stove pipe
    if lod<2:A.box(dk,(0,yf-1.1,h*.955),(.2,2.6,.2));lantern(A,0,yf-2.1,h*.955-.75,.85,8)
    if lod<2:
        q=r.choice([-1,1]);t=.42;X=q*(hw(t)+.7);A.cyl(MT('#3a3a40'),(X,yf+d*.3,h*t),.34,h*.40,8);A.cyl(MT('#3a3a40'),(X,yf+d*.3,h*t+h*.40),.60,.45,8,.2);A.cyl(SNW(),(X,yf+d*.3,h*t+h*.40+.25),.55,.35,8,.1);A.box(MT('#3a3a40'),(X-q*.6,yf+d*.3,h*t),(1.5,.6,.6))
def mast(x,y,z,H_,r):
    A=acc(x,y).at((x,y,z),math.atan2(y,x)-pi/2+r.uniform(-.3,.3));M_=WD('#5a4030');A.cyl(M_,(0,0,-2),.9,H_+2,9,.35)
    for i,k in enumerate((.42,.64,.83)):
        L=H_*(.30-.07*i);A.box(M_,(0,-.7,H_*k),(2*L,.55,.55));A.box(SNW(),(0,-.7,H_*k+.38),(2*L,.6,.24));m=10
        for j in range(m):X=-L+(j+.5)*2*L/m;s=.75+.25*sin(j*1.9);A.cyl(FB('#d8d2c4'),(X,-.95,H_*k-.95*s),.62*s,L/m*2.1,7,None) if 0 else A.box(FB(['#d8d2c4','#c8c0b0'][j%2]),(X,-1.0,H_*k-.62*s),(2*L/m,.95,1.15*s))
        for q in(-1,1):a_=V((q*L,-.7,H_*k));b_=V((0,0,H_*min(.99,k+.19)));d_=V((.07,0,.0));Q(A,DK(),(0,-1,0),tuple(a_-d_),tuple(a_+d_),tuple(b_+d_),tuple(b_-d_))
    [lantern(A,q*H_*.29,-.7,H_*.42-2.2,1.3,8) for q in(-1,1)];A.cyl(MT('#3a3a40'),(0,0,H_*.70),1.5,1.7,10,1.9);A.cyl(FB('#c83a2c'),(0,0,H_),.06,1.6,5)
def shard(x,y,z,s,r): # a block of ice pushed up by the sea
    A=acc(x,y).at((x,y,z),r.uniform(0,6));n=6;a0=[2*pi*i/n+r.uniform(-.25,.25) for i in range(n)];b=[(s*r.uniform(.5,.85)*cos(a),s*r.uniform(.5,.85)*sin(a),-1) for a in a0];tx,ty=r.uniform(-.5,.5)*s,r.uniform(-.5,.5)*s;t=[(tx+p[0]*.45,ty+p[1]*.45,s*r.uniform(1.1,2.0)) for p in b]
    for i in range(n):k=(i+1)%n;A.q(mat(['#9cc4d8','#86b4cc','#b4d4e2'][i%3],'plaster'),b[i],b[k],t[k],t[i])
    A.q(SNW(),*t)
def tower():
    A=acc(0,39).at((0,39.5,0));T=DK();G=GD('#d8a040');N=40;S=SNW()
    R_=lambda z:7.0-2.2*(z/32)**.8+.9*math.exp(-z/1.6);zs=[0,.8,2,4,6.4,9.6,12.8,16,19.2,22.4,25.6,28.8,32];O=39.5
    for j in range(len(zs)-1):
        z0,z1=zs[j],zs[j+1];band=int(z0/6.4);
        for k in range(N):a,b=2*pi*k/N,2*pi*(k+1)/N;m=PN(['#efe6d4','#b8382c'][band%2]) if z0>=.8 else SN('#5a646c');P=lambda z,q:(R_(z)*cos(q),R_(z)*sin(q),z);A.q(m,P(z0,a),P(z0,b),P(z1,b),P(z1,a))
    for i in range(7): # small windows going up in a spiral
        z=7+i*3.6;a=-pi/2+(-1.15+.42*i);A.at((0+(R_(z)-.12)*cos(a),O+(R_(z)-.12)*sin(a),z),a+pi/2);arcQ(A,EM('#ffb45a',2.6),0,-.12,0,1.1,2.0);arcF(A,WD('#c8a878'),0,-.14,0,1.1,2.0,.24,.4);A.box(S,(0,-.4,-.1),(1.7,.6,.2))
    A.at((0,39.5,0));y=-7.75;arcQ(A,WD('#2f5a6a'),0,y,.5,3.4,6.2);arcF(A,WD('#c8a070'),0,y-.1,.5,3.4,6.2,.5,.9,9);A.box(SN('#6a7680'),(0,y-.9,.25),(5.4,2.4,.5));A.box(SN('#6a7680'),(0,y-1.9,.12),(6.4,2.4,.24))
    # gallery
    for k in range(N):a,b=2*pi*k/N,2*pi*(k+1)/N;P=lambda q,rr,z:(rr*cos(q),rr*sin(q),z);A.q(T,P(a,4.9,30.8),P(b,4.9,30.8),P(b,6.9,31.9),P(a,6.9,31.9));A.q(S,P(a,4,32.1),P(a,7.0,32.1),P(b,7.0,32.1),P(b,4,32.1));A.q(T,P(a,6.95,31.7),P(b,6.95,31.7),P(b,6.95,32.15),P(a,6.95,32.15))
    ww=10.;A.box(PN('#efe6d4'),(0,0,38.2),(ww,ww,12.4),'xXyYZz');[A.box(WD('#b8382c'),(e*ww/2,u*ww/2,38.2),(.9,.9,12.4),'xXyY') for e in(-1,1) for u in(-1,1)];A.box(WD('#b8382c'),(0,0,44.4),(ww+1.6,ww+1.6,.7));A.box(S,(0,0,44.85),(ww+1.5,ww+1.5,.3))
    cz=38.2;yk=-5.35;n=96
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;P=lambda r,a,yy:(r*cos(a),yy,cz+r*sin(a));Q(A,EM('#ffe0a8',1.15),(0,-1,0),P(3.9,a,yk),P(3.9,b,yk),(0,yk,cz));Q(A,G,(0,-1,0),P(3.9,a,yk-.3),P(3.9,b,yk-.3),P(4.6,b,yk-.3),P(4.6,a,yk-.3));Q(A,G,(cos(a),0,sin(a)),P(4.6,a,yk-.3),P(4.6,b,yk-.3),P(4.6,b,yk+.8),P(4.6,a,yk+.8));Q(A,DK(),(-cos(a),0,-sin(a)),P(3.9,a,yk-.3),P(3.9,b,yk-.3),P(3.9,b,yk),P(3.9,a,yk))
    for i in range(12):a=i*pi/6;A.at((0,39.5+yk-.05,cz),0);A.M=A.M@Matrix.Rotation(a,4,'Y');A.box(DK(),(0,0,3.2),(.34 if i%3 else .6,.12,.95))
    # the lamp of the lighthouse
    A.at((0,39.5,45));A.cyl(EM('#ffd890',7),(0,0,.2),2.9,5.0,16);[A.box(T,(3.1*cos(q*pi/4),3.1*sin(q*pi/4),2.7),(.3,.3,5.4),'xXyY') for q in range(8)];[A.cyl(T,(0,0,z),3.35,.3,16) for z in(0,1.9,3.6,5.2)]
    for j,(r0,z0,r1,z1) in enumerate(((4.3,5.5,3.6,7.0),(3.6,7.0,2.2,8.4),(2.2,8.4,.4,9.3))):
        for k in range(24):a,b=2*pi*k/24,2*pi*(k+1)/24;A.q(S if j or k%5 else WD('#b8382c'),(r0*cos(a),r0*sin(a),z0),(r0*cos(b),r0*sin(b),z0),(r1*cos(b),r1*sin(b),z1),(r1*cos(a),r1*sin(a),z1))
    A.cyl(G,(0,0,9.2),.5,.6,10,.4);A.cyl(G,(0,0,9.7),.14,3.2,6,.04)
    lightp((0,26,37.6),1500,'#ffd8a0',2.);lightp((0,28.4,9.5),700,'#ffb060',1.);lightp((0,33,50),2600,'#ffd890',2.)
exec(_t[_t.index("def hill("):_t.index("def outside(")])
_o=_t[_t.index("def outside("):_t.index("def build(")]
_a=_o.index("        trunk(x,y,R0,r,0");_b=_o.index("    for i in range(46):")
_o=_o[:_a]+"""        far=math.hypot(x,y);ship(x,y,hill(x,y)-2,math.atan2(y,x)-pi/2+(r.uniform(-.25,.25)),R0*(2.1 if far<250 else 1.8),R0*r.uniform(5.0,7.0),r,2,fs=(1.5 if far<250 else 2.6),door=False)
    for k in range(13):a=-pi/2+(k-6)*.46+(.12 if k%2 else 0);q=100+9*(k%3);da(a,GA)*q>12 and mast(q*cos(a),q*sin(a),-1,46+7*(k%4),r)
    for k in range(70):
        a=r.uniform(0,2*pi);q=r.uniform(94,220)
        if da(a,GA)*q>9:shard(q*cos(a),q*sin(a),hill(q*cos(a),q*sin(a))-.4,r.uniform(1.2,4.8),r)
    for k in range(120): # the slope behind the last street
        a,b=2*pi*k/120,2*pi*(k+1)/120
        g=da((a+b)/2,GA)*84
        if g>6.5:
            kk=max(0,min(1,(g-6.5)/16));kk=kk*kk*(3-2*kk);A=acc(90*cos(a),90*sin(a)).at((0,0,0));[A.q(SNW(),(s0*cos(a),s0*sin(a),z0),(s1*cos(a),s1*sin(a),z1),(s1*cos(b),s1*sin(b),z1),(s0*cos(b),s0*sin(b),z0)) for s0,z0,s1,z1 in((83.8,14*kk,88,11*kk),(88,11*kk,96,1.*kk),(96,1.*kk,101,-2))]
            if kk<.99:A.q(WD('#3a4650'),(84*cos(a),84*sin(a),0),(84*cos(b),84*sin(b),0),(84*cos(b),84*sin(b),14),(84*cos(a),84*sin(a),14))
"""+_o[_b:].replace("range(46)","range(16)")
_o=_o.replace("T=[(-27,-128,11),(30,-141,13),","T=[(-31,-134,8),(33,-150,9),");exec(_o)
_d=_t[_t.index("def dinner("):_t.index("if __name__==")]
_d=_d.replace("'#6a4e3a','#4a3226',('#7a5434','#6a4628','#8a6040')","'#3d5a66','#2c4450',('#7a5434','#6a4628','#8a6040')")
i0=_d.index("    for x,y in((-1.35,1.6)");i1=_d.index("    [cand_(t,(x,y,2.86),s)");_d=_d[:i0]+_d[i1:]
_d=_d.replace("loaf((0,-.4,3.15),1.3,t,0);loaf((.3,-2.8,3.1),.9,t,1);","").replace("(0,1.1,1.5),(.22,.7,1.1),(-.2,.75,.9),(0,-1.9,1.4),(.25,-1.6,1.0)","(1.1,1.9,1.5),(1.25,1.45,1.1),(1.15,-2.6,1.4)").replace("#a83a30","#33505a");_k=_d.index("cyl((-.3,2.1,3.2)");_d=_d[:_k]+_d[_d.index("\n",_k):];exec(_d)
HS=[]
def build():
    reset();FM_.clear();R.seed(8);r=random.Random(41);LPS.clear();LAN.clear();HS.clear();floor_();tower();strings();outside();n=20;last=None
    def pick(L=[None]):
        c=r.choice([q for q in HUL if q!=L[0]]);L[0]=c;return c
    for k in range(n):
        a=2*pi*k/n
        if da(a,GA)*45<8.5 or da(a,pi/2)*45<11.5:continue
        lightp((50.2*cos(a+pi/n),50.2*sin(a+pi/n),4.6),340)
        w=11.5 if k in(0,10) else r.uniform(10.2,12.2);HS.append([46.4*cos(a),46.4*sin(a),a,w]);ship(46.4*cos(a),46.4*sin(a),0,a-pi/2,w,r.choice([17,20,23,27]),r,0,col=pick())
    for k in range(24):
        a=2*pi*(k+.35)/24
        if da(a,GA)*61<11.5:continue
        ship(61.5*cos(a),61.5*sin(a),7,a-pi/2+r.uniform(-.08,.08),r.uniform(11,13.5),r.choice([22,27,32]),r,1,col=pick())
    for k in range(26):
        a=2*pi*(k+.6)/26
        if da(a,GA)*75<13:continue
        ship(75*cos(a),75*sin(a),14,a-pi/2+r.uniform(-.08,.08),r.uniform(11,14),r.choice([24,30,38,44]),r,2,col=pick())
    for k in range(12):
        a=k*pi/6+pi/12
        if da(a,pi/2)>.3:lampp(35.6*cos(a),35.6*sin(a),0,a-pi/2)
    for k,a in((0,-2.70),(2,-2.0),(4,-1.13),(3,-.44),(2,.24),(5,2.90)):stall(33.0*cos(a),33.0*sin(a),a-pi/2,k,r)
    for a in(-2.36,-.79,.55,2.60):fir(36.5*cos(a),36.5*sin(a),0,r.uniform(1.0,1.25),r)
    for a,s in((-1.45,1.6),(-1.8,1.4),(-.18,1.3),(2.3,1.5),(.85,1.4)):shard(38.5*cos(a),38.5*sin(a),-.2,s,r)
    for e in(-1,1):
        for q in(47,58,69,80):lampp(e*5.0,-q,0,(pi/2 if e<0 else -pi/2),.95)
    [a.flush() for a in ACS.values()];dinner()
    json.dump(HS,open(sys.argv[2]+'/houses.json','w'))
    global EMS;EMS=[(m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in bpy.data.materials if m.use_nodes and m.name.startswith('emit')]
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v*.035
    world(elev=52,rot=-118,strength=.42,sune=1.7,ang=2.5,sunc='#a8c8ff',top='#0c1c40',mid='#22406e',low='#3a5a86')
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
