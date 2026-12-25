# "The Black Letter" cast : square people of a harbour frozen in the ice, bare faces, wool and oilskin
import sys
_AR=sys.argv[1:]
_s=open('/home/claude/bl/folk9.py').read();_i=_s.index("if __name__=='__main__':")
exec(_s[:_i].replace("Gl=m(glove,'leather')","Gl=m(glove,'fabric')"));_A=_AR
def buttons(s,c,n=4,x=.0,z0=1.55,dz=.36):
    TD=.50+.20*s.belly;[cyl((q*x,s.cy*.8-TD*1.0-.02,z0-i*dz),.075,.075,.07,s.m(c,'gold'),(pi/2,0,0),s.b,12,0) for i in range(n) for q in((-1,1) if x else (1,))]
def toggles(s,c,n=3,z0=1.5,dz=.42):
    TD=.50+.20*s.belly
    for i in range(n):y=s.cy*.8-TD-.04;box((0,y,z0-i*dz),(.46,.09,.10),s.m(c,'wood'),.04,par=s.b);[box((q*.30,y+.02,z0-i*dz),(.16,.05,.05),s.m('#2a1a12'),.02,par=s.b) for q in(-1,1)]
_cap0=Folk.cap
def nape(s,c,z0=-.10):
    w,d,h,*_=s.hd;H=s.m(c,'hair');n=9
    for i in range(n):x=-w*.92+1.84*w*i/(n-1);strand([(x*.97,d*.86,s.zc+.05),(x,d*1.06,s.zc-h*.35),(x*1.0,d*1.08,s.zc-h*.78),(x*.96,d*1.0,s.zc-h*1.06-.05*(i%2))],[.13,.17,.16,.03],H,s.h,4,8,.55,(0,0,s.zc))
    for q in(-1,1):
        for y in(-.05,.22,.46):strand([(q*w*.97,y,s.zc+.05),(q*w*1.06,y,s.zc-h*.35),(q*w*1.04,y,s.zc-h*.85-.06*(y>.2))],[.13,.16,.03],H,s.h,4,8,.55,(0,0,s.zc))
def _cap(s,c,k=1.06,z=.30,back=.06,sq=1.):r=_cap0(s,c,k,z,back,sq);nape(s,c);return r
Folk.cap=_cap
def fur(s,c,z=1.96,k=1.12):loft(s.b,s.m(c),[(z-.20,0,-.02,.72*k*s.wt**.5,.60*k),(z-.14,0,-.02,.86*k*s.wt**.5,.74*k),(z+.02,0,-.02,.92*k*s.wt**.5,.78*k),(z+.16,0,-.02,.82*k*s.wt**.5,.68*k),(z+.20,0,-.02,.64*k*s.wt**.5,.54*k)],60,4.)
def shawl(s,c,c2=None):
    W=.86*s.wt;loft(s.b,s.m(c),[(1.10,0,s.cy,W*1.20,.66+.2*s.belly),(1.14,0,s.cy,W*1.27,.72+.2*s.belly),(1.5,0,s.cy,W*1.24,.70+.18*s.belly),(1.92,0,s.cy*.6,W*1.06,.62),(2.0,0,s.cy*.6,W*.82,.5)],72,6.)
    if c2:loft(s.b,s.m(c2),[(1.06,0,s.cy,W*1.24,.70+.2*s.belly),(1.10,0,s.cy,W*1.30,.75+.2*s.belly),(1.20,0,s.cy,W*1.30,.75+.2*s.belly),(1.24,0,s.cy,W*1.24,.70+.2*s.belly)],72,6.)
def hood(s,c,tr=None):
    w,d,hh,e,tp=s.hd;K=s.m(c)
    box((0,.10,Z(s,1.0)+.03),(2*w+.28,2*d+.22,.24),K,.11,par=s.h,seg=5);box((0,d+.05,s.zc),(2*w+.28,.24,2*hh+.10),K,.11,par=s.h,seg=5);[box((q*(w+.09),.12,s.zc),(.18,2*d-.02,2*hh+.06),K,.08,par=s.h,seg=5) for q in(-1,1)]
    if tr:T_=s.m(tr);box((0,-d+.04,Z(s,1.0)+.06),(2*w+.38,.22,.30),T_,.10,par=s.h,seg=4);[box((q*(w+.12),-d+.06,s.zc),(.24,.22,2*hh+.1),T_,.09,par=s.h,seg=4) for q in(-1,1)]
