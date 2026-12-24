# "The Bell" cast : square people of the white town
import sys
_AR=sys.argv[1:]
_s=open('/home/claude/bl/folk9.py').read();_i=_s.index("if __name__=='__main__':")
exec(_s[:_i].replace("Gl=m(glove,'leather')","Gl=m(glove,'fabric')"));_main=_s[_i:];_A=_AR
def buttons(s,c,n=4,x=.0,z0=1.55,dz=.36,y=None):
    TD=.50+.20*s.belly;[cyl((q*x,s.cy*.8-TD*1.0-.02,z0-i*dz),.075,.075,.07,s.m(c,'gold'),(pi/2,0,0),s.b,12,0) for i in range(n) for q in((-1,1) if x else (1,))]
def collar(s,c):box((0,-.02,1.96),(1.02*s.wt,.98,.22),s.m(c),.09,par=s.b)
def shawl(s,c,c2=None):
    W=.86*s.wt;loft(s.b,s.m(c),[(1.10,0,s.cy,W*1.20,.66+.2*s.belly),(1.14,0,s.cy,W*1.27,.72+.2*s.belly),(1.5,0,s.cy,W*1.24,.70+.18*s.belly),(1.92,0,s.cy*.6,W*1.06,.62),(2.0,0,s.cy*.6,W*.82,.5)],72,6.)
    if c2:loft(s.b,s.m(c2),[(1.06,0,s.cy,W*1.24,.70+.2*s.belly),(1.10,0,s.cy,W*1.30,.75+.2*s.belly),(1.20,0,s.cy,W*1.30,.75+.2*s.belly),(1.24,0,s.cy,W*1.24,.70+.2*s.belly)],72,6.)
def hatbox(s,c,h=.5,k=1.08,z=.62,band=None,brim=0,r=.12):
    w,d,hh,e,tp=s.hd;box((0,.02,Z(s,z)+h/2),(2*w*k,2*d*k,h),s.m(c),r,par=s.h,seg=4)
    if band:box((0,.02,Z(s,z)+.10),(2*w*k+.05,2*d*k+.05,.16),s.m(band),.05,par=s.h)
    if brim:box((0,.02,Z(s,z)+.02),(2*w*k+2*brim,2*d*k+2*brim,.09),s.m(c),.04,par=s.h)
def hood(s,c):
    w,d,hh,e,tp=s.hd;K=s.m(c)
    box((0,.10,Z(s,1.0)+.03),(2*w+.26,2*d+.20,.24),K,.11,par=s.h,seg=5);box((0,d+.05,s.zc),(2*w+.26,.24,2*hh+.10),K,.11,par=s.h,seg=5);[box((q*(w+.08),.12,s.zc),(.18,2*d-.02,2*hh+.06),K,.08,par=s.h,seg=5) for q in(-1,1)]
def nell():
    s=Folk('#f4c3a2','#c9271c','#e9dcc2','#6a3a22',hd=(.70,.64,.66,2.9,.04),skirt=1.05,sleeve='#c9271c',cuff='#f6ecd8',trim='#f6ecd8',glove='#f2c14a',belt='#7a3a20',wt=.96);C='#4a2214';s.cap(C,1.05,.32);tufts(s,C,44,15,(.28,.46),.10);fringe(s,C,8,.17,-.07,.15,.80);buttons(s,'#e8b84a',3,0,1.45,.40);collar(s,'#f6ecd8')
    for q in(-1,1):box((q*.77,.10,Z(s,-.18)),(.20,.26,.20),s.m('#f2c14a'),.07,par=s.h)
    return s
