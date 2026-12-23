import sys;ONLY=sys.argv[1:];sys.argv=[sys.argv[0]]
_s=open('/home/claude/bl/chars5.py').read();_s=_s[_s.index("src=open("):_s.index("def dad(hel)")];exec(_s.replace("import sys;",""))
_t=open('/home/claude/bl/chars5.py').read();exec(_t[_t.index("def faces(pre"):_t.index("C=['calm'")])
import sky
from sky import container
KS=['g','b','h','a0','f0','a1','f1','l0','l1'];PR={'g':None,'b':'g','h':'b','a0':'b','f0':'a0','a1':'b','f1':'a1','l0':'g','l1':'g'}
def G_(s,**x):
    d=dict(g=s.g,b=s.b,h=s.h,a0=s.arm[0][0],f0=s.arm[0][1],a1=s.arm[1][0],f1=s.arm[1][1],l0=s.leg[0],l1=s.leg[1]);p=dict(PR)
    for k,(o,pa) in x.items():d[k]=o;p[k]=pa
    d['_pr']=p;return d
T0='/home/claude/bl/t0.png'
def B_(skin,top,legs,shoe,**k):return Base((0,0,0),0,face2(T0),skin,top,legs,shoe,**k)
def cap_hair(s,c,z=1.14,sc=(.76,.72,.52)):H=s.m(c,'hair');sph((0,.07,z),sc,H,par=s.h,sub=4);return H
def specs(s,c,r=.235,x=.25,z=.88):
    for q in(-1,1):tor((q*x,-.69,z),r,.042,s.m(c,'paint'),(pi/2,0,0),s.h);tube([(q*(x+r),-.68,z+.03),(q*.70,-.5,z+.05),(q*.74,.1,z+.04)],[.03]*3,s.m(c,'paint'),s.h)
    tube([(-x+r-.01,-.70,z+.05),(0,-.735,z+.09),(x-r+.01,-.70,z+.05)],[.035]*3,s.m(c,'paint'),s.h)
def leo():
    s=B_('#c98a62','#f2b21c','#2b3a5c','#d8402c',sole='#f4efe4',wt=1.06);m=s.m;Y=m('#f2b21c');Y2=m('#e09a10');R_=random.Random(5)
    for i in range(4):box((0,0,.30+i*.46),(1.98-.05*abs(i-1.5),1.16,.46),Y,.20,par=s.b,seg=6)
    box((0,-.60,.98),(.09,.06,1.75),m('#2a2f3a'),.02,par=s.b);box((0,0,.03),(1.86,1.08,.18),Y2,.07,par=s.b);[box((q*.55,-.60,.45),(.50,.08,.36),Y2,.05,par=s.b) for q in(-1,1)]
    for a,f in s.arm:[box((0,0,-.18-i*.36),(.74,.80,.36),Y,.16,par=a,seg=5) for i in range(2)];[box((0,0,-.10-i*.34),(.70,.76,.34),Y,.15,par=f,seg=5) for i in range(2)];box((0,0,-.68),(.60,.66,.14),m('#2a2f3a'),.05,par=f)
    S=m('#1f8f94');tor((0,0,2.02),.60,.20,S,(.05,0,0),s.b,(1.15,.95,1));tor((0,-.03,1.86),.64,.16,S,(-.05,.05,0),s.b,(1.12,.95,1));box((.42,-.72,1.42),(.34,.14,.85),S,.07,(.10,.08,0),s.b);[box((.42+q*.10,-.76,.97),(.06,.06,.16),S,.02,par=s.b) for q in(-1,0,1)]
    H=cap_hair(s,'#3a2016')
    for i in range(46):
        a=R_.uniform(-pi,pi);e=R_.uniform(.1,1.45);n=V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
        if n.y<-.4 and n.z<.55:continue
        q=V((n.x*.72,n.y*.68+.07,n.z*.50+1.16));d=(n*.8+V((.2,-.15,.35))).normalized();L=R_.uniform(.30,.55);sd=V((R_.uniform(-.4,.4),R_.uniform(-.3,.3),.1));tube([q-n*.1,q+d*L*.5+sd*.1,q+d*L*.9+sd*.35,q+d*L*1.1+sd*.5+V((0,0,-.1))],[.19,.18,.11,.012],H,s.h,6,5)
    for i in range(7):x=-.55+i*.18;tube([(x,-.42,1.42),(x+.05,-.68,1.46),(x+.13,-.76,1.30),(x+.16+.05*sin(i*3),-.72,1.14+.05*sin(i*2.1))],[.16,.16,.12,.012],H,s.h,6,5)
    specs(s,'#1c1f27');k=E((0,0,0),(0,0,0),s.h);W=mat('#f8fbff','emit',s=.35)
    for P in([(.10,1.05),(.22,.95),(.28,.82),(.40,.72)],[(.22,.95),(.36,1.00),(.44,.96)],[(.28,.82),(.16,.76)],[(.28,.82),(.37,.86)]):
        for (a,b),(c,d) in zip(P,P[1:]):l=math.hypot(c-a,d-b);box(((a+c)/2,-.705,(b+d)/2),(.020,.012,l+.01),W,0,(0,math.atan2(c-a,d-b),0),k)
    box((0,-.735,.97),(.15,.09,.13),m('#e9dcc0'),.03,par=k);return G_(s,k=(k,'h'))