def hatbox(s,c,h=.5,k=1.08,z=.62,band=None,brim=0,r=.12):
    w,d,hh,e,tp=s.hd;box((0,.06,Z(s,z)+h/2),(2*w*k,2*d*k,h),s.m(c),r,par=s.h,seg=4)
    if band:box((0,.06,Z(s,z)+.10),(2*w*k+.05,2*d*k+.05,.16),s.m(band),.05,par=s.h)
    if brim:box((0,.06,Z(s,z)+.02),(2*w*k+2*brim,2*d*k+2*brim,.09),s.m(c),.04,par=s.h)
def plume(s,cs,n=9,L=1.0,spread=1.2,z=.86,y=-.1):
    w,d,h,*_=s.hd
    for i in range(n):a=pi/2+spread*(i/(n-1)-.5)*2*.7;l=L*(1-.25*abs(i/(n-1)-.5)*2);x0=w*.7*(-(i/(n-1)-.5)*2);P_=[(x0*.6,y,Z(s,z)),(x0+l*.45*cos(a),y-.05,Z(s,z)+l*.55*sin(a)),(x0+l*1.0*cos(a),y+.12,Z(s,z)+l*sin(a))];strand(P_,[.09,.17,.02],s.m(cs[i%len(cs)],'hair'),s.h,6,8,.28,(0,3,s.zc))
FK=lambda *a,**o:Folk(*a,**o)
def beanie(s,c,c2,pom=None,h=.52):
    w,d,hh,*_=s.hd;z=Z(s,.52);top=Z(s,1.0)+.20;q=top-z;loft(s.h,s.m(c),[(z,0,.05,w*1.05,d*1.05),(z+.05,0,.05,w*1.29,d*1.36),(z+q*.55,0,.05,w*1.27,d*1.34),(z+q*.86,0,.06,w*1.16,d*1.22),(z+q*1.12,0,.08,w*.84,d*.88),(z+q*1.24,0,.09,w*.42,d*.44),(z+q*1.27,0,.09,w*.1,d*.1)],64,3.4,lambda a,zz:.020*sin(a*22));loft(s.h,s.m(c2),[(z-.14,0,.02,w*1.10,d*1.12),(z-.12,0,.02,w*1.33,d*1.44),(z+.18,0,.04,w*1.34,d*1.44),(z+.21,0,.05,w*1.12,d*1.16)],64,4.,lambda a,zz:.016*sin(a*26));h=q*1.27/1.32
    if pom:sph((0,.10,z+h*1.32+.16),(.24,.24,.24),s.m(pom,'hair'),par=s.h);[strand([(.12*cos(i*2.4),.10+.12*sin(i*2.4),z+h*1.32+.16),(.30*cos(i*2.4)*(1-.5*(i%3)/2),.10+.30*sin(i*2.4)*(1-.5*(i%3)/2),z+h*1.32+.2+.12*(i%3))],[.09,.02],s.m(pom,'hair'),s.h,3,6,.8,(0,.1,z)) for i in range(18)]
def souwester(s,c):
    w,d,hh,*_=s.hd;z=Z(s,.55);loft(s.h,s.m(c,'leather'),[(z,0,.05,w*1.10,d*1.10),(z+.35,0,.06,w*1.06,d*1.06),(z+.62,0,.08,w*.82,d*.82),(z+.74,0,.08,w*.4,d*.4)],56,4.);n=40;v=[]
    for k in(0,1):
        for j,q in enumerate((1.04,1.22,1.42)):
            for i in range(n):a=2*pi*i/n;b=max(0,sin(a));q2=q+(.42*b*(j/2));v.append((w*q2*cos(a),.05+d*q2*sin(a),z+.05-.10*j-.28*b*j/2-.05*k))
    f=[(k*3*n+j*n+i,k*3*n+j*n+(i+1)%n,k*3*n+(j+1)*n+(i+1)%n,k*3*n+(j+1)*n+i)[::1 if k else -1] for k in(0,1) for j in(0,1) for i in range(n)]+[(2*n+i,2*n+(i+1)%n,5*n+(i+1)%n,5*n+i) for i in range(n)];ob(mesh('sw',v,f),s.m(c,'leather'),par=s.h)