def amos():
    s=Folk('#d9a283','#24406e','#3a3a48','#3a2a20',hd=(.64,.62,.76,2.4,.14),wt=1.02,belly=.10,skirt=1.55,sleeve='#24406e',cuff='#e8b84a',belt='#4a2c1a',trim='#e8b84a',neck=.06);W_='#f6f2ea';buttons(s,'#e8b84a',4,.34);collar(s,'#1b3058');mustache(s,W_,.56,.15,.02);H=s.m(W_,'hair')
    for q in(-1,1):
        box((q*.68,.12,Z(s,-.02)),(.20,.62,.92),H,.09,par=s.h,seg=4);[strand([(q*.70,-.22+.2*i,Z(s,.35)),(q*.80,-.24+.2*i,Z(s,.0)),(q*.78,-.26+.2*i,Z(s,-.62))],[.10,.14,.03],H,s.h) for i in range(5)]
    box((0,.60,Z(s,-.15)),(1.24,.20,.95),H,.09,par=s.h,seg=4);K=s.m('#2f7a78');box((0,.03,Z(s,.86)),(1.40,1.36,.62),K,.24,par=s.h,seg=6);box((0,.03,Z(s,.56)),(1.46,1.42,.26),s.m('#3a918e'),.10,par=s.h,seg=4);[box((-.62+i*.155,-.70,Z(s,.56)),(.05,.04,.24),s.m('#2a6a68'),.015,par=s.h) for i in range(9)]
    return s
def ilo():
    s=Folk('#8a5638','#e8a92a','#3a3a5a','#4a2c1a',hd=(.70,.64,.66,2.9,.04),skirt=.95,sleeve='#e8a92a',cuff='#f6ecd8',trim='#f6ecd8',glove='#3a8a8a',belt='#5a3a20',wt=.96);C='#1c1210';s.cap(C,1.03,.30);curls(s,C,60,3) if 0 else tufts(s,C,70,31,(.14,.24),.6,0,.12,.1,-.4);hood(s,'#e8a92a');buttons(s,'#c8d8e0',3,0,1.45,.40);return s
def sailor():
    s=Folk('#e6a887','#f0ece0','#2a3f66','#3a2a20',hd=(.80,.70,.68,3,-.06),wt=1.24,belly=.4,skirt=.35,sleeve='#f0ece0',belt='#c87a2a');[loft(s.b,s.m('#2f5a94'),[(z,0,s.cy*.9,.86*1.24*1.0,.60),(z+.02,0,s.cy*.9,.86*1.24*1.035,.62),(z+.16,0,s.cy*.9,.86*1.24*1.035,.62),(z+.18,0,s.cy*.9,.86*1.24,.60)],72,7.) for z in(.62,1.02,1.42)];C='#d8782a';beard(s,C,.55,1.0,12,0,1.2);hatbox(s,'#f4f0e6',.34,1.06,.66,'#2f5a94');sph((0,.02,Z(s,1.36)),(.20,.20,.20),s.m('#e8a030'),par=s.h);return s
def aunt():
    s=Folk('#f0c0a2','#4a8f8c','#e8dcc8','#5a3a2a',hd=(.74,.66,.64,2.5,-.08),wt=1.14,belly=.5,skirt=2.0,sleeve='#4a8f8c',trim='#e8d8b0');C='#8a8488';s.cap(C,1.08,.34);fringe(s,C,6,.20,.12,.12);sph((0,.20,Z(s,1.28)),(.44,.42,.36),s.m(C,'hair'),par=s.h);shawl(s,'#d8a24a','#f0e2bc');return s
def fishw():
    s=Folk('#c98a62','#6a7fb8','#e0d0b8','#4a3426',hd=(.70,.64,.70,2.5,0),wt=1.08,belly=.3,skirt=1.9,sleeve='#e8dcc4',trim='#f0b83a');apron(s,'#e8ecec',.8);hood(s,'#f0b83a');box((0,-.62,Z(s,-1.0)),(.34,.20,.24),s.m('#f0b83a'),.06,par=s.h);return s
def potter():
    s=Folk('#b8744e','#e0cdb0','#7a5a40','#3a2a20',hd=(.78,.70,.72,2.6,-.06),wt=1.30,belly=.55,skirt=.6,sleeve='#b8744e',glove='#b8744e');apron(s,'#9a6244',1.0);C='#2a1a14';mustache(s,C,.44,.13,.06);return s