def girl(perf):
    s=B_('#c98a62','#f6efdf' if perf else '#e8604a','#f4efe4' if perf else '#4a3a5c','#d8a03c' if perf else '#3a2a24',sole='#f4efe4',wt=.92);m=s.m;D=m('#f6efdf' if perf else '#e8604a');T=m('#d8a03c','gold') if perf else m('#f4efe4')
    lathe([(.62,.75),(.80,.40),(1.02,.02),(1.24,-.42),(1.28,-.50),(1.20,-.50),(.9,-.1)],D,par=s.b,n=32);lathe([(1.245,-.44),(1.31,-.52),(1.24,-.56)],T,par=s.b,n=32);tor((0,0,.62),.80,.10,T,par=s.b,s=(1.02,.68,1))
    box((0,-.52,1.86),(.95,.10,.26),T,.06,par=s.b);[cyl((0,-.56,1.45-i*.26),.06,.06,.05,T,(pi/2,0,0),s.b,12,.01) for i in range(3)]
    if not perf:box((.62,-.86,-.16),(.34,.06,.34),m('#5a8fb0'),.03,(.5,0,.5),s.b);[box((0,0,-.3-i*.42),(.79,.85,.18),m('#f2b21c'),.05,par=l) for l in s.leg for i in range(3)]
    H=cap_hair(s,'#5a3018' if perf else '#3a2016')
    if perf:
        for i in range(24):
            a=-.35+(pi+.7)*i/23;x,y=cos(a)*.78,.06+sin(a)*.74;tube([(x*.5,.06+(y-.06)*.5,1.60),(x*.98,y,1.30),(x*1.06,.06+(y-.06)*1.06,.6),(x*1.05,.06+(y-.06)*1.08,-.3),(x*.98,.06+(y-.06)*1.04,-.95)],[.16,.17,.16,.14,.05],H,s.h,8,6)
        for i in range(7):x=-.6+i*.2;tube([(x*.6,-.2,1.62),(x,-.60,1.48),(x*1.02,-.72,1.24),(x*1.0,-.71,1.12)],[.15,.15,.13,.09],H,s.h,8,6)
        [tube([(0,-.2,1.78),(q*.35,-.25,1.98),(q*.55,-.2,1.80),(q*.30,-.18,1.68),(0,-.2,1.76)],[.05,.12,.13,.10,.05],T,s.h,8,6) for q in(-1,1)];sph((0,-.24,1.78),.11,T,par=s.h,sub=2)
    else:
        for q in(-1,1):
            sph((q*.66,.12,1.62),(.34,.34,.34),H,par=s.h,sub=3);tor((q*.55,.10,1.42),.20,.07,m('#1f8f94'),(0,q*.6,0),s.h)
            for i in range(5):a=i*1.26;tube([(q*.66,.12,1.7),(q*.66+.3*cos(a),.12+.3*sin(a),1.85),(q*.66+.42*cos(a),.12+.42*sin(a),1.72+.1*sin(i*3))],[.10,.08,.01],H,s.h,5,4)
        for i in range(8):x=-.62+i*.175;tube([(x*.7,-.25,1.56),(x,-.62,1.44),(x+.05*sin(i*3),-.74,1.26),(x+.09*sin(i*5),-.72,1.05+.09*sin(i*2.3))],[.15,.15,.11,.012],H,s.h,8,6)
        for q in(-1,1):tube([(q*.62,-.3,1.3),(q*.74,-.38,1.0),(q*.72,-.36,.72+.1*q)],[.11,.09,.012],H,s.h,6,5)
    return s
