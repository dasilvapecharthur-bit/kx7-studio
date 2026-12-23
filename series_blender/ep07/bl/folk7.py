# medieval people, every one with his own head ; faces drawn as decals that follow the shape of the head
import sys;ONLY=sys.argv[1:];sys.argv=[sys.argv[0]]
_s7=open('/home/claude/bl/chars5.py').read();_s7=_s7[_s7.index("src=open("):_s7.index("def dad(hel)")];exec(_s7.replace("import sys;",""));exec(code.replace("s.cycles.samples=64","s.cycles.samples=20"))
import json
OUT='/home/claude/fast'
sg=lambda x,e:math.copysign(abs(x)**e,x)
def superell(w,d,h,e,tp,zc,m,par,nu=40,nv=26,dy=0.):
    v=[];f=[]
    for j in range(nv+1):
        b=-pi/2+pi*j/nv
        for i in range(nu):a=2*pi*i/nu;z=sg(sin(b),2/e);t=1+tp*z;c=sg(cos(b),2/e) if j not in(0,nv) else 0;v.append((w*t*c*sg(cos(a),2/e),d*(1+tp*.5*z)*c*sg(sin(a),2/e)+dy,zc+h*z))
    f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)];return ob(mesh('se',v,f),m,par=par)
class Folk:
    # hd=(w,d,h,squareness,taper) : half sizes of the head
    def __init__(s,skin,top,legs='#4a3a30',shoe='#5a3a24',hd=(.68,.62,.68,3.2,0.),wt=1.,belly=0.,nose=('btn',1.),ear=1.,sleeve=None,skirt=None,belt='#4a2e1e',cuff=None,glove=None,neck=0.,trim=None):
        s.q=.3;s.wt=wt;s.belly=belly;s.hd=hd;w,d,h,e,tp=hd;s.zc=zc=.16+h+neck;s.neck=neck;g=s.g=E((0,0,0));m=lambda c,k='fabric',**o:mat(c,k,var=0,**o);s.m=m;s.Sk=Sk=m(skin,'skin');T=m(top);SL=m(sleeve or top);L=m(legs);Sh=m(shoe,'leather');Gl=m(glove,'leather') if glove else Sk
        b=s.b=E((0,0,2.45),(0,0,0),g)
        # torso : soft barrel
        superell(.90*wt*(1+.25*belly),.52+.42*belly,1.02,2.9,.05-.22*belly,.96,T,b,40,22,-.10*belly)
        if belt:tor((0,-.08*belly,.30),.86*wt*(1+.30*belly),.10,m(belt,'leather'),par=b,s=(1,(.52+.42*belly)/(.90*wt*(1+.25*belly))*1.04,1.3));box((0,-(.55+.50*belly),.30),(.34,.12,.32),m('#d8a03c','gold'),.05,par=b)
        if skirt is not None:
            q=skirt;s.q=q;ry=(.60+.42*belly)/(.92*wt*(1+.25*belly));F0=1+.25*belly;o=lathe([(.80*wt*F0,.62),(.985*wt*F0,.36),(1.0*wt*F0,.0),(1.04*wt*F0,-.5*q),(1.10*wt*F0,-q),(1.04*wt*F0,-q),(.8*wt,-.1)],T,(0,-.10*belly,0),par=b,n=44);o.scale=(1,min(1.,ry*1.12),1)
            if trim:o=lathe([(1.105*wt*F0,-q+.20),(1.16*wt*F0,-q-.02),(1.05*wt*F0,-q-.02)],m(trim),(0,-.10*belly,0),par=b,n=44);o.scale=(1,min(1.,ry*1.12),1)
        if trim:lathe([(.44,1.92),(.56,1.86),(.62,1.76),(.5,1.76)],m(trim),par=b,n=30)
        hh=s.h=E((0,0,1.96),(0,0,0),b);cyl((0,0,.02+neck*.5),.30,.32,.40+neck,Sk,par=hh);superell(w,d,h,e,tp,zc,Sk,hh)
        # nose
        k,q=nose;y=-d;z=zc-.08
        if k=='btn':sph((0,y-.05*q,z),(.13*q,.12*q,.11*q),Sk,par=hh)
        elif k=='big':sph((0,y-.10*q,z-.05),(.21*q,.22*q,.19*q),Sk,par=hh);[sph((e_*.15*q,y-.05,z-.10),(.10*q,.11*q,.09*q),Sk,par=hh) for e_ in(-1,1)]
        elif k=='long':tube([(0,y+.05,z+.18),(0,y-.16*q,z+.02),(0,y-.42*q,z-.12),(0,y-.46*q,z-.15)],[.09,.11,.10,.05],Sk,hh,8,6)
        elif k=='hook':tube([(0,y+.05,z+.24),(0,y-.24*q,z+.12),(0,y-.38*q,z-.06),(0,y-.30*q,z-.24)],[.09,.12,.12,.06],Sk,hh,8,6)
        elif k=='wide':sph((0,y-.05*q,z-.04),(.24*q,.13*q,.12*q),Sk,par=hh)
        elif k=='up':tube([(0,y+.04,z+.05),(0,y-.14*q,z),(0,y-.22*q,z+.09)],[.08,.11,.08],Sk,hh,6,6)
        for q in(-1,1):
            if ear:sph((q*(w*1.0+.05*ear),.05,zc-.05),(.10*ear+.03,.17*ear,.21*ear),Sk,(0,0,q*.35*ear),hh);sph((q*(w*1.0+.09*ear),-.02,zc-.05),(.06*ear,.10*ear,.13*ear),m('#c87a62','skin'),(0,0,q*.35*ear),hh,2)
        s.arm=[];s.leg=[]
        for q in(-1,1):
            a=E((q*(.86*wt+.20),0,1.66),(0,q*.10,0),b);sph((0,0,-.02),(.36,.38,.36),SL,par=a);cyl((0,0,-.46),.30,.34,.96,SL,par=a,n=26,b=.05);f=E((0,0,-.92),(-.22,0,0),a);sph((0,0,0),.30,SL,par=f);cyl((0,0,-.36),.27,.31,.70,SL,par=f,n=26,b=.05);tor((0,0,-.70),.25,.07,m(cuff or top),par=f,n=26);s.arm.append((a,f));sph((0,-.01,-.92),(.24,.26,.27),Gl,par=f)
            for i in range(3):tube([(-.13+i*.13,-.06,-1.02),(-.135+i*.135,-.10,-1.20),(-.13+i*.13,-.20,-1.28)],[.085,.082,.06],Gl,f,6,6)
            tube([(-q*.18,-.08,-.84),(-q*.29,-.19,-.98),(-q*.26,-.29,-1.08)],[.085,.082,.06],Gl,f,6,6)
            l=E((q*.42*wt,0,2.52),(0,0,0),g);cyl((0,0,-.70),.32,.38,1.5,L,par=l,n=26,b=.05);cyl((0,0,-1.72),.30,.34,.95,Sh,par=l,n=26,b=.05);tor((0,0,-1.26),.34,.06,Sh,par=l,n=26);sph((0,-.20,-2.28),(.36,.62,.25),Sh,par=l);box((0,-.18,-2.46),(.66,1.16,.12),m('#2a1c14','leather'),.05,par=l);s.leg.append(l)
        s.hair=None
    def P(s,x,z,o=0.): # point of the front of the head
        w,d,h,e,tp=s.hd;zz=(z-s.zc)/h;t=1+tp*zz;k=max(0,1-abs(x/(w*t))**e-abs(zz)**e);return -d*(1+tp*.5*zz)*k**(1/e)-o
    def cap(s,c,k=1.06,z=.30,back=.06,sq=1.):
        w,d,h,e,tp=s.hd;H_=s.hair=s.m(c,'hair');superell(w*k*(1+tp*.5),d*k*1.02,h*.80*sq,max(2.4,e-.4),0,s.zc+h*z,H_,s.h,36,20,back);return H_