def peaked(s,c,band,badge=1,h=.40): # captain, keeper
    w,d,hh,*_=s.hd;z=Z(s,.62);loft(s.h,s.m(band),[(z-.05,0,.04,w*1.06,d*1.07),(z,0,.04,w*1.11,d*1.12),(z+.20,0,.04,w*1.11,d*1.12)],56,5.);loft(s.h,s.m(c),[(z+.18,0,.04,w*1.10,d*1.10),(z+h,0,.02,w*1.36,d*1.32),(z+h+.10,0,.03,w*1.30,d*1.26),(z+h+.14,0,.05,w*.7,d*.7)],56,4.);n=18;v=[]
    for j,(o,zz) in enumerate(((0,.02),(.34,-.09),(.34,-.15),(0,-.05))):
        for i in range(n):a=pi*1.08+pi*.84*i/(n-1);v.append((w*1.06*cos(a)*(1+o*.12),.04+(d*1.08+o)*sin(a),z+zz))
    ob(mesh('vi',v,[(j*n+i,j*n+i+1,((j+1)%4)*n+i+1,((j+1)%4)*n+i) for j in range(4) for i in range(n-1)]),s.m('#15151c','leather'),par=s.h)
    if badge:cyl((0,-d*1.14,z+.30),.13,.13,.05,s.m('#e8b84a','gold'),(pi/2,0,0),s.h,20,.02)
def gloves_ink(s,c='#12101c'):
    for a,f in s.arm:box((0,-.01,-1.03),(.50,.54,.36),s.m(c,'fabric'),.15,par=f,seg=6);[box((x,-.12+.06*(i%2),-.80-.05*(i%3)),(.10,.36,.16),s.m(c,'fabric'),.04,par=f) for i,x in enumerate((-.18,-.04,.10,.20))]
def bag(s,c,k=1.):
    TD=.50+.20*s.belly;P=[(-.62,-TD*.6,1.94),(-.30,-TD-.08,1.5),(.35,-TD-.10,.7),(.80*s.wt+.1,-TD*.5,.05)];[strand(P,[.09]*4,s.m('#4a2c1a','leather'),s.b,5,8,.4,(0,0,1))];strand([(-.62,TD*.6,1.94),(-.2,TD+.1,1.3),(.4,TD+.1,.6),(.80*s.wt+.1,TD*.5,.05)],[.09]*4,s.m('#4a2c1a','leather'),s.b,5,8,.4,(0,0,1));x=.92*s.wt+.34;box((x,0,-.45),(.46*k,1.15*k,1.0*k),s.m(c,'leather'),.10,par=s.b,seg=4);box((x+.06,0,-.20),(.48*k,1.22*k,.56*k),s.m('#6a4226','leather'),.10,par=s.b,seg=4);box((x+.30*k,0,-.42),(.06,.22,.20),s.m('#e8b84a','gold'),.03,par=s.b);[box((x-.02,-.35+.22*i,.12),(.05+.26*k,.05,.34),s.m('#f4ecd8'),.01,(.1*(i-1.5),.05*i,0),par=s.b) for i in range(4)]
# ================= those who act
def boy(ink=0):
    s=FK('#f4c8a6','#27406e','#3a3a44','#4a2c1c',hd=(.70,.64,.66,2.9,.04),skirt=1.15,sleeve='#27406e',cuff='#1c2f54',trim='#1c2f54',glove=None if ink else '#d23a2e',belt=None,wt=.98);C='#2a1a16';s.cap(C,1.05,.32);[strand([(x,s.P(x,Z(s,.60))-.03,Z(s,.62)),(x+.03,s.P(x,Z(s,.46))-.075,Z(s,.47)),(x-.05,s.P(x,Z(s,.36))-.045,Z(s,.36+.05*(i%2)))],[.10,.12,.015],s.m(C,'hair'),s.h,4,8,.45,(0,.05,s.zc)) for i,x in enumerate((-.50,-.36,-.22,-.08,.07,.22,.36,.50))];beanie(s,'#ea9426','#cc741a','#f4e4c0');loft(s.b,s.m('#1c2f54'),[(1.70,0,0,.82,.56),(1.74,0,0,.92,.66),(2.02,0,.04,.90,.66),(2.08,0,.06,.74,.54)],60,5.)
    TD=.50;[cyl((q*.27,-TD-.03,1.45-.42*i),.10,.10,.07,s.m('#e8b84a','gold'),(pi/2,0,0),s.b,16,.02) for q in(-1,1) for i in range(3)];[box((q*.50,-TD-.10,-.25),(.42,.10,.12),s.m('#1c2f54'),.04,(0,q*.12,0),par=s.b) for q in(-1,1)]
    if ink:gloves_ink(s)
    return s