def mayor():
    s=B_('#e2a680','#5c2f6e','#3a2348','#1a1420',sole='#d8a03c',wt=1.12);m=s.m;P=m('#5c2f6e');Gd=m('#d8a03c','gold');box((0,-.50,.95),(.62,.14,1.8),m('#f4efe4'),.06,par=s.b);[box((q*.50,-.53,1.2),(.42,.14,1.4),m('#6e3a84'),.06,(0,q*.12,0),s.b) for q in(-1,1)]
    box((0,-.60,1.62),(.52,.12,.30),m('#d8402c'),.08,par=s.b);sph((0,-.66,1.62),(.10,.08,.10),Gd,par=s.b)
    P0=[(-.86,-.45,1.94),(-.62,-.66,1.3),(0,-.78,.78),(.62,-.66,1.3),(.86,-.45,1.94)];tube(P0,[.05]*5,Gd,s.b);[sph((x,-.66-.12*(1-abs(x)/.6),1.32-.5*(1-abs(x)/.6)),(.11,.06,.11),Gd,par=s.b,sub=2) for x in(-.55,-.35,.35,.55)];cyl((0,-.80,.72),.24,.24,.08,Gd,(pi/2,0,0),s.b,24,.02)
    [box((q*.62,0,-.15),(.9,1.1,.8),P,.16,par=s.b,seg=5) for q in(-1,1)];[tor((0,0,-.62),.33,.05,Gd,par=f) for a,f in s.arm]
    H=m('#d86a1c','hair');[tube([(q*.60,.0,1.32),(q*.86,.05,1.15),(q*.90,.12,.86),(q*.78,.1,.66)],[.16,.19,.17,.03],H,s.h,8,6) for q in(-1,1)];tube([(0,.55,1.2),(0,.72,.9),(0,.6,.5)],[.4,.3,.1],H,s.h);tube([(-.12,-.1,1.42),(.02,-.35,1.72),(.22,-.42,1.92),(.34,-.30,1.80),(.24,-.26,1.70)],[.13,.13,.10,.07,.02],H,s.h,10,6)
    tube([(0,-.66,.40),(0,-.80,.18),(.03,-.86,-.10),(.10,-.88,-.24)],[.16,.18,.10,.01],H,s.h,8,6);return s
def baker():
    s=B_('#e8b08a','#f4efe4','#4a5a7a','#3a2a24',wt=1.30);m=s.m;W=m('#f8f4ea');box((0,-.55,.55),(1.7,.12,1.5),m('#e8dcc0'),.06,par=s.b);[cyl((q*.32,-.56,1.0+i*.34),.07,.07,.05,m('#d8402c'),(pi/2,0,0),s.b,12,.01) for q in(-1,1) for i in range(3)];tor((0,0,1.98),.62,.13,m('#d8402c'),(.05,0,0),s.b,(1.15,.95,1));box((0,-.70,1.80),(.4,.14,.25),m('#d8402c'),.07,par=s.b)
    H=m('#7a4a22','hair');[box((q*.66,.05,.95),(.12,.6,.5),H,.05,par=s.h) for q in(-1,1)];cyl((0,.02,1.50),.72,.68,.50,W,par=s.h,n=32,b=.05)
    for i in range(9):a=i*.698;sph((.48*cos(a),.02+.48*sin(a),1.98),(.40,.40,.36),W,par=s.h)
    sph((0,.02,2.12),(.55,.55,.38),W,par=s.h);[sph((q*.44,-.58,.56),(.15,.07,.12),m('#e87a6a','skin'),par=s.h,sub=2) for q in(-1,1)];return s