def postman():
    s=Folk('#f0c4a6','#3a6fa8','#2f4668','#2a2220',hd=(.60,.58,.80,2.4,.06),wt=.90,neck=.2,skirt=.7,sleeve='#3a6fa8',cuff='#f0d060',belt='#6a4024',trim='#f0d060');hatbox(s,'#3a6fa8',.40,1.05,.70,'#f0d060');box((0,-.74,Z(s,.68)),(1.0,.5,.08),s.m('#22304a','leather'),.03,(.18,0,0),s.h);box((1.02,-.05,.35),(.34,1.0,.85),s.m('#8a5a30','leather'),.08,par=s.b);tube([(-.72,-.45,1.9),(.2,-.68,1.2),(.95,-.35,.7)],[.07]*3,s.m('#8a5a30','leather'),s.b);C='#6a3a1e';tufts(s,C,20,9,(.12,.2),.2,0,.10,-.3,-.5) if 0 else None;return s
def painter():
    s=Folk('#f6d2b8','#e8e4da','#6a5a8a','#4a3028',hd=(.64,.60,.70,2.3,.08),wt=.92,skirt=.9,sleeve='#e8e4da');C='#c86a2a';s.cap(C,1.06,.28);curtain(s,C,.72,-.3,18,.13,.06,1.12);box((.12,.04,Z(s,1.12)),(1.62,1.56,.30),s.m('#6a4a9a'),.14,(0,.10,0),s.h,5);r=random.Random(3);[sph((r.uniform(-.7,.7),-.53,r.uniform(.4,1.7)),(.10,.03,.10),s.m(r.choice(['#e8a030','#2f8f9a','#e86a9a','#4a9a4a','#6a4a9a'])),par=s.b,sub=2) for i in range(12)];return s
def widow():
    s=Folk('#e8cdb8','#2c2a38','#2c2a38','#1c1a20',hd=(.56,.54,.76,2.3,.10),wt=.86,neck=.2,skirt=2.05,sleeve='#2c2a38',trim='#8a88a0');C='#f0ede6';s.cap(C,1.08,.30);curtain(s,C,1.1,-.35,20,.12,.05,1.12);hatbox(s,'#2c2a38',.30,1.10,.84,'#8a88a0',.34);return s
def gardener():
    s=Folk('#d89a70','#6a9a4a','#8a6a44','#5a4028',hd=(.72,.66,.66,2.4,0),wt=1.10,belly=.3,skirt=.7,sleeve='#f0e4c8',belt='#5a3a20');apron(s,'#4a7a3a',.8);C='#5a3418';s.cap(C,1.04,.24);cyl((0,.02,Z(s,.80)),1.30,1.24,.11,s.m('#ecd08a'),(-.05,0,0),s.h,36);box((0,.02,Z(s,1.12)),(1.30,1.24,.46),s.m('#ecd08a'),.18,par=s.h,seg=5);[sph((.72*cos(a),.02+.70*sin(a),Z(s,.96)),(.16,.16,.13),s.m(['#e86a9a','#f0c030','#f4f0e6','#8a5ad0'][i%4]),par=s.h,sub=2) for i,a in enumerate([j*.52 for j in range(12)])];return s
def aviboy():
    s=Folk('#f2c6a4','#8a6238','#4a5a7a','#3a2a20',hd=(.70,.64,.66,2.7,.04),wt=.96,skirt=.35,sleeve='#8a6238',cuff='#f0e8d8',trim='#f0e8d8');hood(s,'#7a4c2a');[(cyl((q*.30,-.74,Z(s,.78)),.24,.24,.14,s.m('#d8b04a','gold'),(pi/2,0,0),s.h,20,0),cyl((q*.30,-.80,Z(s,.78)),.18,.18,.08,s.m('#5ab0c0','paint'),(pi/2,0,0),s.h,20,0)) for q in(-1,1)];tube([(-.78,-.3,Z(s,.78)),(0,-.70,Z(s,.78)),(.78,-.3,Z(s,.78))],[.06]*3,s.m('#3a2418','leather'),s.h);return s