def boyi():return boy(1)
def old():
    s=FK('#e6b494','#27406e','#3a3a44','#4a2c1c',hd=(.70,.64,.72,2.9,.04),skirt=1.6,sleeve='#27406e',cuff='#1c2f54',trim='#1c2f54',glove=None,belt=None,wt=1.04);C='#f2eee6';s.cap(C,1.05,.30);beanie(s,'#de8a26','#bc6a18','#f4e4c0');beard(s,C,.75,1.0,13,.0,1.0);loft(s.b,s.m('#1c2f54'),[(1.70,0,0,.86,.58),(1.74,0,0,.96,.68),(2.0,0,.04,.92,.66),(2.06,0,.06,.74,.54)],60,5.);[cyl((q*.27,-.53,1.35-.42*i),.10,.10,.07,s.m('#e8b84a','gold'),(pi/2,0,0),s.b,16,.02) for q in(-1,1) for i in range(3)];return s
def post():
    s=FK('#0c0c14','#232c48','#181a26','#1a1210',hd=(.60,.58,.74,2.4,0),wt=.76,neck=.12,skirt=2.05,sleeve='#232c48',cuff='#8a2f2a',trim='#8a2f2a',glove='#4a3020',belt='#3a2216');w,d,h,*_=s.hd
    z=Z(s,.34);loft(s.h,s.m('#1c2238'),[(z,0,.02,w*1.10,d*1.10),(z+.08,0,.02,w*1.14,d*1.14),(z+.9,0,.04,w*1.02,d*1.02),(z+1.0,0,.04,w*.90,d*.90),(z+1.02,0,.04,w*.3,d*.3)],56,4.);loft(s.h,s.m('#8a2f2a'),[(z+.12,0,.02,w*1.15,d*1.15),(z+.14,0,.02,w*1.19,d*1.19),(z+.36,0,.02,w*1.17,d*1.17),(z+.38,0,.02,w*1.11,d*1.11)],56,4.);loft(s.h,s.m('#1c2238'),[(z+.09,0,-.02,w*1.0,d*1.0),(z+.06,0,-.05,w*1.95,d*1.95),(z+.0,0,-.05,w*2.02,d*2.05),(z-.03,0,-.05,w*1.9,d*1.9),(z+.02,0,-.02,w*1.0,d*1.0)],64,2.6);cyl((0,-d*1.20,z+.30),.17,.17,.05,s.m('#e8b84a','gold'),(pi/2,0,0),s.h,24,.02);box((0,-d*1.25,z+.30),(.17,.04,.11),s.m('#8a2f2a'),.02,par=s.h)
    loft(s.b,s.m('#8a2f2a'),[(1.62,0,0,.70,.62),(1.68,0,0,.86,.76),(1.98,0,-.02,.92,.80),(2.24,0,-.02,.86,.78),(2.34,0,0,.72,.66)],64,4.,lambda a,zz:.03*sin(a*9+zz*6));cape(s,'#1c2238','#e8b84a',2.2);[cyl((q*.22,-.55,1.40-.40*i),.09,.09,.07,s.m('#e8b84a','gold'),(pi/2,0,0),s.b,16,.02) for q in(-1,1) for i in range(3)];bag(s,'#7a4c2c',1.15);return s
def baker():
    s=FK('#eeb48e','#e8dcc8','#6a5a4a','#4a3020',hd=(.80,.70,.68,3,-.06),wt=1.38,belly=.85,skirt=1.1,sleeve='#c8d4dc',belt=None);C='#c8642c';s.cap(C,1.05,.3);beard(s,C,.20,1.05,11,0,1.0);apron(s,'#fbf6ea',1.);z=Z(s,.80);loft(s.h,s.m('#fbf6ea'),[(z,0,.05,.80,.74),(z+.02,0,.05,.86,.80),(z+.30,0,.05,.86,.80),(z+.32,0,.05,.80,.74)],50,4.);[sph((.44*cos(a),.05+.38*sin(a),z+.62),(.44,.42,.42),s.m('#fdf9f0'),par=s.h) for a in[j*1.05 for j in range(6)]];sph((0,.05,z+.8),(.5,.46,.40),s.m('#fdf9f0'),par=s.h);scarfy(s,'#c8402c');return s