def tufts(s,c,n,seed,L=(.3,.5),up=.3,fw=-.15,th=.16,zmin=.35,front=-.35):
    r=random.Random(seed);w,d,h,e,tp=s.hd;H=s.m(c,'hair')
    for i in range(n):
        a=r.uniform(-pi,pi);el=r.uniform(.05,1.45);u=V((cos(a)*cos(el),sin(a)*cos(el),sin(el)))
        if u.y<front and u.z<.55:continue
        q=V((u.x*w*1.02,u.y*d*1.04+.06,s.zc+h*(.25+.80*u.z)));dr=(u*.8+V((.15,fw,up))).normalized();l=r.uniform(*L);sd=V((r.uniform(-.4,.4),r.uniform(-.3,.3),.1));tube([q-u*.1,q+dr*l*.5+sd*.1,q+dr*l*.9+sd*.3,q+dr*l*1.1+sd*.45+V((0,0,-.1))],[th,th*.95,th*.6,.012],H,s.h,6,5)
def fringe(s,c,n=7,drop=.30,sw=.12,th=.14,zt=.78):
    w,d,h,e,tp=s.hd;H=s.m(c,'hair')
    for i in range(n):x=(-.80+1.6*i/(n-1))*w;z=s.zc+h*zt;tube([(x*.7,-d*.4,s.zc+h*1.02),(x,s.P(x*.8,z)-.10,z+.05),(x+sw*.6,s.P(min(w*.8,max(-w*.8,x)),z-.1)-.10,z-drop*.6),(x+sw,s.P(min(w*.8,max(-w*.8,x)),z-.2)-.04,z-drop-.05*sin(i*2.3))],[th,th,th*.8,.012],H,s.h,7,5)
def curtain(s,c,L,a0=-.30,n=22,th=.15,wave=0.,flare=1.05): # long hair round the back
    w,d,h,e,tp=s.hd;H=s.m(c,'hair')
    for i in range(n):a=a0+(pi-2*a0)*i/(n-1);x,y=cos(a)*w*1.10,.05+sin(a)*d*1.14;tube([(x*.5,y*.5,s.zc+h*1.02),(x*.98,y,s.zc+h*.55),(x*1.04+wave*sin(i*2),y*1.04,s.zc-L*.3),(x*flare-wave*sin(i*2),y*flare,s.zc-L*.7),(x*flare*.97,y*flare*.97,s.zc-L)],[th,th*1.05,th,th*.9,.03],H,s.h,8,5)