def worker():
    s=B_('#8a5636','#e8702a','#3a4252','#8a6a3a',wt=1.18);m=s.m;Rf=m('#f2f6d8','paint');[box((q*.5,-.51,1.0),(.20,.05,1.9),Rf,.02,par=s.b) for q in(-1,1)];box((0,0,.62),(1.98,1.03,.18),Rf,.02,par=s.b);[box((0,0,-.55),(.66,.72,.14),Rf,.02,par=a) for a,f in s.arm]
    Y=m('#f2c81c','paint');sph((0,.03,1.22),(.86,.90,.70),Y,par=s.h,sub=4);cyl((0,-.06,1.20),.98,.98,.08,Y,par=s.h,n=36);box((0,.0,1.90),(.18,1.2,.14),Y,.06,par=s.h);cyl((0,-.84,1.52),.16,.16,.12,mat('#fff2c0','emit',s=4),(pi/2-.3,0,0),s.h,18);H=m('#15100f','hair');[box((q*.67,.0,.62),(.10,.6,.6),H,.05,par=s.h) for q in(-1,1)];sph((0,-.32,.30),(.66,.42,.36),H,par=s.h,sub=4);return s
def punk():
    s=B_('#e8b896','#1c1c24','#7a2f5a','#1a1420',sole='#f4efe4',wt=.98);m=s.m;box((0,-.50,.95),(.7,.10,1.7),m('#f4efe4'),.05,par=s.b);[box((q*.52,-.50,1.0),(.55,.14,1.9),m('#1c1c24','leather'),.07,par=s.b) for q in(-1,1)];tor((0,0,2.0),.5,.09,m('#1a1420','leather'),par=s.b);[cyl((.5*sin(a),-.46*cos(a),2.0),.05,.01,.16,m('#cfd6dd','metal'),(pi/2,0,a),s.b,8,0) for a in(-.9,-.45,0,.45,.9)];[[cyl((q*(.75+.1*i),-.1+.1*i,1.98),.06,.01,.2,m('#cfd6dd','metal'),par=s.b,n=8,b=0) for i in range(3)] for q in(-1,1)]
    H=m('#1fb0a8','hair');sph((0,.07,1.12),(.70,.68,.42),m('#4a2a2a','hair'),par=s.h,sub=4)
    for i in range(9):y=-.62+i*.16;tube([(0,y,1.38),(0,y-.05+.03*i,1.85+.18*sin(i*.4+.3)),(0,y+.02+.05*i,2.30+.30*sin(i*.4+.3))],[.17,.15,.02],H,s.h,7,6)
    [tor((q*.76,-.02,.60),.10,.025,m('#d8a03c','gold'),(0,pi/2,0),s.h) for q in(-1,1)];return s
def biz():
    s=B_('#f0c8a0','#4a5568','#3a4252','#1a1420',wt=1.06);m=s.m;box((0,-.50,1.0),(.5,.12,1.8),m('#f4efe4'),.05,par=s.b);box((0,-.58,1.15),(.20,.07,1.2),m('#d8402c'),.04,par=s.b);[box((q*.46,-.52,1.2),(.36,.13,1.4),m('#566278'),.06,(0,q*.12,0),s.b) for q in(-1,1)]
    f=s.arm[1][1];box((0,0,-1.75),(.30,1.35,.95),m('#7a4a24','leather'),.08,par=f);tor((0,0,-1.22),.2,.05,m('#d8a03c','gold'),(0,pi/2,0),f)
    H=cap_hair(s,'#2a2a30');[tube([(-.5+i*.12,-.35,1.45),(-.42+i*.13,-.66,1.42),(-.2+i*.12,-.62,1.30)],[.14,.13,.03],H,s.h,7,5) for i in range(9)];specs(s,'#8a2a2a',.20,.24,.88);return s