def mayor():
    s=FK('#f0bc9c','#5c2338','#2a2030','#241820',hd=(.78,.70,.72,3,-.04),wt=1.30,belly=.7,skirt=1.9,sleeve='#5c2338',cuff='#e4d8c4',trim='#e4d8c4',glove='#f0e6d6',belt=None);C='#d8d2c8';s.cap(C,1.05,.2);[strand([(q*.62,-.35,Z(s,.10)),(q*.86,-.42,Z(s,-.35)),(q*.80,-.50,Z(s,-.85)),(q*.55,-.62,Z(s,-1.0))],[.16,.22,.18,.03],s.m(C,'hair'),s.h) for q in(-1,1)];[strand([(q*.05,s.P(0,Z(s,-.30))-.08,Z(s,-.28)),(q*.30,s.P(.3,Z(s,-.34))-.12,Z(s,-.34)),(q*.58,-.70,Z(s,-.20))],[.10,.13,.02],s.m(C,'hair'),s.h) for q in(-1,1)];fur(s,'#e4d8c4',1.98,1.18);z=Z(s,.86);cyl((0,.04,z-.02),1.14,1.10,.10,s.m('#33131f'),(0,0,0),s.h,48,.04);loft(s.h,s.m('#33131f'),[(z,0,.04,.72,.70),(z+.9,0,.04,.78,.76),(z+1.0,0,.04,.72,.70)],50,2.6);loft(s.h,s.m('#e8b84a'),[(z+.05,0,.04,.75,.73),(z+.27,0,.04,.76,.74)],50,2.6);buttons(s,'#e8b84a',4,.0,1.3,.5);return s
def mom():
    s=FK('#f0bc98','#8a3b2c','#3a2a30','#3a2218',hd=(.66,.62,.72,2.5,.02),skirt=2.0,sleeve='#8a3b2c',cuff='#e8d8bc',trim='#e8d8bc',glove=None,belt='#3a2218',wt=.98);C='#2a1a16';s.cap(C,1.06,.34);fringe(s,C,6,.18,.12,.14);sph((0,.62,Z(s,.55)),(.42,.36,.42),s.m(C,'hair'),par=s.h);curtain(s,C,.75,.1,12,.13,.04,1.05);shawl(s,'#3a5a6a','#e8d8bc');return s
def teach():
    s=FK('#a9714c','#4a5a3a','#2a3a34','#2a1c14',hd=(.62,.60,.80,2.4,.04),wt=.88,neck=.22,skirt=2.0,sleeve='#4a5a3a',cuff='#c8a868',trim='#c8a868',belt='#2a1c14');C='#e8e2d6';s.cap(C,1.06,.3);sph((0,.15,Z(s,1.28)),(.40,.40,.36),s.m(C,'hair'),par=s.h);fringe(s,C,5,.12,.1,.12);[tor((q*.31,s.P(q*.3,s.zc+.04)-.07,s.zc+.04),.25,.035,s.m('#e0b050','gold'),(pi/2,0,0),s.h) for q in(-1,1)];scarfy(s,'#c86a2c');return s
def bro(top,cap_,seed):
    s=FK('#e8ac88',top,'#3a3630','#2a1a12',hd=(.72,.66,.74,3,0),wt=1.12,belly=.35,skirt=.9,sleeve=top,cuff='#2a2a30',trim='#2a2a30',belt='#33221a');C='#a8a49c';s.cap(C,1.05,.3);beard(s,C,.40,1.02,11,0,1.0);beanie(s,cap_,'#2a2a30',None,.42);loft(s.b,s.m('#d8d0be'),[(1.78,0,0,.66,.54),(1.82,0,0,.76,.62),(2.12,0,-.02,.74,.60),(2.16,0,-.02,.62,.50)],50,4.);return s