def curls(s,c,n,seed,R_=.17,zlo=-.2,full=1.12):
    r=random.Random(seed);w,d,h,e,tp=s.hd;H=s.m(c,'hair')
    for i in range(n):
        u=V((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized()
        if u.z<zlo or (u.y<-.30 and u.z<.52):continue
        sph((u.x*w*full,u.y*d*full+.05,s.zc+h*(.05+.98*u.z)*1.04),R_*r.uniform(.8,1.25),H,par=s.h,sub=2)
def beard(s,c,L,wd=.8,n=11,braid=0,mus=1,seed=1):
    r=random.Random(seed);w,d,h,e,tp=s.hd;H=s.m(c,'hair')
    for i in range(n):
        x=(-1+2*i/(n-1))*w*wd;k=1-abs(x/(w*wd))**2;z=s.zc-h*(.42-.45*(1-k));y=s.P(x*.94,z);tube([(x,y+.06,z+.10),(x*1.0,y-.10,z-.10),(x*.85,y-.12-.05*k,z-L*(.35+.45*k)),(x*.55+r.uniform(-.04,.04),y-.02,z-L*(.45+.65*k))],[.13,.17,.13,.015],H,s.h,8,5)
    superell(w*.80*wd,.24+.1*L,.20+.16*L,2.4,0,s.zc-h*.80-.10*L,H,s.h,24,14,-d*.72)
    if mus:mustache(s,c,.36*mus)
    if braid:[tube([(q*.2,-d-.1,s.zc-h-L*.4),(q*.24,-d-.2,s.zc-h-L*.8),(q*.2,-d-.12,s.zc-h-L*1.2)],[.12,.11,.03],H,s.h,8,5) for q in(-1,1)]
def mustache(s,c,w_=.4,th=.09,curl=.0):
    H=s.m(c,'hair');z=s.zc-s.hd[2]*.34
    for q in(-1,1):tube([(q*.03,s.P(0,z)-.07,z+.05),(q*w_*.5,s.P(w_*.5,z)-.09,z+.02),(q*w_,s.P(w_,z)-.05,z-.06),(q*(w_+.12),s.P(w_,z)-.02,z-.02+curl)],[th,th*1.1,th*.8,.012],H,s.h,8,6)
def brows(s,c,th=.07,w_=.17,x=.26,z=.36,tilt=0.):
    H=s.m(c,'hair');z=s.zc+s.hd[2]*z
    for q in(-1,1):tube([(q*(x-w_),s.P(x-w_,z)-.05,z-tilt),(q*x,s.P(x,z)-.08,z+.05),(q*(x+w_),s.P(x+w_,z)-.05,z+tilt-.02)],[th*.8,th,th*.4],H,s.h,6,5)
def cheeks(s,c='#e8806a',r=.13,x=.44):[sph((q*x*s.hd[0]/.68,s.P(x*s.hd[0]/.68,s.zc-.20)-.0,s.zc-.20),(r,.05,r*.8),s.m(c,'skin'),par=s.h,sub=2) for q in(-1,1)]
def scarfy(s,c):S=s.m(c);tor((0,0,1.96),.52,.17,S,(.05,0,0),s.b,(1.15,1.0,1));tor((0,-.02,1.82),.56,.13,S,(-.05,.05,0),s.b,(1.12,1.0,1));box((.32,-.62,1.42),(.30,.13,.70),S,.06,(.10,.08,0),s.b)
def apron(s,c,by=.6):
    F0=1+.25*s.belly;q=s.q*.86;v=[];n=12;ry=min(1.,(.60+.42*s.belly)/(.92*s.wt*F0)*1.12)
    Rw=[(1.66,.70,.36),(1.45,.86,.40),(1.0,1.0,.50),(.62,1.05,.62),(.34,1.07,.66),(0,1.08,.68),(-.5*q,1.12,.70),(-q,1.17,.72)]
    for z,k,hw in Rw:
        for i in range(n+1):
            a=-pi/2+(-1+2*i/n)*hw;rx=.92*s.wt*F0*k*(1.0 if z>.3 else 1.03);r2=(.52+.42*s.belly)*k*1.10+.03 if z>.3 else rx*ry*1.05;v.append((rx*cos(a),-.10*s.belly+r2*sin(a),z))
    ob(mesh('ap',v,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(len(Rw)-1) for i in range(n)]),s.m(c),par=s.b)
def cape(s,c,trim=None,L=2.6):
    H=s.m(c)
    v=[];n=14
    for j in range(8):
        z=1.80-j*L/7*1.0;k=.95+.10*j
        for i in range(n+1):a=-.15+(pi+.30)*i/n;v.append((cos(a)*(1.12+.05*j)*k,.10+sin(a)*(.62+.09*j)+.05*sin(i*2.1)*j/7,z))
    ob_=ob(mesh('cp',v+[(x*.96,y*.94,z) for x,y,z in v],[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(7) for i in range(n)]+[((n+1)*8+j*(n+1)+i+1,(n+1)*8+(j+1)*(n+1)+i+1,(n+1)*8+(j+1)*(n+1)+i,(n+1)*8+j*(n+1)+i) for j in range(7) for i in range(n)]),H,par=s.b)
    if trim:[sph((cos(a)*.98,.05+sin(a)*.62-.06,1.90-.05*cos(a*2)),.24,s.m(trim),par=s.b,sub=2) for a in[-.5+(pi+1.0)*i/15 for i in range(16)]]
Z=lambda s,k:s.zc+s.hd[2]*k
# ------------------------------------------------------------------ the cast
def milo(c1='#c86a2a'):
    s=Folk('#eab48c','#4a8a5a','#6a5238','#5a3a24',hd=(.70,.64,.66,2.9,.04),nose=('btn',1.),ear=1.25,skirt=.55,sleeve='#e8dcc0',cuff='#e8dcc0',wt=.98);s.cap(c1,1.05,.32);tufts(s,c1,48,5,(.30,.56),.35);fringe(s,c1,8,.34,.10)
    [box((q*.56,-.50,1.0),(.44,.16,1.7),s.m('#7a4e2c','leather'),.07,par=s.b) for q in(-1,1)];box((.45,-.64,-.15),(.34,.05,.32),s.m('#c8843a'),.02,(.0,.2,0),s.b);[tube([(-.12,-.58,1.55-i*.26),(.12,-.60,1.43-i*.26)],[.025]*2,s.m('#e8dcc0'),s.b,2,3) for i in range(3)];[tube([(.12,-.58,1.55-i*.26),(-.12,-.60,1.43-i*.26)],[.025]*2,s.m('#e8dcc0'),s.b,2,3) for i in range(3)];scarfy(s,'#c8402a');return s
def baker():
    s=Folk('#f0b494','#f2ead8','#6a4a34','#4a2e20',hd=(.86,.74,.70,2.5,-.10),wt=1.34,belly=.85,nose=('big',1.05),ear=1.0,skirt=.7,sleeve='#c8d4dc');apron(s,'#fbf6ea',1.0);H=s.m('#6a3a1e','hair');mustache(s,'#6a3a1e',.46,.14,.14);brows(s,'#6a3a1e',.09);cheeks(s,r=.17);[sph((q*.82,.12,Z(s,.1)),(.16,.3,.36),H,par=s.h) for q in(-1,1)];W=s.m('#fffaf0');cyl((0,.02,Z(s,.98)),.78,.74,.34,W,par=s.h,b=.05)
    for i in range(9):a=i*.698;sph((.48*cos(a),.02+.48*sin(a),Z(s,1.42)),(.40,.40,.34),W,par=s.h)
    sph((0,.02,Z(s,1.62)),(.55,.55,.34),W,par=s.h);return s
def twin(k):
    s=Folk('#f6cdb0','#d87a2a' if k else '#2f7f8a','#e8dcc0','#6a3a24',hd=(.62,.58,.68,2.3,.16),nose=('up',1.),ear=1.1,skirt=1.15,sleeve='#f2e8d4',trim='#f2e8d4',wt=.88);C='#d8481a';s.cap(C,1.08,.30);fringe(s,C,8,.26,-.10 if k else .10,.13);H=s.m(C,'hair')
    for q in(-1,1):
        for j in range(5):sph((q*(.72+.05*j),.05,Z(s,.05)-.30*j),(.20-.018*j,.19-.018*j,.21),H,par=s.h)
        tor((q*.93,.05,Z(s,.05)-1.38),.10,.05,s.m('#2f7f8a' if k else '#d87a2a'),par=s.h);sph((q*.95,.05,Z(s,.05)-1.52),(.11,.11,.16),H,par=s.h)
    return s
def grandpa():
    s=Folk('#dba88a','#6a7a5a','#5a4a3a','#4a3424',hd=(.62,.62,.76,2.4,.14),wt=.92,belly=.15,nose=('big',1.25),ear=1.55,skirt=.9,sleeve='#8a7a5a',cuff='#d8ccb0');beard(s,'#f0ece2',1.15,.92,13,0,1.1);brows(s,'#f4f0e6',.12,.20,.27,.34,-.03);H=s.m('#f0ece2','hair')
    for q in(-1,1):
        for j in range(6):sph((q*(.62+.03*sin(j)),.10+.09*j,Z(s,.10+.09*sin(j*2))),(.17,.18,.20),H,par=s.h,sub=2)
    for j in range(4):tube([(-.34+.02*j,s.P(-.34,Z(s,.55+.11*j))-.012,Z(s,.55+.11*j)),(0,s.P(0,Z(s,.59+.11*j))-.03,Z(s,.60+.11*j)),(.34,s.P(.34,Z(s,.55+.11*j))-.012,Z(s,.55+.11*j))],[.018,.035,.018],s.m('#b87a5e','skin'),s.h,6,4)
    scarfy(s,'#a85a3a');return s
def king():
    s=Folk('#e8b084','#8a2430','#4a1a24','#3a2418',hd=(.84,.70,.76,3.6,-.06),wt=1.36,belly=.35,nose=('wide',1.25),ear=.0,skirt=1.2,trim='#f2b83a',sleeve='#6a1a28',cuff='#f2b83a',belt='#d8a03c');C='#d88a20';s.cap(C,1.10,.22,.12);curtain(s,C,1.0,-.45,26,.22,.08,1.28);tufts(s,C,40,8,(.4,.7),.05,.15,.20);beard(s,C,.75,1.02,13,0,1.4);brows(s,'#b86a14',.12,.20,.30,.36,.04);Gd=s.m('#f2b83a','gold')
    z=Z(s,1.02);cyl((0,.04,z),.74,.80,.30,Gd,par=s.h,n=40);[(cyl((.78*cos(a),.04+.78*sin(a),z+.36),.17,.02,.5,Gd,par=s.h,n=8,b=0),sph((.79*cos(a),.04+.79*sin(a),z+.64),.09,s.m('#d8283a','paint'),par=s.h,sub=2)) for a in[i*pi/4 for i in range(8)]];[sph((.80*cos(a),.04+.80*sin(a),z),.09,s.m(['#d8283a','#2f6ad0','#2fa05a'][i%3],'paint'),par=s.h,sub=2) for i,a in enumerate([j*pi/6 for j in range(12)])];cape(s,'#a8202e','#f4f0e4',3.4);tube([(-.7,-.62,1.7),(0,-.98,1.0),(.7,-.62,1.7)],[.07]*3,Gd,s.b);sph((0,-1.0,.95),(.22,.08,.22),s.m('#d8283a','paint'),par=s.b);return s
def bruno():
    s=Folk('#e0a07c','#7a7a84','#4a4a54','#3a2a20',hd=(.88,.72,.62,3.4,-.16),wt=1.30,belly=.55,nose=('up',1.5),ear=.75,skirt=.45,sleeve='#b8543a',cuff='#7a7a84');C='#2a1c16';s.cap(C,1.03,.40,.04,.7);tufts(s,C,46,3,(.12,.22),.6,0,.09,.4,-.5);brows(s,C,.12,.22,.30,.30,.07);[cyl((q*1.05,0,1.92),.16,.03,.4,s.m('#c8c4bc','metal'),(0,q*.6,0),s.b,8,0) for q in(-1,1)];return s
def longl():
    s=Folk('#e8c08c','#d8a030','#8a5a30','#6a4020',hd=(.52,.54,.86,2.5,.02),wt=.80,nose=('long',.9),ear=.9,skirt=2.0,neck=.95,sleeve='#8a4a24',trim='#8a4a24');C='#8a4a1e';s.cap(C,1.10,.34);H=s.m(C,'hair');fringe(s,C,6,.22,.16,.12);sph((0,.25,Z(s,1.35)),(.36,.34,.40),H,par=s.h);tor((0,.22,Z(s,1.02)),.30,.07,s.m('#d8402a'),(.3,0,0),s.h);[cyl((q*.16,.0,Z(s,1.75)),.04,.04,.4,s.m('#6a3a1a'),(0,q*.2,0),s.h,8) for q in(-1,1)];return s
def eleph():
    s=Folk('#c8a08c','#7a8a9c','#5a6470','#4a4048',hd=(.80,.74,.78,2.4,.10),wt=1.40,belly=.75,nose=('long',1.35),ear=2.3,skirt=.8,sleeve='#5a6a7c',trim='#d8c49c');C='#5a5a62';brows(s,C,.09);[tube([(q*.55,-.2,Z(s,.86)),(q*.72,.1,Z(s,.62)),(q*.66,.4,Z(s,.3))],[.10,.14,.03],s.m(C,'hair'),s.h) for q in(-1,1)];mustache(s,C,.34,.08,-.14);scarfy(s,'#d8a83c');return s
def wash():
    s=Folk('#f4c4ac','#b86a8a','#e8dcc8','#5a3a2a',hd=(.76,.68,.62,2.3,-.12),wt=1.16,belly=.55,nose=('btn',1.3),ear=0,skirt=2.0,sleeve='#f0e6d4',trim='#f0e6d4');cheeks(s,r=.18);apron(s,'#e8eef0',.8);W=s.m('#f6f0e2');superell(.86,.76,.60,2.3,0,Z(s,.52),W,s.h,30,18,.16);[sph((.80*cos(a),.10+.60*sin(a)-.12,Z(s,.62+.32*sin(a*.5)**2)),(.17,.13,.15),W,par=s.h,sub=2) for a in[-pi+.35+i*.24 for i in range(11)]];tube([(-.3,-.6,Z(s,.62)),(0,-.70,Z(s,.74)),(.3,-.6,Z(s,.62))],[.07,.12,.07],s.m('#c87a3a','hair'),s.h);return s
def guard():
    s=Folk('#d89a74','#8a8f98','#5a3a3a','#3a3034',hd=(.70,.66,.76,4.2,-.10),wt=1.18,nose=('wide',1.),ear=.6,skirt=.8,sleeve='#6a6f78',glove='#5a3a24',belt='#3a2418');M=s.m('#a8aeb8','metal',r=.35);box((0,-.52,1.0),(1.2,.12,1.7),s.m('#a8302c'),.05,par=s.b);box((0,-.60,1.1),(.5,.06,.6),s.m('#f2b83a'),.04,(0,.78,0),s.b);cyl((0,0,Z(s,.62)),1.05,1.0,.10,M,par=s.h,n=40);sph((0,0,Z(s,.66)),(.78,.74,.56),M,par=s.h,sub=4);tor((0,0,Z(s,.68)),.77,.05,s.m('#d8a03c','gold'),par=s.h,s=(1,.95,1));C='#3a2418';mustache(s,C,.40,.10,.10);brows(s,C,.08);[sph((q*1.05,0,1.80),(.42,.44,.30),M,par=s.b) for q in(-1,1)];return s
def smith():
    s=Folk('#7a4a30','#6a3a24','#3a3034','#2a2020',hd=(.78,.70,.70,3.0,-.12),wt=1.50,belly=.30,nose=('wide',1.3),ear=1.1,skirt=.5,sleeve='#7a4a30',glove='#5a3a20',belt='#2a1a14');box((0,-.70,.7),(1.4,.14,2.3),s.m('#4a2c1a','leather'),.08,(-.05,0,0),s.b);C='#1a1210';beard(s,C,.40,1.0,11,0,1.);brows(s,C,.11);tor((0,0,Z(s,.62)),.74,.08,s.m('#c8402a'),(-.12,0,0),s.h,(1,.95,1.4));return s
def herbal():
    s=Folk('#c8b090','#4a3a6a','#3a3040','#3a2a24',hd=(.58,.58,.72,2.1,.18),wt=.84,nose=('hook',1.35),ear=1.3,skirt=1.9,sleeve='#5a4a7a',trim='#8a9a4a');C='#b8b4b0';s.cap(C,1.08,.26);curtain(s,C,1.5,-.35,20,.13,.10,1.2);H=s.m('#3a3058');cyl((0,.05,Z(s,.86)),1.15,1.05,.08,H,(.1,0,0),s.h,36);lathe([(.74,0),(.62,.45),(.42,.95),(.26,1.35),(.05,1.7)],H,(0,.05,Z(s,.86)),(.16,0,0),s.h,30);tor((0,.05,Z(s,.96)),.72,.07,s.m('#8a9a4a'),(.1,0,0),s.h);brows(s,C,.06,.18,.24,.36,.05);sph((.24,s.P(.24,Z(s,-.45)),Z(s,-.45)),.05,s.m('#8a6a50','skin'),par=s.h,sub=2);return s
def monk():
    s=Folk('#f0bc9c','#7a5434','#6a4a30','#5a3a24',hd=(.78,.72,.66,2.1,-.04),wt=1.16,belly=.75,nose=('btn',1.5),ear=1.3,skirt=2.0,sleeve='#6a4628',belt='#e8dcb8');cheeks(s,r=.15);H=s.m('#5a3418','hair');[sph((.76*cos(a),.05+.72*sin(a),Z(s,.34)),(.19,.19,.20),H,par=s.h,sub=2) for a in[-pi/2+.55+i*(2*pi-1.1)/18 for i in range(19)]];tor((0,.18,1.86),.78,.24,s.m('#6a4628'),(.15,0,0),s.b,(1.1,1,1));return s
def jester():
    s=Folk('#f4d4b8','#8a2f8a','#e8b030','#2f8a6a',hd=(.60,.56,.76,2.0,.20),wt=.88,nose=('up',1.7),ear=1.2,skirt=.6,sleeve='#e8b030',cuff='#2f8a6a',trim='#e8b030');C=[s.m('#8a2f8a'),s.m('#e8b030'),s.m('#2f8a6a')];superell(.68,.66,.46,2.3,0,Z(s,.58),C[0],s.h,30,16,.08)
    for i,(x,y,z) in enumerate(((-1.15,0,.5),(1.15,0,.5),(0,.9,.9))):tube([(x*.2,y*.2,Z(s,.95)),(x*.6,y*.6,Z(s,1.5)),(x,y,Z(s,1.2)),(x*1.12,y*1.12,Z(s,.7))],[.34,.28,.16,.05],C[i],s.h,8,6);sph((x*1.13,y*1.13,Z(s,.62)),.14,s.m('#f2c84a','gold'),par=s.h)
    [cyl((.78*cos(a),.78*sin(a)*.8,1.72),.18,.02,.5,C[i%3],(pi*.80,0,a+pi/2),s.b,6,0) for i,a in enumerate([j*pi/4 for j in range(8)])];return s
def farmer():
    s=Folk('#d8955f','#a8a04a','#5a6a8a','#5a4028',hd=(.64,.62,.80,2.8,-.06),wt=1.02,nose=('long',.75),ear=1.6,skirt=.4,sleeve='#e8dcc0');C='#c8984a';s.cap(C,1.04,.24);[tube([(x,-.45,Z(s,.7)),(x*1.1,-.70,Z(s,.45)),(x*1.15,-.66,Z(s,.30))],[.10,.09,.01],s.m(C,'hair'),s.h) for x in(-.4,-.2,0,.2,.4)];S=s.m('#e8c870');cyl((0,.02,Z(s,.80)),1.28,1.20,.10,S,(-.06,0,0),s.h,36);lathe([(.74,0),(.70,.38),(.55,.55),(0,.60)],S,(0,.02,Z(s,.80)),(0,0,0),s.h,30);tor((0,.02,Z(s,.90)),.74,.07,s.m('#c8402a'),par=s.h);brows(s,C,.08);[box((q*.40,-.52,1.1),(.16,.10,1.6),s.m('#5a6a8a'),.03,par=s.b) for q in(-1,1)];return s
def noble():
    s=Folk('#f8dcc8','#3a5aa8','#e8e0d0','#8a2430',hd=(.56,.54,.72,2.2,.10),wt=.86,nose=('long',.55),ear=.8,skirt=2.05,neck=.30,sleeve='#7a9ad8',cuff='#f4f0e4',trim='#f2b83a',belt='#d8a03c');C='#e8c060';s.cap(C,1.10,.28);H=s.m('#3a5aa8');lathe([(.60,0),(.42,.7),(.22,1.5),(.06,2.1)],H,(0,.22,Z(s,.72)),(-.45,0,0),s.h,30);tor((0,.16,Z(s,.74)),.60,.08,s.m('#f2b83a','gold'),(-.45,0,0),s.h);tube([(0,1.15,Z(s,.72)+1.9),(0,1.55,Z(s,.6)),(0,1.35,Z(s,-1.4))],[.05,.30,.42],s.m('#f8f4f0'),s.h,10,6);[sph((q*.6,-.05,Z(s,-.25)),.07,s.m('#f4f0ff','paint'),par=s.h,sub=2) for q in(-1,1)];[sph((.40*sin(a),-.46*cos(a),2.02),.07,s.m('#f4f0ff','paint'),par=s.b,sub=2) for a in(-.9,-.6,-.3,0,.3,.6,.9)];return s
def curly():
    s=Folk('#8a5434','#e8b8c8','#f4ead8','#8a4a3a',hd=(.68,.62,.62,2.3,.02),wt=.88,nose=('btn',1.1),ear=.9,skirt=1.2,sleeve='#f8f0e4',trim='#c84a6a');curls(s,'#1c120e',150,4,.22,-.35,1.16);[tube([(q*.1,-.3,Z(s,1.28)),(q*.42,-.32,Z(s,1.55)),(q*.55,-.28,Z(s,1.28)),(q*.1,-.3,Z(s,1.24))],[.05,.15,.14,.05],s.m('#c84a6a'),s.h) for q in(-1,1)];return s
def mum():
    s=Folk('#eab48c','#c89a5a','#e8dcc8','#5a3a24',hd=(.66,.62,.66,2.5,.02),wt=.96,belly=.15,nose=('btn',1.15),ear=1.0,skirt=2.0,sleeve='#f4e8d0',trim='#8a4a2a');C='#b85a24';s.cap(C,1.08,.28);fringe(s,C,7,.20,.18,.13);H=s.m(C,'hair');sph((0,.72,Z(s,.35)),(.42,.36,.42),H,par=s.h);tor((0,.55,Z(s,.35)),.30,.07,s.m('#4a8a5a'),(pi/2,0,0),s.h);apron(s,'#f4eee0',.3);return s
def fisher():
    s=Folk('#c88a64','#2f5a6a','#4a5a4a','#3a3a30',hd=(.74,.68,.70,2.7,.08),wt=1.10,nose=('hook',.9),ear=1.2,skirt=.4,sleeve='#d8d0b8');C='#8a8a84';beard(s,C,.30,1.02,13,0,.9,3);brows(s,C,.09);B=s.m('#c85a2a');superell(.80,.76,.56,2.4,0,Z(s,.62),B,s.h,30,18,.05);tor((0,.04,Z(s,.45)),.74,.13,s.m('#a84a22'),par=s.h);sph((0,.06,Z(s,1.40)),.15,s.m('#e8dcc0'),par=s.h);return s
def nurse(seed): # everyone else : drawn at random, but every head is another shape
    r=random.Random(seed);sk=r.choice(['#f4ccb0','#eab48c','#d89a74','#c88a64','#a86a44','#8a5434','#6a4028','#f0bc9c']);tp=r.choice(['#a84a3a','#4a7a8a','#8a8a3a','#6a4a7a','#c89a4a','#3a6a4a','#b87a8a','#5a5a7a','#d8c8a8','#7a3a3a']);C=r.choice(['#2a1c16','#5a3418','#8a5a2a','#c8903a','#b84a1c','#a8a49c','#1a1414','#e0c070']);w=r.uniform(.54,.86);fem=r.random()<.45
    s=Folk(sk,tp,r.choice(['#5a4a3a','#4a4a5a','#6a5a48']),'#4a3224',hd=(w,.60+.12*r.random(),r.uniform(.58,.84),r.choice([2.0,2.3,2.7,3.2,4.0]),r.uniform(-.18,.20)),wt=r.uniform(.84,1.28),belly=r.choice([0,0,.2,.5,.8]),nose=(r.choice(['btn','big','long','hook','wide','up']),r.uniform(.8,1.4)),ear=r.uniform(.7,1.7),skirt=r.uniform(1.6,2.05) if fem else r.uniform(.4,1.),sleeve=r.choice([None,'#e8dcc0','#c8b890']),neck=r.choice([0,0,0,.25,.4]),trim=r.choice([None,'#e8dcc0','#d8a83c']))
    k=r.randrange(8) if fem else 10+r.randrange(8)
    if k<2:s.cap(C,1.08,.3);curtain(s,C,r.uniform(.8,1.7),-.35,20,.14,.05,1.12);fringe(s,C,7,.24,r.uniform(-.15,.15))
    elif k<4:curls(s,C,130,seed,.20,-.3,1.14)
    elif k<6:W=s.m(r.choice(['#f0e8d8','#c8a0a0','#a0b0c0']));superell(w*1.12,.74,.62,2.3,0,Z(s,.45),W,s.h,30,18,.14);fringe(s,C,5,.12,.1,.10)
    elif k<8:s.cap(C,1.08,.3);sph((0,.35,Z(s,1.2)),(.36,.36,.36),s.m(C,'hair'),par=s.h);fringe(s,C,6,.2,-.12)
    elif k<12:s.cap(C,1.05,.32);tufts(s,C,40,seed,(.15,.45),.3);r.random()<.5 and beard(s,C,r.uniform(.2,.6),1.,11,0,1,seed)
    elif k<14:H=s.m(r.choice(['#7a3a2a','#3a5a4a','#4a4a6a','#a87a3a']));superell(w*1.14,.76,.50,2.4,.05,Z(s,.62),H,s.h,30,16,.06);tor((0,.04,Z(s,.42)),w*1.1,.10,s.m('#d8c8a0'),par=s.h);mustache(s,C,.34,.09,r.uniform(-.1,.15))
    elif k<16:beard(s,C,r.uniform(.4,1.),1.,11,r.random()<.4,1,seed);[sph((q*w*.98,.1,Z(s,.25)),(.14,.3,.25),s.m(C,'hair'),par=s.h) for q in(-1,1)]
    else:H=s.m(tp);superell(w*1.20,.84,.80,2.4,0,Z(s,.22),H,s.h,32,18,.24);fringe(s,C,6,.15,.1,.11)
    r.random()<.6 and brows(s,C,r.uniform(.05,.11));r.random()<.3 and cheeks(s);r.random()<.3 and scarfy(s,r.choice(['#c8402a','#3a6a8a','#d8a83c']));fem and r.random()<.5 and apron(s,'#f0e8d8',s.hd[0]*.5);return s
# ------------------------------------------------------------------ faces
from PIL import Image,ImageDraw
EX=dict(calm=dict(),blink=dict(lid=0),smile=dict(m='smile'),happy=dict(lid=-1,m='grin'),wide=dict(lid=1.3,pu=.72,br=1.1,m='o'),scream=dict(lid=1.35,pu=.62,br=1.3,til=-1.,m='scream'),laugh=dict(lid=-1,m='laugh',br=.6),open=dict(m='open',br=.4),angry=dict(lid=.62,br=-.5,til=1.2,m='frown'),stare=dict(lid=1.1,pu=.8,m='flat'),sad=dict(lid=.7,br=.4,til=-1.2,m='sad'),cry=dict(lid=-2,br=.4,til=-1.3,m='wail'),side=dict(look=(1,0),br=.3),sidel=dict(look=(-1,0),br=.3),up=dict(look=(0,1),br=.8,m='o'),down=dict(look=(0,-1),lid=.8),teeth=dict(lid=1.1,pu=.8,br=.6,til=-1,m='teeth'),smug=dict(lid=.5,br=.3,m='smirk'))
def face7(path,ex,iris='#5a3a1e',lidc='#c88a68',browc='#4a2a16',ew=8.2,eh=8.8,dx=18.5,ey=45,bw=1.,lash=0,frk=0,wr=0,mw=1.,rnd=1.,lip=None,by=0,gap=0):
    q=dict(lid=1,pu=1,br=0,til=0,look=(0,0),m='flat');q.update(EX[ex]);N=1400;u=N/100;im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im);ink=(44,24,20,255);h2=lambda c,k=1.:tuple(int(min(255,int(c[i:i+2],16)*k)) for i in(1,3,5))+(255,)
    def ln(P,w,c=ink):P=[(x*u,y*u) for x,y in P];d.line(P,fill=c,width=int(w*u),joint='curve');[d.ellipse((x-w*u/2,y-w*u/2,x+w*u/2,y+w*u/2),fill=c) for x,y in(P[0],P[-1])]
    for s in(-1,1):
        X=50+s*dx;Y=ey;L=q['lid']
        if L==-1:ln([(X-ew+2*ew*i/20,Y+3-5.5*sin(pi*i/20)) for i in range(21)],2.3)
        elif L==-2:ln([(X-ew+2*ew*i/20,Y+4*sin(pi*i/20)) for i in range(21)],2.3);[d.ellipse(((X+s*3-2.6)*u,(Y+7+k*9-2.8)*u,(X+s*3+2.6)*u,(Y+7+k*9+4)*u),fill=(120,200,240,235)) for k in(0,1)]
        elif L==0:ln([(X-ew+2*ew*i/20,Y+2.6*sin(pi*i/20)+1) for i in range(21)],2.2)
        else:
            H=eh*min(1.22,.55+.55*L);pts=[(X+ew*math.copysign(abs(cos(a))**(2/(2*rnd)),cos(a)),Y+H*sin(a)) for a in[2*pi*i/60 for i in range(60)]];mk=Image.new('L',(N,N),0);ImageDraw.Draw(mk).polygon([(x*u,y*u) for x,y in pts],fill=255);ly=Image.new('RGBA',(N,N),(252,249,242,255));e=ImageDraw.Draw(ly);R0=min(ew,eh)*.74*(.55+.45*q['pu']);ix=X+q['look'][0]*(ew-R0)*.9-s*.8;iy=Y-q['look'][1]*(H-R0)*.9
            C=h2(iris);el=lambda x,y,a,c:e.ellipse(((x-a)*u,(y-a)*u,(x+a)*u,(y+a)*u),fill=c);el(ix,iy,R0,h2(iris,.45));el(ix,iy,R0*.88,C);e.pieslice(((ix-R0*.86)*u,(iy-R0*.86)*u,(ix+R0*.86)*u,(iy+R0*.86)*u),25,155,fill=h2(iris,1.5));el(ix,iy,R0*.55*q['pu']**.5,(16,10,12,255));el(ix+R0*.32,iy-R0*.40,R0*.30,(255,255,255,255));el(ix-R0*.36,iy+R0*.34,R0*.13,(255,255,255,210))
            for i in range(14):e.line([((X-ew-2)*u,(Y-H+i*.25)*u),((X+ew+2)*u,(Y-H+i*.25)*u)],fill=(120,90,90,255) if i<0 else (200-0,190,188,255) if i<3 else None or (252,249,242,0),width=1) if i<3 else None
            if L<.95:k=(1-L)*1.5;yl=Y-H+2*H*k*.55;tl=q['til']*H*.30;yi,yo=yl+tl,yl-tl;xi,xo=X-s*(ew+2),X+s*(ew+2);e.polygon([(xi*u,(Y-H-4)*u),(xo*u,(Y-H-4)*u),(xo*u,yo*u),(xi*u,yi*u)],fill=h2(lidc))
            im.paste(ly,(0,0),mk);d=ImageDraw.Draw(im);ln(pts[30:]+[pts[0]],2.0) if L>=.95 else ln([(X-s*ew*.96,yi+(yo-yi)*.02),(X+s*ew*.96,yo-(yo-yi)*.02)],2.0);ln(pts[4:27],.7,(90,55,45,200))
            if lash:[ln([(X+s*ew*.8,Y-H*(.55+.2*j)),(X+s*(ew+3.4-j),Y-H*(.85+.28*j))],1.3) for j in(0,1)]
        yb=ey-eh-6.0-by-q['br']*3.4;ln([(X-s*8.2+s*16.4*i/14,yb+q['til']*3.4*(1-2*i/14)-2.0*sin(pi*i/14)) for i in range(15)],3.0*bw,h2(browc)) if bw else None
        if wr:[ln([(X-ew*.7+1.4*ew*.05*i*1.0,ey+eh+3+j*3.0+1.6*sin(pi*i/20)) for i in range(21)],.75,h2(lidc,.80)) for j in range(wr)];[ln([(X+s*(ew+2),ey-1+j*3),(X+s*(ew+6),ey-3+j*5)],.8,h2(lidc,.80)) for j in(0,1)]
        if frk:[d.ellipse(((50+s*(dx+a)-.9)*u,(ey+16+b-.9)*u,(50+s*(dx+a)+.9)*u,(ey+16+b+.9)*u),fill=h2(lidc,.78)) for a,b in((-5,0),(-1,2.4),(3,-.4),(6,2.6),(1,-2.6))]
    m=q['m'];Y=74
    if m in('smile','flat','smirk','frown','sad'):
        k=dict(smile=4,flat=.3,smirk=0,frown=-2.6,sad=-3.4)[m];w=(8.5 if m!='flat' else 6.5)*mw;P=[(50-w+2*w*i/20,Y+k*sin(pi*i/20)-(2.6*(i/20)**2 if m=='smirk' else 0)) for i in range(21)]
        if lip:ln([(x,y+1) for x,y in P],3.6,h2(lip))
        ln(P,1.9)
    else:
        w,h,kind=dict(grin=(11,7,'d'),laugh=(13,12,'d'),open=(8,8,'d'),o=(4.6,6.2,'o'),scream=(11,12,'s'),wail=(12,10,'s'),teeth=(11,5,'t'))[m];w*=mw;Q=[]
        for i in range(80):
            a=2*pi*i/80;sy=sin(a);Q.append((50+w*(cos(a) if kind!='s' else math.copysign(abs(cos(a))**.8,cos(a))*(1+.16*sy)),Y+(h*sy if kind in('o','s') else h*math.copysign(abs(sy)**.5,sy) if kind=='t' else h*(sy if sy>0 else .12*sy)-1)))
        mk=Image.new('L',(N,N),0);ImageDraw.Draw(mk).polygon([(x*u,y*u) for x,y in Q],fill=255);ly=Image.new('RGBA',(N,N),(74,20,26,255));e=ImageDraw.Draw(ly);y0=min(y for _,y in Q);y1=max(y for _,y in Q)
        if kind!='o':e.ellipse(((50-w*.62)*u,(y1-h*.55)*u,(50+w*.62)*u,(y1+h*.7)*u),fill=(222,96,100,255));e.rectangle((0,y0*u,N,(y0+(h*.42 if kind!='t' else 99))*u),fill=(254,250,242,255))
        if kind=='t':[e.line(((50+x)*u,0,(50+x)*u,N),fill=(120,80,76,255),width=8) for x in(-7,-3.5,0,3.5,7)];e.line((0,Y*u,N,Y*u),fill=(120,80,76,255),width=8)
        if gap and kind!='o':e.rectangle(((50-2.2)*u,y0*u,(50+2.2)*u,(y0+h*.45)*u),fill=(74,20,26,255))
        im.paste(ly,(0,0),mk);d=ImageDraw.Draw(im);ln(Q+[Q[0]],1.6)
    im.resize((700,700),Image.LANCZOS).save(path)