def pupil(g):
    s=B_('#e2a680' if g else '#a8714a','#2f5490','#d8c49a' if not g else '#2b3a5c','#3a2a24',wt=.94);m=s.m;box((0,-.50,1.2),(.42,.10,1.3),m('#f4efe4'),.04,par=s.b);box((0,-.57,1.25),(.16,.06,.9),m('#d8402c'),.03,par=s.b);box((.55,-.52,1.35),(.30,.05,.34),m('#d8a03c','gold'),.03,par=s.b);box((0,.74,1.05),(1.4,.62,1.6),m('#c8402a' if not g else '#2fa0a8'),.18,par=s.b,seg=5);[tube([(q*.5,.45,1.9),(q*.55,-.3,2.0),(q*.58,-.52,1.5),(q*.6,-.45,.8)],[.08]*4,m('#c8402a' if not g else '#2fa0a8'),s.b) for q in(-1,1)]
    H=cap_hair(s,'#d8a24a' if g else '#1c1412')
    if g:
        tube([(0,.6,1.5),(0,1.0,1.6),(0,1.2,1.1),(0,1.05,.5)],[.18,.24,.22,.02],H,s.h,8,6);tor((0,.72,1.5),.18,.07,m('#d8402c'),(1.2,0,0),s.h)
        for i in range(7):x=-.55+i*.18;tube([(x*.7,-.3,1.52),(x,-.64,1.40),(x+.03,-.72,1.18)],[.14,.13,.02],H,s.h,7,5)
    else:C=m('#2f5490');sph((0,.06,1.24),(.80,.78,.50),C,par=s.h,sub=4);cyl((0,-.62,1.26),.62,.62,.07,C,(.18,0,0),s.h,30);sph((0,.06,1.76),.09,m('#d8a03c','gold'),par=s.h,sub=2)
    return s
def cop():
    s=B_('#6a4028','#24345c','#1c2848','#15151c',wt=1.16);m=s.m;Gd=m('#d8a03c','gold');box((.5,-.52,1.4),(.30,.08,.34),Gd,.05,par=s.b);box((0,0,.14),(1.92,1.05,.24),m('#15151c','leather'),.05,par=s.b);box((0,-.55,.14),(.36,.08,.30),Gd,.04,par=s.b);[box((q*.75,0,1.95),(.4,.9,.10),Gd,.04,par=s.b) for q in(-1,1)];C=m('#24345c');cyl((0,.02,1.40),.76,.76,.28,m('#15151c'),par=s.h,n=36);cyl((0,.02,1.62),.78,1.0,.30,C,par=s.h,n=36,b=.06);cyl((0,-.62,1.30),.60,.60,.06,m('#15151c','leather'),(.25,0,0),s.h,28);sph((0,-.88,1.62),(.16,.06,.18),Gd,par=s.h,sub=2);H=m('#15100f','hair');[box((q*.67,.0,.80),(.10,.6,.5),H,.05,par=s.h) for q in(-1,1)];return s
def car():
    g=E((0,0,0));W=mat('#c8402a','paint',var=0);D=mat('#23262e','paint',var=0);C=mat('#d8dde2','metal',var=0);Gs=mat('#2a4a6a','paint',var=0)
    box((0,0,1.35),(3.9,8.6,1.25),W,.42,par=g,seg=6);box((0,.35,2.45),(3.3,4.4,1.5),W,.50,par=g,seg=6);box((0,-1.78,2.45),(2.8,.35,1.0),Gs,.14,(-.30,0,0),g);box((0,2.50,2.45),(2.8,.30,.95),Gs,.14,(.25,0,0),g);[box((q*1.62,.35,2.5),(.14,3.5,.85),Gs,.06,par=g) for q in(-1,1)];[box((q*1.67,.35,2.5),(.16,.22,.95),W,.04,par=g) for q in(-1,1)]
    for q in(-1,1):
        for y in(-2.7,2.7):cyl((q*1.75,y,.72),.95,.95,.62,D,(0,pi/2,0),g,28,.10);cyl((q*2.08,y,.72),.50,.50,.06,C,(0,pi/2,0),g,20);cyl((q*1.75,y,-.30),.6,.75,.25,mat('#7ae0ff','emit',s=5),(pi,0,0),g,18)
        cyl((q*1.35,-4.32,1.55),.40,.40,.18,mat('#fff0c8','emit',s=8),(pi/2,0,0),g,22);tor((q*1.35,-4.38,1.55),.42,.07,C,(pi/2,0,0),g);box((q*1.4,4.32,1.5),(.7,.12,.34),mat('#ff3020','emit',s=6),.05,par=g);box((q*2.0,0,1.5),(.06,2.6,.10),C,.02,par=g)
    box((0,-4.32,1.05),(3.7,.34,.34),C,.12,par=g);box((0,4.32,1.05),(3.7,.34,.34),C,.12,par=g);[box((0,-4.33,1.45+i*.13),(1.7,.10,.06),C,.02,par=g) for i in range(3)];return dict(g=g,_pr={'g':None})