def bosun():
    s=Folk('#8a5434','#2f6a5a','#4a3a30','#2a1e18',hd=(.86,.72,.70,3,-.10),wt=1.42,belly=.7,skirt=1.1,sleeve='#f0e8d4',cuff='#2f6a5a',belt='#2a1a14',trim='#e0b040');C='#1a1210';beard(s,C,.75,1.0,13,0,1.4);buttons(s,'#e0b040',3,.40);hatbox(s,'#2f6a5a',.36,1.08,.70,'#e0b040',.0);box((0,.02,Z(s,.78)),(2.5,1.0,.34),s.m('#2f6a5a'),.12,par=s.h,seg=4);return s
def lampl():
    s=Folk('#ecc8ae','#6a5a3a','#3a3a40','#2a2220',hd=(.56,.54,.84,2.3,.02),wt=.80,neck=.45,skirt=1.3,sleeve='#6a5a3a',trim='#e8d8a8');C='#c8a050';s.cap(C,1.05,.26);tufts(s,C,24,13,(.2,.34),.0,0,.12,-.1,-.4);hatbox(s,'#3a3a48',.95,1.02,.80,'#e8a838',.24,.08);scarfy(s,'#e8a838');return s
def weaver():
    s=Folk('#a8683e','#d87a4a','#4a3a5a','#5a3a24',hd=(.70,.62,.68,2.4,.06),wt=1.0,skirt=1.8,sleeve='#f0dcc0',trim='#4a9aa0');C='#241612';s.cap(C,1.08,.30);[tube([(q*.60,-.35,Z(s,.62)),(0,-.55,Z(s,.98)),(-q*.3,-.4,Z(s,1.05))],[.13,.15,.10],s.m(C,'hair'),s.h) for q in(-1,1)];shawl(s,'#4a9aa0','#f0c860');return s
def diver():
    s=Folk('#e8b898','#c8903a','#7a6a4a','#5a4a3a',hd=(.74,.68,.68,2.4,0),wt=1.22,belly=.3,skirt=.3,sleeve='#c8903a',glove='#8a5a30',belt='#4a3424');M=s.m('#c87a3a','metal',r=.35);loft(s.b,M,[(1.62,0,0,1.02,.70),(1.70,0,0,1.10,.78),(1.96,0,0,1.02,.72),(2.06,0,0,.80,.60)],60,4.);box((0,.12,Z(s,1.0)),(1.78,1.55,.36),M,.17,par=s.h,seg=5);box((0,.74,s.zc),(1.78,.26,1.6),M,.12,par=s.h);[(box((q*.82,.14,s.zc),(.18,1.36,1.5),M,.08,par=s.h),cyl((q*.93,.10,s.zc),.26,.26,.10,s.m('#e0b050','gold'),(0,pi/2,0),s.h,18,0)) for q in(-1,1)];return s
def sweep():
    s=Folk('#d8aa8c','#3a3638','#2c2a2c','#1a1818',hd=(.62,.60,.72,2.5,.04),wt=.94,skirt=.5,sleeve='#4a4648');C='#8a3a1a' if 0 else '#7a6a5a';tufts(s,C,40,23,(.2,.4),.8);hatbox(s,'#2c2a2e',.42,.96,.84,'#8a88a0',.16,.10);scarfy(s,'#8ab0c8');return s
def oldy():
    s=Folk('#d8a88c','#8a6a9a','#6a5a5a','#4a3a34',hd=(.72,.66,.62,2.3,-.04),wt=1.02,belly=.35,skirt=1.95,sleeve='#8a6a9a',trim='#f0e8d8');hood(s,'#f0e8d8');shawl(s,'#6a8ab0','#f0e8d8');return s
def music():
    s=Folk('#6a3e28','#8a4a7a','#e0d0a8','#3a2418',hd=(.68,.62,.70,2.4,.06),wt=1.0,skirt=.5,sleeve='#f4ecd8',cuff='#8a4a7a',trim='#f0c040');C='#1a100c';r=random.Random(5);H=s.m(C,'hair')
    for i in range(90):
        z=1-1.25*(i+.5)/90;a=i*2.39996;q=math.sqrt(max(0,1-z*z));u=V((q*cos(a),q*sin(a),z))
        if u.y<-.35 and z<.45:continue
        sph(tuple(u*(s.rad(u)+.10)+V((0,.05,s.zc))),(.24,.24,.24),H,par=s.h,sub=2)
    return s