def broa():return bro('#2f5a52','#2f5a52',1)
def brob():return bro('#8a5a24','#8a5a24',2)
def girl():
    s=FK('#8a5a3c','#d8b23a','#4a3a40','#c8402c',hd=(.70,.64,.66,2.9,.04),skirt=1.0,sleeve='#d8b23a',cuff='#b8902a',trim='#b8902a',glove='#3a6a7a',belt=None,wt=.95);C='#1c100e';s.cap(C,1.06,.32);[sph((q*(.92+.10*sin(k*2.2)),.10+.14*cos(k*2.2),Z(s,.45)+.18*sin(k*1.7)),(.34,.32,.32),s.m(C,'hair'),par=s.h) for q in(-1,1) for k in range(4)];tufts(s,C,36,8,(.14,.24),.6,0,.13);fringe(s,C,7,.14,-.05,.14,.82);hd=s.hd;loft(s.h,s.m('#c8402c'),[(Z(s,.80),0,.05,hd[0]*1.12,hd[1]*1.12),(Z(s,.80)+.16,0,.05,hd[0]*1.12,hd[1]*1.12)],50,5.);toggles(s,'#7a4a24',3);return s
# ================= the crowd, fourteen heads
def cr(skin,top,cuff,wt=1.,belly=.2,skirt=1.4,hd=(.70,.64,.70,2.6,0),glove=None,**o):return FK(skin,top,o.get('legs','#3a302c'),'#33221a',hd=hd,wt=wt,belly=belly,skirt=skirt,sleeve=o.get('sleeve',top),cuff=cuff,trim=cuff,glove=glove,belt=o.get('belt'))
def fisher():s=cr('#e4a880','#e8b820','#c89610',1.2,.4,1.5,(.76,.68,.70,3,0),'#3a4a44');beard(s,'#e8e4da',.45,1.0,11,0,1.0);s.cap('#e8e4da',1.04,.3);souwester(s,'#e8b820');return s
def capt():s=cr('#d89a78','#1c2a44','#e8b84a',1.15,.4,1.7,(.72,.66,.74,3,0),'#e8e2d4');C='#f4f0e8';s.cap(C,1.05,.3);beard(s,C,.9,1.0,13,0,1.05);peaked(s,'#f0ece2','#1c2a44');buttons(s,'#e8b84a',4,.24);return s
def granny():s=cr('#f0c4a8','#6a3a5a','#d8c8b0',1.05,.4,2.0,(.68,.64,.64,2.6,0));C='#dcd8d0';s.cap(C,1.06,.32);sph((0,.50,Z(s,.90)),(.42,.40,.40),s.m(C,'hair'),par=s.h);fringe(s,C,6,.12,.1,.12);shawl(s,'#b8483a','#f0d8a0');return s
def cook():s=cr('#b87a50','#a83c34','#f0e8d8',1.12,.5,1.0);C='#241612';s.cap(C,1.05,.3);curls(s,C,46,5);hd=s.hd;loft(s.h,s.m('#e8e0d0'),[(Z(s,.70),0,.05,hd[0]*1.14,hd[1]*1.14),(Z(s,.70)+.20,0,.05,hd[0]*1.14,hd[1]*1.14)],50,5.);apron(s,'#e8e0d0',.9);return s
def redh():s=cr('#fad4b8','#2f6a5a','#e8dcc0',.94,.0,1.9,(.66,.62,.68,2.6,0));C='#d8541e';s.cap(C,1.06,.32);[strand([(q*.60,.40,Z(s,.5)),(q*.95,.50,Z(s,.0)),(q*.90,.40,Z(s,-.8)),(q*.80,.1,Z(s,-1.6))],[.17,.20,.17,.03],s.m(C,'hair'),s.h) for q in(-1,1)];fringe(s,C,8,.2,.1,.14);fur(s,'#e8dcc0',1.98,1.08);return s
def keeper():s=cr('#7a4c32','#c8c2b4','#8a8478',1.05,.1,1.5,(.68,.64,.78,2.6,0),'#4a3a30');C='#1a1210';s.cap(C,1.04,.3);beard(s,C,.12,1.0,9,0,1.0);beanie(s,'#8a2f2a','#6a1f1c',None,.6);loft(s.b,s.m('#8a2f2a'),[(1.78,0,0,.70,.58),(1.82,0,0,.80,.66),(2.1,0,-.02,.78,.64),(2.14,0,-.02,.62,.50)],50,4.);return s
def big():s=cr('#e8b090','#5a6a78','#3a4650',1.42,.6,.8,(.80,.70,.70,3,0));[box((0,(.50+.2*.6)*-1.02,1.5-.32*i),(2.2,.10,.13),s.m('#e4e0d4'),.03,par=s.b) for i in range(0)];C='#c89a4a';[strand([(q*.05,s.P(0,Z(s,-.30))-.08,Z(s,-.28)),(q*.34,s.P(.3,Z(s,-.36))-.12,Z(s,-.36)),(q*.50,-.72,Z(s,-.85))],[.12,.15,.03],s.m(C,'hair'),s.h) for q in(-1,1)];scarfy(s,'#e0a030');return s
def tailor():s=cr('#f4d0b4','#3a3a5a','#c8a050',.88,.0,1.8,(.62,.60,.80,2.4,0));C='#6a4a2a';s.cap(C,1.06,.32);fringe(s,C,9,.10,.2,.14);z=Z(s,.84);loft(s.h,s.m('#3a3a5a'),[(z,0,.05,.72,.70),(z+.40,.03,.08,.66,.64),(z+.52,.05,.1,.5,.48)],50,3.);cyl((0,.04,z),.98,.96,.08,s.m('#3a3a5a'),(0,0,0),s.h,40,.03);shawl(s,'#c8a050');return s
def aunt():s=cr('#c88a64','#c85a7a','#f4e0d8',1.22,.6,2.0,(.76,.68,.68,3,0));C='#3a2018';s.cap(C,1.08,.34);[sph((x,.1,Z(s,1.12)+z_),(.42,.40,.36),s.m(C,'hair'),par=s.h) for x,z_ in((-.40,0),(.40,0),(0,.36))];fringe(s,C,6,.16,-.1,.14);fur(s,'#f4e0d8',1.98,1.14);return s
def diver():s=cr('#eab898','#b8743a','#5a3a22',1.25,.3,.9,(.72,.66,.72,3,0),'#5a3a22');C='#8a6a3a';s.cap(C,1.05,.3);tufts(s,C,40,14,(.2,.36),.5,0,.14);tor((0,0,1.90),.82,.15,s.m('#d8a84a','gold'),(0,0,0),s.b,(1.1,.85,1));[sph((.92*cos(a),.70*sin(a),2.02),(.09,.09,.09),s.m('#f0cc70','gold'),par=s.b,sub=2) for a in[i*pi/4 for i in range(8)]];return s
def nettie():s=cr('#6a4028','#4a8a9a','#f0e4c8',.98,.1,1.9,(.66,.62,.70,2.6,0));C='#120c0a';s.cap(C,1.06,.32);curtain(s,C,1.3,.0,18,.12,.06,1.08);hood(s,'#4a8a9a','#f0e4c8');return s
def smith():s=cr('#d8986e','#3a3436','#a8683a',1.32,.3,.9,(.78,.70,.70,3,0),'#6a4a30');C='#1c1816';s.cap(C,1.04,.24);beard(s,C,.50,1.05,11,0,1.0);apron(s,'#6a4a30',1.);return s
def lad():s=cr('#fad8bc','#e07a34','#8a4418',.90,.0,.9,(.68,.64,.68,2.6,0),'#f0e4c8');C='#e8c868';s.cap(C,1.05,.32);tufts(s,C,46,31,(.24,.42),.3,0,.14);fringe(s,C,8,.24,.12,.15);scarfy(s,'#2a5a8a');return s
def widow():s=cr('#e8c0a4','#22202c','#5a5470',.90,.0,2.1,(.62,.60,.76,2.4,0),'#22202c');C='#8a8690';s.cap(C,1.06,.32);hood(s,'#22202c','#5a5470');shawl(s,'#3a3648');return s
CH=[(f.__name__,f) for f in(boy,boyi,old,post,baker,mayor,mom,teach,broa,brob,girl,fisher,capt,granny,cook,redh,keeper,big,tailor,aunt,diver,nettie,smith,lad,widow)]
if __name__=='__main__':
    import time
    for n,f in CH:
        if _A and n not in _A:continue
        t0=time.time();reset();KW={};r=f();hd=r.hd;exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v10']=1;js['mo']=r.mo;js['skin']=r.skin;json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,round(time.time()-t0,1),flush=True)