def bike():
    g=E((0,0,0));w0=E((.10,.1,1.75),(0,0,0),g);w1=E((-.10,.1,1.75),(0,0,0),g);F=mat('#2fa0a8','paint',var=0);D=mat('#23262e','paint',var=0);C=mat('#d8dde2','metal',var=0);Wg=mat('#f8f4ea','paint',var=0);Gd=mat('#f2c84a','gold',var=0)
    for y in(-1.35,1.35):
        tor((0,y,.85),.78,.10,D,(0,pi/2,0),g);tor((0,y,.85),.68,.035,C,(0,pi/2,0),g);cyl((0,y,.85),.10,.10,.3,C,(0,pi/2,0),g,12);[tube([(0,y,.85),(0,y+.68*cos(a),.85+.68*sin(a))],[.012]*2,C,g,2,2) for a in[i*pi/5 for i in range(10)]]
    for P,r in(([(0,-1.35,.85),(0,-1.05,1.9),(0,-.98,2.3)],.075),([(0,-1.05,1.85),(0,.35,1.85)],.075),([(0,-1.05,1.7),(0,.05,.75)],.075),([(0,.05,.75),(0,.42,2.05)],.07),([(0,.05,.75),(0,1.35,.85)],.055),([(0,.38,1.8),(0,1.35,.85)],.05)):tube(P,[r]*len(P),F,g,4,5)
    box((0,.45,2.12),(.34,.75,.16),mat('#6a3a22','leather',var=0),.07,par=g);tube([(-.55,-.80,2.42),(-.3,-1.0,2.36),(0,-1.0,2.32),(.3,-1.0,2.36),(.55,-.80,2.42)],[.05]*5,C,g);[cyl((q*.60,-.75,2.43),.08,.08,.3,D,(pi/2,0,q*.4),g,12) for q in(-1,1)];cyl((0,.05,.75),.30,.30,.06,C,(0,pi/2,0),g,20);sph((0,-1.18,2.15),(.14,.14,.14),mat('#fff0c8','emit',s=8),par=g,sub=2)
    for w,q in((w0,1),(w1,-1)):
        tube([(0,0,0),(q*.9,-.15,.55),(q*1.9,.0,.75),(q*2.9,.3,.55)],[.12,.15,.12,.03],Gd,w,8,6)
        for i in range(9):u=.15+i*.31;L=1.75-.10*abs(i-5);o=ob(rb(.40,L,.06,.028,3),Wg,(q*u,L*.45+.05,.62*sin(min(1,u/1.9)*1.35)-.12),(-.16,0,-q*(.10+.05*i)),w)
        for i in range(6):u=.2+i*.32;ob(rb(.36,.85,.07,.03,3),Gd,(q*u,.36,.66*sin(min(1,u/1.9)*1.35)-.04),(-.10,0,-q*(.10+.05*i)),w)
    return dict(g=g,w0=w0,w1=w1,_pr={'g':None,'w0':'g','w1':'g'})