CH=[('milo',milo,dict(iris='#5a8a3a',lidc='#d89a74',browc='#a8501c',ew=8.8,eh=9.8,frk=1)),('baker',baker,dict(iris='#4a6a8a',lidc='#d8947a',browc='#5a3018',ew=6.8,eh=6.8,dx=16,bw=0,mw=.9)),('twina',lambda:twin(0),dict(iris='#c87a1a',lidc='#e0aa8c',browc='#b83a12',ew=8.6,eh=7.4,rnd=.8,lash=1,frk=1,bw=.7)),('twinb',lambda:twin(1),dict(iris='#c87a1a',lidc='#e0aa8c',browc='#b83a12',ew=8.6,eh=7.4,rnd=.8,lash=1,frk=1,bw=.7)),
('grandpa',grandpa,dict(iris='#6a8aa0',lidc='#c08a6e',browc='#f0ece2',ew=6.6,eh=5.8,dx=17,wr=3,bw=0,mw=.7)),('king',king,dict(iris='#c88a1a',lidc='#cc9068',browc='#b86a14',ew=7.4,eh=6.4,dx=18,bw=0,mw=.9)),('bruno',bruno,dict(iris='#5a5048',lidc='#c0805c',browc='#2a1c16',ew=5.8,eh=5.6,dx=16,bw=0,mw=1.3,gap=1)),('longl',longl,dict(iris='#7a4a1e',lidc='#cca070',browc='#6a3a14',ew=8.0,eh=9.6,dx=20,lash=1,frk=1,ey=42)),('eleph',eleph,dict(iris='#4a5a6a',lidc='#a88472',browc='#5a5a62',ew=5.6,eh=5.8,dx=20,wr=2,bw=0)),('wash',wash,dict(iris='#3a7a9a',lidc='#dca08a',browc='#a85a24',ew=7.8,eh=8.0,lash=1,lip='#d8605a',bw=.8)),
('guard',guard,dict(iris='#6a5a3a',lidc='#ba7c58',browc='#3a2418',ew=6.8,eh=5.6,dx=17,bw=0)),('smith',smith,dict(iris='#8a5a1e',lidc='#5c3420',browc='#1a1210',ew=7.2,eh=6.8,bw=0)),('herbal',herbal,dict(iris='#6aa03a',lidc='#a89070',browc='#a8a4a0',ew=7.6,eh=6.4,dx=19,wr=2,lash=1,bw=0)),('monk',monk,dict(iris='#6a4a2a',lidc='#d49a7a',browc='#5a3418',ew=6.4,eh=7.2,dx=15)),('jester',jester,dict(iris='#8a3aa0',lidc='#dcb494',browc='#6a2a6a',ew=8.6,eh=9.0,dx=20,by=3,mw=1.4)),('farmer',farmer,dict(iris='#4a7aa0',lidc='#b87848',browc='#a87830',ew=6.6,eh=8.0,dx=15,gap=1,bw=0)),
('noble',noble,dict(iris='#3a6ac0',lidc='#a0b0e0',browc='#b8903a',ew=8.4,eh=7.0,dx=19,lash=1,lip='#c83048',bw=.6,by=2,mw=.6)),('curly',curly,dict(iris='#6a3a1a',lidc='#6c3e24',browc='#1c120e',ew=9.0,eh=10.0,lash=1)),('mum',mum,dict(iris='#5a8a3a',lidc='#d89a74',browc='#a04a1c',ew=8.0,eh=8.4,lash=1,frk=1,lip='#c85a4a')),('fisher',fisher,dict(iris='#3a8a9a',lidc='#aa7050',browc='#8a8a84',ew=6.6,eh=6.4,wr=2,bw=0))]
_r=random.Random(77)
for i in range(16):
    CH.append((f'f{i}',(lambda i=i:nurse(500+i)),dict(iris=_r.choice(['#5a3a1e','#3a6a9a','#4a7a3a','#7a6a4a','#8a5a1e']),lidc='#b88a68',browc=_r.choice(['#2a1c16','#6a4a2a','#8a5a2a']),ew=_r.uniform(5.8,9.0),eh=_r.uniform(5.8,9.6),dx=_r.uniform(15,20.5),rnd=_r.uniform(.8,1.15),lash=_r.random()<.4,frk=_r.random()<.25,wr=_r.choice([0,0,0,1,2]),bw=_r.uniform(.6,1.4),mw=_r.uniform(.7,1.4))))
if __name__=='__main__':
    INF={}
    for n,f,kw in CH:
        if ONLY and n not in ONLY:continue
        reset();h=f();hd=h.hd;zc=h.zc;exp_hero(h,n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[zc];json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,'corps',flush=True)
        main=n[0]!='f' or n=='farmer' or n=='fisher'
        if __import__('os').environ.get('NF'):print(n,'ok');continue
        for e in(EX if main else ['calm','smile','happy','wide','scream','laugh','open','stare']):face7(f'{OUT}/face_{n}_{e}.png',e,**kw)
        print(n,'ok',flush=True)