def clerk():
    s=Folk('#f4d0b4','#5a8a5a','#4a4a3a','#3a2a20',hd=(.78,.70,.66,2.6,-.04),wt=1.26,belly=.8,skirt=.5,sleeve='#5a8a5a',trim='#f4ecd8');C='#e0b860';s.cap(C,1.04,.22,.06,.8);buttons(s,'#e0c060',3);mustache(s,C,.36,.12,.10);return s
def gran2():
    s=Folk('#7a4a30','#e0a050','#4a3a40','#3a2a24',hd=(.70,.64,.70,2.4,0),wt=1.0,skirt=1.85,sleeve='#e0a050',trim='#3a8a8a');C='#d8d4cc';r=random.Random(9);H=s.m(C,'hair');[sph(tuple((lambda u:u*(s.rad(u)+.06)+V((0,.05,s.zc)))(V((math.sqrt(max(0,1-z*z))*cos(a),math.sqrt(max(0,1-z*z))*sin(a),z)))),(.20,.20,.20),H,par=s.h,sub=2) for z,a in[(1-1.1*(i+.5)/70,i*2.39996) for i in range(70)] if not(math.sin(a)*math.sqrt(max(0,1-z*z))<-.35 and z<.5)];tor((0,.02,Z(s,.62)),.74,.09,s.m('#3a8a8a'),(-.1,0,0),s.h,(1,.95,1.6));return s
k_=lambda iris,br,**o:dict(iris=iris,browc=br,lidc='#000000',**o)
CH=[('nell',nell,k_('#8a5a24','#4a2214',ew=9.4,eh=10.4,lash=1,frk=1,bw=.8)),('amos',amos,k_('#6a9ab8','#f6f2ea',ew=7,eh=6.4,dx=17,wr=3,bw=1.7,mw=.8)),('ilo',ilo,k_('#5a3416','#1c1210',ew=9.4,eh=10.2,bw=.9)),
('sailor',sailor,k_('#3a7ab0','#d8782a',bw=1.3)),('aunt',aunt,k_('#5a6a7a','#8a8488',wr=1,lash=1)),('fishw',fishw,k_('#4a3018','#3a2218',lash=1,lip='#b8504a')),('potter',potter,k_('#4a3018','#2a1a14',bw=1.4)),('postman',postman,k_('#4a7a4a','#6a3a1e',ew=6.4)),('painter',painter,k_('#5a9a8a','#c86a2a',ew=9,eh=9.4,frk=1,lash=1)),('widow',widow,k_('#7a7a9a','#d8d4cc',wr=2,lash=1,ew=7,eh=6)),('gardener',gardener,k_('#6a4a24','#5a3418',frk=1)),('aviboy',aviboy,k_('#3a6a9a','#6a4a2a',ew=9,eh=9.6,gap=1)),('bosun',bosun,k_('#3a2414','#1a1210',bw=1.5,ew=6.6)),('lampl',lampl,k_('#8a7a3a','#c8a050',ew=8,eh=7)),('weaver',weaver,k_('#3a2414','#241612',lash=1,lip='#b8504a')),('diver',diver,k_('#4a8aa0','#8a5a30',bw=1.2)),('sweep',sweep,k_('#5a7a8a','#4a4038')),('oldy',oldy,k_('#6a5a4a','#c8c0b8',wr=3,ew=6.4,eh=5.6)),('music',music,k_('#3a2010','#1a100c',ew=8.6,eh=8.4)),('clerk',clerk,k_('#4a7aa8','#c89a40',ew=6,eh=6)),('gran2',gran2,k_('#3a2414','#b8b4ac',wr=3))]
_main=_main.replace("main=not(n[0]=='f' and n[1:].isdigit())","main=n in('nell','amos','ilo')")
exec(_main)