def house():g=container((0,0,0),0,12.2,'#d8602a',21,sign=('HOME',1.3,'#ffb02e'));return dict(g=g,_pr={'g':None})
def gapface(pre,**KW):
    # Mia : the same grin with one tooth missing / with all of them
    O='/home/claude/fast/face_'+pre+'_'
    for n,(w,h,eye,gap) in dict(grin=(15,9,'n',pre=='mia'),glaugh=(14,13,'closed',pre=='mia')).items():
        face2(O+n+'.png',eye=eye,mouth='none',brow=-.15,**KW);im=Image.open(O+n+'.png').resize((2048,2048),Image.LANCZOS);u=20.48;Y=67;P=[((50+w*cos(a))*u,(Y+(h*sin(a) if sin(a)>0 else 0))*u) for a in[2*pi*i/80 for i in range(80)]];mk=Image.new('L',im.size,0);ImageDraw.Draw(mk).polygon(P,fill=255);ly=Image.new('RGBA',im.size,(46,12,16,255));q=ImageDraw.Draw(ly);q.ellipse(((50-w*.6)*u,(Y+h*.6)*u,(50+w*.6)*u,(Y+h*1.6)*u),fill=(210,80,86,255));q.rectangle((0,(Y-1)*u,2048,(Y+h*.46)*u),fill=(250,247,240,255));[q.line(((50+x)*u,(Y-1)*u,(50+x)*u,(Y+h*.46)*u),fill=(70,30,34,255),width=9) for x in(-12.5,-7.5,-2.5,2.5,7.5,12.5)]
        if gap:q.rectangle(((50+2.5)*u,(Y-1)*u,(50+7.5)*u,(Y+h*.5)*u),fill=(46,12,16,255))
        im.paste(ly,(0,0),mk);ImageDraw.Draw(im).line(P+[P[0]],fill=(26,16,18,255),width=34,joint='curve');im.resize((1024,1024),Image.LANCZOS).save(O+n+'.png')
C=['calm','happy','smile','wide','shout','laugh','open','angry','blink','stare','flat']
def extra_faces(pre,**KW):
    # teeth clenched, one eye shut, trembling, cry, for the hero
    O='/home/claude/fast/face_'+pre+'_'
    face2(O+'side.png',mouth='flat',look=(1.6,0),brow=-.3,**KW);face2(O+'sidel.png',mouth='flat',look=(-1.6,0),brow=-.3,**KW);face2(O+'down.png',mouth='flat',look=(0,-1.8),brow=-.6,**KW);face2(O+'smirk.png',mouth='smirk',brow=.4,**KW)
    face2(O+'teeth.png',eye='wide',mouth='none',brow=-1.1,**KW);im=Image.open(O+'teeth.png').resize((2048,2048),Image.LANCZOS);d=ImageDraw.Draw(im);u=20.48;d.rounded_rectangle((37*u,67*u,63*u,77*u),3*u,fill=(250,247,240,255),outline=(26,16,18,255),width=34);[d.line(((37+x)*u,67.8*u,(37+x)*u,76.2*u),fill=(26,16,18,255),width=9) for x in(5.2,10.4,15.6,20.8)];d.line((38*u,72*u,62*u,72*u),fill=(26,16,18,255),width=9);im.resize((1024,1024),Image.LANCZOS).save(O+'teeth.png')
CH=[('leo',leo,dict(hair='#3a2016')),('mia',lambda:girl(0),dict(hair='#3a2016',lash=1,frk=1)),('miap',lambda:girl(1),dict(hair='#5a3018',lash=1)),('mayor',mayor,dict(hair='#c85a14')),('baker',baker,dict(hair='#7a4a22')),('worker',worker,dict(hair='#15100f')),('punk',punk,dict(hair='#1a8a84',lash=1)),('biz',biz,dict(hair='#2a2a30')),('pupil',lambda:pupil(0),dict(hair='#1c1412')),('pupilg',lambda:pupil(1),dict(hair='#b8842a',lash=1)),('cop',cop,dict(hair='#15100f')),('car',car,0),('bike',bike,0),('house',house,0)]
if __name__=='__main__':
    for n,f,kw in CH:
        if ONLY and n not in ONLY:continue
        reset();exp_hero(f(),n)
        if kw:
            faces(n,C,**kw)
            if n in('leo','mia','miap'):extra_faces(n,**kw)
            if n in('mia','miap'):gapface(n,**kw)
        print(n,'ok',flush=True)
