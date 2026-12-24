# "The Masks" cast : square people of the stump town, every one with another carved mask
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
# ---- the mask : a carved plate in front of the head
def maskon(s,c,W=1.12,H=1.10,e=3.4,bul=.15,chin=.20,rim=None,k='wood',up=0.):
    w,d,h,*_=s.hd;W*=w;H*=h;zc=s.zc+up;nu=64;R_=[0,.18,.36,.54,.70,.84,.94,1.0]
    def pt(a,r,back=0):
        x=W*sg(cos(a),2/e);z=H*sg(sin(a),2/e);z_=z/H
        if z_<0:x*=1-chin*z_*z_
        y=-(d+.13)-bul*(1-r**2.4)
        return(x*r,y,zc+z*r)
    v=[pt(2*pi*i/nu,r) for r in R_ for i in range(nu)];n=len(R_);v+=[(x*1.0,-(d-.12),zc+(z-zc)*1.0) for x,y,z in[pt(2*pi*i/nu,1) for i in range(nu)]]
    f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(n) for i in range(nu)];f=[q[::-1] for q in f];me=mesh('mk',v,f);o=ob(me,s.m(c,k),par=s.h)
    fr=[tuple(q) for q in f];bv_=BVHTree.FromPolygons([V(q) for q in v],fr);ww=min(W,w*1.12);s.so=1.16*min(w/.67,1.08);S=2.05*max(W,H);s.ms=s.so/S;s.mo=[]
    def P(x,z):
        r=bv_.ray_cast(V((x,-4,z)),V((0,1,0)));return r[0].y if r[0] else -(d+.13)
    for j_ in range(21):
        for i_ in range(21):x=(i_/20-.5)*S;z=zc+(.5-j_/20)*S*.98;zz=max(zc-H*.985,min(zc+H*.985,z));t=1-(chin*((zz-zc)/H)**2 if zz<zc else 0);kk=max(0,1-abs((zz-zc)/H)**e)**(1/e);xx=max(-W*.985*t*kk,min(W*.985*t*kk,x));s.mo.append((round(x,4),round(P(xx,zz)-.010,4),round(z,4)))
    if rim:
        q=[pt(2*pi*i/nu,1) for i in range(nu)];v=[];m_=s.m(rim,k)
        for x,y,z in q:
            n_=V((x/W/W,0,(z-zc)/H/H)).normalized()
            for a in range(8):b=2*pi*a/8;p=V((x,y+.02,z))+n_*(.065*cos(b))+V((0,1,0))*(.075*sin(b));v.append(tuple(p))
        ob(mesh('rm',v,[(i*8+a,i*8+(a+1)%8,((i+1)%nu)*8+(a+1)%8,((i+1)%nu)*8+a) for i in range(nu) for a in range(8)]),m_,par=s.h)
    s.mk=(W,H,zc,-(d+.13)-bul,e,chin);return s
def wedge(s,c,w=.17,h=.42,o=.20,z=0.,k='wood'):
    y=s.mk[3];Z0=s.zc+z;loft_=[(Z0+h*.52,.30,.02),(Z0+h*.30,.42,.22),(Z0,.62,.55),(Z0-h*.28,.92,.92),(Z0-h*.42,1.,1.),(Z0-h*.52,.80,.72),(Z0-h*.56,.4,.2)];n=20;v=[]
    for zz,a,b in loft_:
        for i in range(n):t=pi*i/(n-1);v.append((w*a*cos(t),y+.07-(o+.07)*b*sin(t)**.8,zz))
    m=len(loft_);f=[(q*n+i,q*n+i+1,(q+1)*n+i+1,(q+1)*n+i) for q in range(m-1) for i in range(n-1)]+[tuple(range((m-1)*n,m*n)),tuple(range(n))[::-1]];ob(mesh('ns',v,f),s.m(c,k),par=s.h)
def ears(s,c,c2,kind='bear'):
    w,d,h,*_=s.hd;y=-d+.02;z=s.zc+s.mk[1]
    for q in(-1,1):
        if kind=='bear':cyl((q*w*.78,y,z+.02),.30,.30,.20,s.m(c,'wood'),(pi/2,0,0),s.h,28,.05);cyl((q*w*.78,y-.10,z+.02),.17,.17,.06,s.m(c2,'wood'),(pi/2,0,0),s.h,24,.02)
        else:
            L,W_,tl=dict(cat=(.55,.30,.16),fox=(.78,.32,.20),hare=(1.35,.22,.10),wolf=(.66,.30,.05),goat=(.42,.22,.9))[kind]
            for m_,k,o in((c,1.,0),(c2,.62,-.09)):ob(mesh('er',[(-W_*k,o,-.12),(W_*k,o,-.12),(W_*.72*k if kind=='hare' else W_*.45*k,o,L*.6*k),(0,o,L*k),(-(W_*.72*k if kind=='hare' else W_*.45*k),o,L*.6*k)]+[(-W_*k,o+.14,-.12),(W_*k,o+.14,-.12),(W_*.72*k if kind=='hare' else W_*.45*k,o+.12,L*.6*k),(0,o+.10,L*k),(-(W_*.72*k if kind=='hare' else W_*.45*k),o+.12,L*.6*k)],[(0,1,2,3,4),(9,8,7,6,5),(0,5,6,1),(1,6,7,2),(2,7,8,3),(3,8,9,4),(4,9,5,0)],False),s.m(m_,'wood'),(q*w*.66,y,z),(0,q*tl,0),s.h)
def horns(s,c,kind='ram'):
    w,d,h,*_=s.hd;z=s.zc+h*.72;H=s.m(c,'wood')
    for q in(-1,1):
        if kind=='ram':_tb([(q*(w*.55+.75*t_*cos(a)),-d-.02+.25*t_,z+.62*t_*sin(a)+.1) for t_,a in[(.25,1.9),(.6,1.5),(.95,1.0),(1.05,.35),(1.0,-.35),(.85,-1.05),(.62,-1.7),(.45,-2.6)]],[.20,.21,.20,.18,.15,.12,.09,.03],H,s.h)
        elif kind=='goat':_tb([(q*w*.40,-d-.02,z+.1),(q*w*.55,-d+.02,z+.7),(q*w*.62,.1,z+1.2),(q*w*.6,.55,z+1.35)],[.17,.14,.10,.02],H,s.h)
        else:
            _tb([(q*w*.45,-d-.02,z+.1),(q*w*.95,-d-.05,z+.65),(q*w*1.35,-d,z+1.25),(q*w*1.1,-d+.1,z+1.85)],[.13,.115,.095,.02],H,s.h);[_tb([(q*w*a,-d-.04,z+b),(q*w*(a+.35*e_),-d-.12,z+b+.42),(q*w*(a+.42*e_),-d-.10,z+b+.70)],[.09,.07,.015],H,s.h) for a,b,e_ in((.90,.6,-1),(1.25,1.05,1),(1.32,1.3,-1))]
def rays(s,c,n=13,L=.55,a0=-.35,a1=pi+.35,w_=.16,k='gold'):
    W,H,zc,y=s.mk[:4]
    for i in range(n):a=a0+(a1-a0)*i/(n-1);l=L*(1 if i%2==0 else .66);p=V((W*.98*sg(cos(a),2/3.4),-s.hd[1]-.02,zc+H*.98*sg(sin(a),2/3.4)));u=V((cos(a),0,sin(a)));t_=V((-sin(a),0,cos(a)));o=V((0,.10,0));P_=[p-t_*w_,p+t_*w_,p+u*l];ob(mesh('ry',[tuple(q) for q in P_+[q+o for q in P_]],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)],False),s.m(c,k),par=s.h)
def plume(s,cs,n=9,L=1.0,spread=1.2,z=.86,y=-.1):
    w,d,h,*_=s.hd
    for i in range(n):a=pi/2+spread*(i/(n-1)-.5)*2*.7;l=L*(1-.25*abs(i/(n-1)-.5)*2);x0=w*.7*(-(i/(n-1)-.5)*2);P_=[(x0*.6,y,Z(s,z)),(x0+l*.45*cos(a),y-.05,Z(s,z)+l*.55*sin(a)),(x0+l*1.0*cos(a),y+.12,Z(s,z)+l*sin(a))];strand(P_,[.09,.17,.02],s.m(cs[i%len(cs)],'hair'),s.h,6,8,.28,(0,3,s.zc))
def leaves(s,cs,n=26,r0=1.02,seed=1):
    W,H,zc,y=s.mk[:4];r=random.Random(seed)
    for i in range(n):
        a=2*pi*i/n+r.uniform(-.08,.08);p=V((W*r0*sg(cos(a),2/3.),-s.hd[1]-.06+r.uniform(-.08,.05),zc+H*r0*sg(sin(a),2/3.)));u=V((cos(a+r.uniform(-.5,.5)),-.25,sin(a+r.uniform(-.5,.5)))).normalized();l=r.uniform(.26,.42);strand([tuple(p),tuple(p+u*l*.5),tuple(p+u*l)],[.05,.15,.015],s.m(r.choice(cs)),s.h,5,8,.22,(0,2,zc))
def mane(s,cs,n=30,L=.55,seed=3):
    W,H,zc,y=s.mk[:4];r=random.Random(seed)
    for lay in(0,1):
        for i in range(n):a=2*pi*(i+.5*lay)/n;p=V((W*.96*sg(cos(a),2/3.),-s.hd[1]+.02+.16*lay,zc+H*.96*sg(sin(a),2/3.)));u=V((cos(a),.25*lay,sin(a)));l=L*r.uniform(.8,1.15);strand([tuple(p-u*.1),tuple(p+u*l*.5+V((0,-.05,0))),tuple(p+u*l+V((0,.08,-.05)))],[.13,.17,.02],s.m(cs[(i+lay)%len(cs)],'hair'),s.h,4,8,.5,(0,1.5,zc))
FK=lambda *a,**o:Folk(*a,**o)
SK='#e8b896'
# ================= those who speak
def boy():
    s=FK('#f2c4a4','#2f6a78','#4a3a34','#5a3420',hd=(.70,.64,.66,2.9,.04),skirt=1.0,sleeve='#2f6a78',cuff='#e8dcc4',trim='#e8dcc4',glove='#d8683a',belt='#5a3420',wt=.96);C='#c8843a';s.cap(C,1.05,.32);tufts(s,C,46,21,(.24,.42),.35,0,.14);fringe(s,C,8,.20,.10,.15,.82);toggles(s,'#c89a5a');hood_=s.m('#255662');loft(s.b,hood_,[(1.62,0,.30,.86,.50),(1.7,0,.32,.92,.58),(2.0,0,.34,.86,.60),(2.22,0,.36,.66,.46)],60,4.);return s
def girl():
    s=FK('#8a5a3c','#8a3a5a','#4a3040','#4a2a20',hd=(.70,.64,.66,2.9,.04),skirt=1.15,sleeve='#8a3a5a',cuff='#f0e4d0',trim='#f0e4d0',glove='#e8c050',belt='#3a2030',wt=.94);C='#231410';s.cap(C,1.06,.32);curls(s,C,70,5) if 0 else tufts(s,C,40,8,(.16,.26),.6,0,.13);fringe(s,C,7,.16,-.06,.15,.82)
    for q in(-1,1):[sph((q*(.86+.05*i),.12,Z(s,.55)-.0+.26*sin(i*2.1)),(.30,.28,.28),s.m(C,'hair'),par=s.h) for i in range(3)];tor((q*.76,.12,Z(s,.5)),.14,.06,s.m('#e8c050'),(0,pi/2,0),s.h)
    toggles(s,'#f0e4d0');return s
def mom():
    s=FK(SK,'#8c2f3a','#3a2a30','#3a2218',hd=(.66,.62,.72,2.5,.02),skirt=2.0,sleeve='#8c2f3a',cuff='#f0e6d6',trim='#f0e6d6',glove='#e9d6b8',belt='#3a2218',wt=.98);maskon(s,'#efe0c8',1.10,1.12,3.0,.17,.28,'#b88a58');wedge(s,'#e4d0b2',.10,.40,.13,.02);C='#6a3420';s.cap(C,1.07,.36);curtain(s,C,1.15,-.12,18,.13,.05,1.10);ears(s,'#c98d5e','#f0d8c0','fox');[sph((q*.30+(.1*i),-.86,Z(s,1.06)-.02*abs(i)),(.09,.09,.09),s.m('#d8483a','gold'),par=s.h) for q in(-1,1) for i in(0,1)];leaves(s,['#4a7a4a','#5a8a50','#3a6a48'],9,1.02,4) if 0 else None;fur(s,'#f4ece0');buttons(s,'#d8a848',3);return s
def mayor():
    s=FK(SK,'#5a2a6a','#2a2030','#241820',hd=(.80,.70,.74,3,-.04),wt=1.36,belly=.75,skirt=1.9,sleeve='#5a2a6a',cuff='#e8b84a',trim='#e8b84a',glove='#f0e6d6',belt='#e8b84a');maskon(s,'#e8b24a',1.12,1.10,3.2,.20,.08,'#b8802a');rays(s,'#f0c050',15,.62,-.5,pi+.5,.17);wedge(s,'#d89a34',.16,.46,.24,-.04);fur(s,'#f0e6d8',1.98,1.18);hatbox(s,'#5a2a6a',.55,1.0,.90,'#e8b84a');tor((0,-.40,1.72),.62,.07,s.m('#f0c050','gold'),(.95,0,0),s.b,(1.2,.8,1));cyl((0,-1.02,1.12),.26,.26,.09,s.m('#f0c050','gold'),(pi/2,0,0),s.b,24,.03);cape(s,'#3a1a48','#f0e6d8',3.4);return s
def baker():
    s=FK(SK,'#f0e8d8','#6a5a4a','#4a3020',hd=(.80,.70,.68,3,-.06),wt=1.36,belly=.8,skirt=1.0,sleeve='#d8a878',glove='#e8c8a0',belt='#a8683a');maskon(s,'#eab49a',1.12,1.06,2.6,.22,.0,'#c07a5c');cyl((0,s.mk[3]-.12,s.zc-.06),.24,.21,.24,s.m('#e09a84','wood'),(pi/2,0,0),s.h,28,.05);[cyl((q*.08,s.mk[3]-.245,s.zc-.05),.035,.035,.03,s.m('#5a2a20','wood'),(pi/2,0,0),s.h,12,0) for q in(-1,1)];ears(s,'#e0a088','#c87a66','cat');s.cap('#a8703a',1.05,.3);apron(s,'#fbf6ea',1.);box((0,.06,Z(s,.92)+.18),(1.56,1.44,.36),s.m('#fbf6ea'),.10,par=s.h);[sph((.42*cos(a),.06+.36*sin(a),Z(s,.92)+.72),(.44,.42,.42),s.m('#fdf9f0'),par=s.h) for a in[j*1.05 for j in range(6)]];return s
def teacher():
    s=FK(SK,'#3a5a4a','#2a3a34','#2a1c14',hd=(.62,.60,.80,2.4,.04),wt=.88,neck=.25,skirt=2.0,sleeve='#3a5a4a',cuff='#c8a868',trim='#c8a868',glove='#8a6a4a',belt='#2a1c14');maskon(s,'#a87c50',1.18,1.04,2.4,.16,.10,'#6a4628');[tor((q*.33,s.mk[3]+.05,s.zc+.10),.30,.055,s.m('#e0c080','wood'),(pi/2,0,0),s.h) for q in(-1,1)];ob(mesh('bk',[(-.13,s.mk[3]+.04,s.zc+.02),(.13,s.mk[3]+.04,s.zc+.02),(0,s.mk[3]-.30,s.zc-.20),(0,s.mk[3]+.02,s.zc-.42)],[(0,1,2),(1,3,2),(3,0,2)],False),s.m('#e8a030','wood'),par=s.h);s.cap('#5a3c26',1.05,.3);plume(s,['#7a5434','#c09060','#5a3c26'],9,.85,1.35,.80,-.25);cape(s,'#6a4e34',None,2.0);[strand([(q*.75,-.35+.12*i,1.75-.25*i),(q*1.0,-.45+.12*i,1.35-.25*i),(q*1.0,-.45+.1*i,1.0-.25*i)],[.10,.18,.02],s.m(['#8a6440','#b08858'][i%2],'hair'),s.b,5,8,.3) for q in(-1,1) for i in range(3)];return s
def twin(c1,c2,m1,m2):
    s=FK(SK,c1,c2,'#2a1c18',hd=(.68,.62,.68,2.6,.02),wt=.92,skirt=1.3,sleeve=c1,cuff=c2,trim=c2,glove=c2,belt=c2);maskon(s,m1,1.08,1.10,3.0,.16,.22,m2);wedge(s,m2,.08,.36,.12,.0);s.cap(c2,1.06,.3);H=s.m(c1);q_=[(-.60,.05,Z(s,.86)),(-.95,-.05,Z(s,1.35)),(-1.35,-.1,Z(s,1.15)),(-1.55,-.1,Z(s,.75))]
    box((0,.08,Z(s,1.0)),(1.50,1.36,.34),s.m(c2),.14,par=s.h,seg=4);_tb(q_,[.36,.30,.18,.05],s.m(c1),s.h);_tb([(-x,y,z) for x,y,z in q_],[.36,.30,.18,.05],s.m(c2),s.h);[sph((q*1.56,-.1,Z(s,.70)),(.14,.14,.14),s.m('#e8c050','gold'),par=s.h) for q in(-1,1)];fur(s,c2,1.98,1.05);buttons(s,'#e8c050',3);return s
def twa():return twin('#e8e2d4','#26262e','#f4eee0','#2a2a32')
def twb():return twin('#26262e','#e8e2d4','#30303a','#e8e2d4')
def candle():
    s=FK(SK,'#7a5a34','#4a3a2a','#3a2818',hd=(.64,.62,.80,2.4,.08),wt=.94,skirt=2.1,sleeve='#7a5a34',cuff='#d8c09a',trim='#d8c09a',glove='#a88a60',belt='#3a2818');maskon(s,'#cdb088',1.06,1.16,2.6,.15,.34,'#8a6a44');wedge(s,'#b8966a',.13,.62,.30,-.06);C='#f0ece0';H=s.m(C,'hair')
    for q in(-1,1):[strand([(q*(.24+.12*i),s.mk[3]+.02,s.zc-.36),(q*(.36+.14*i),s.mk[3]-.08,s.zc-.62),(q*(.30+.16*i),s.mk[3]+.02,s.zc-1.0-.1*i)],[.10,.15,.015],H,s.h,5,8,.5) for i in range(3)]
    [strand([(x,s.mk[3]+.1,s.zc-.70),(x*1.1,s.mk[3]-.02,s.zc-1.15),(x*.5,s.mk[3]+.05,s.zc-1.75)],[.14,.17,.02],H,s.h,6,8,.5) for x in(-.36,-.18,0,.18,.36)];s.cap(C,1.06,.2);hatbox(s,'#4a3420',.30,1.08,.80,None,.30)
    for i in range(5):x=-.62+i*.31;y=.06-.30*(i%2);hc=.42+.16*((i*7)%3);cyl((x,y,Z(s,.80)+.30+hc/2),.13,.12,hc,s.m('#f4ead0','wood'),(0,0,0),s.h,16,.03);sph((x,y,Z(s,.80)+.38+hc),(.055,.055,.12),mat('#ffb040','emit',s=9),par=s.h,sub=2)
    return s
def man():
    s=FK('#f2c4a4','#2a4c5a','#3a302c','#4a2c1c',hd=(.70,.64,.74,2.9,.04),skirt=1.7,sleeve='#2a4c5a',cuff='#d8c8a8',trim='#d8c8a8',glove='#8a5a34',belt='#4a2c1c',wt=1.06);C='#a86a30';s.cap(C,1.05,.32);tufts(s,C,44,21,(.24,.42),.3,0,.14);toggles(s,'#c89a5a',4);fur(s,'#8a6a4a',1.96,1.08);return s
def guest():
    s=FK('#caa070','#3a2e2a','#2a2220','#1a1412',hd=(.68,.62,.76,2.9,.0),wt=1.0,skirt=2.0,sleeve='#3a2e2a',glove='#caa070',belt=None);maskon(s,'#cfa878',1.08,1.10,3.0,.17,.22,None,'wood');hood(s,'#2a2220');TD=.50;loft(s.b,s.m('#3a3028'),[(.9,0,0,1.30,.86),(.95,0,0,1.36,.90),(1.4,0,0,1.24,.84),(1.8,0,0,1.02,.70),(1.98,0,0,.78,.56)],72,5.,lambda a,z:.035*sin(a*11)*(1.95-z));tube_=[(cos(q*pi/12)*1.02,-.02+sin(q*pi/12)*.70,.30+.03*sin(q*2)) for q in range(25)];strand(tube_,[.075]*25,s.m('#a08058','hair'),s.b,3,8,1.,(0,0,-9));[strand([(x,-.72,.28),(x*1.1,-.80,-.15),(x*.9,-.82,-.55)],[.07,.065,.05],s.m('#a08058','hair'),s.b,4,8,1.,(0,0,-9)) for x in(.10,.26)];[box((x,-.80-.02*k,z),(.34,.05,.30),s.m('#5a4634'),.03,(0,.2*k,0),s.b) for x,z,k in((-.42,-.7,1),(.45,-1.15,-1))];cyl((0,-.88,1.55),.13,.13,.08,s.m('#8a6a44','wood'),(pi/2,0,0),s.b,16,.02);return s
# the family of a hundred years ago, bare faces
def fa():
    s=FK('#e8b088','#6a4a34','#4a3a2c','#3a2418',hd=(.72,.66,.70,2.6,.0),wt=1.15,belly=.2,skirt=.4,sleeve='#e8dcc4',belt='#3a2418');C='#4a2c1a';s.cap(C,1.05,.30);fringe(s,C,7,.10,.05,.12,.9);beard(s,C,.35,1.0,11,0,1.0);return s
def fm():
    s=FK('#f2c8a8','#4a6a7a','#4a4a5a','#3a2418',hd=(.68,.62,.68,2.6,.0),wt=1.0,skirt=1.9,sleeve='#e8e0cc',trim='#e8e0cc');C='#c88a44';s.cap(C,1.06,.32);fringe(s,C,6,.18,.1,.13);sph((0,.62,Z(s,.62)),(.42,.36,.42),s.m(C,'hair'),par=s.h);apron(s,'#f0e8d8',.8);return s
def fk():
    s=FK('#f2c4a4','#a84a3a','#4a3a34','#3a2418',hd=(.70,.64,.66,2.9,.04),wt=.94,skirt=.9,sleeve='#a84a3a',trim='#f0e0c0');C='#b87838';s.cap(C,1.05,.32);[strand([(q*.62,.45,Z(s,.6)),(q*.90,.55,Z(s,.1)),(q*.80,.5,Z(s,-.8))],[.16,.17,.03],s.m(C,'hair'),s.h) for q in(-1,1)];fringe(s,C,7,.18,-.05,.13);return s
# ================= the crowd
def cr(top,cuff,mask,rim,wt=1.,belly=.2,skirt=1.4,hd=(.70,.64,.70,2.6,0),W=1.12,H=1.08,e=3.,bul=.16,chin=.18,glove='#6a4a34',**o):
    s=FK(SK,top,'#3a302c','#33221a',hd=hd,wt=wt,belly=belly,skirt=skirt,sleeve=top,cuff=cuff,trim=cuff,glove=glove,belt=o.get('belt','#33221a'));maskon(s,mask,W,H,e,bul,chin,rim);return s
def bear():s=cr('#6a3a24','#d8b080','#8a5834','#5a3620',1.3,.6,1.4,(.80,.7,.68,3,0),1.12,1.04,2.4,.2,.0);ears(s,'#8a5834','#d8a878');box((0,s.mk[3]-.02,s.zc-.28),(.62,.34,.46),s.m('#c89a68','wood'),.14,par=s.h);box((0,s.mk[3]-.20,s.zc-.14),(.26,.12,.18),s.m('#2a1a14','wood'),.05,par=s.h);hood(s,'#5a2e1c') if 0 else s.cap('#5a3620',1.08,.3);fur(s,'#c8a070');return s
def ram():s=cr('#3a4a6a','#e8dcc4','#e6dcc8','#a89878',1.1,.3,1.8);horns(s,'#b89468');wedge(s,'#d4c6ac',.18,.66,.16,-.06);s.cap('#efe8da',1.1,.3);tufts(s,'#efe8da',40,3,(.12,.2),.7,0,.15);fur(s,'#efe8da');return s
def stag():s=cr('#2f5a3a','#c89a5a','#b0774a','#7a4c2a',1.,.1,2.0,(.62,.6,.78,2.4,0),1.10,1.12,2.6,.16,.36);horns(s,'#e0c8a0','stag');wedge(s,'#8a5832',.14,.7,.2,-.12);s.cap('#6a4226',1.06,.3);cape(s,'#3a6a44','#c89a5a',2.6);return s
def crow():s=cr('#2a2c3a','#5a5e78','#34384a','#1c1e28',.92,.0,2.0,(.62,.6,.74,2.4,0),1.10,1.06,2.6,.14,.2);ob(mesh('bk',[(-.19,s.mk[3]+.04,s.zc+.12),(.19,s.mk[3]+.04,s.zc+.12),(0,s.mk[3]-.85,s.zc-.30),(0,s.mk[3]+.02,s.zc-.34)],[(0,1,2),(1,3,2),(3,0,2)],False),s.m('#c8a050','wood'),par=s.h);s.cap('#22242e',1.06,.3);plume(s,['#22242e','#3a4058','#181a22'],11,.75,1.5,.82,-.15);cape(s,'#1e2028',None,2.8);return s
def cat():s=cr('#c87a2a','#f4ead4','#f0ece2','#c8bca4',.96,.1,1.6);ears(s,'#f0ece2','#e8a090','cat');[box((0,s.mk[3]-.06,s.zc-.06),(.16,.10,.11),s.m('#d87a6a','wood'),.04,par=s.h)];s.cap('#d88a34',1.06,.3);scarfy(s,'#3a7a78');return s
def hare():s=cr('#7a8a9a','#f4f0e8','#e8e0d4','#b8a890',.9,.0,1.8,(.64,.6,.7,2.6,0),1.08,1.10,2.6,.16,.24);ears(s,'#e8e0d4','#e0a89a','hare');box((0,s.mk[3]-.06,s.zc-.10),(.15,.10,.10),s.m('#c87a70','wood'),.04,par=s.h);hood(s,'#7a8a9a');return s
def wolf():s=cr('#4a5058','#a8b0b8','#8a929c','#5a626c',1.14,.1,1.5,(.72,.66,.72,2.6,0),1.12,1.06,2.6,.18,.3);ears(s,'#8a929c','#3a4048','wolf');box((0,s.mk[3]-.05,s.zc-.24),(.46,.42,.40),s.m('#c4c8cc','wood'),.12,par=s.h);box((0,s.mk[3]-.27,s.zc-.12),(.22,.10,.16),s.m('#1c1c20','wood'),.05,par=s.h);s.cap('#5a626c',1.08,.3);fur(s,'#9aa2aa',1.98,1.16);return s
def moon():s=cr('#28386a','#c8d4e8','#dfe4ea','#8a9ab8',.96,.0,2.1);tor((0,-s.hd[1]-.02,s.zc),s.mk[0]*1.12,.13,s.m('#c8d4e8','metal'),(pi/2,0,0),s.h,(1,1.08,1));wedge(s,'#c8d0dc',.09,.44,.14,0);hood(s,'#28386a','#c8d4e8');return s
def star():s=cr('#2a6a6a','#f0c860','#f2d88a','#c89a3a',.92,.0,1.7);rays(s,'#f0c050',5,1.0,pi*.5-2*pi*.4,pi*.5+2*pi*.4,.42,'wood');wedge(s,'#e0bc60',.08,.34,.12,0);s.cap('#2a1c18',1.05,.3);fur(s,'#f4ead4');return s
def frog():s=cr('#8a8a3a','#e8e0a8','#6a9a4a','#4a7434',1.24,.6,1.2,(.80,.7,.62,3,0),1.16,1.0,2.4,.2,.0);[(sph((q*.44,-s.hd[1]-.10,s.zc+s.mk[1]*.98),(.26,.24,.26),s.m('#7aac56','wood'),par=s.h),cyl((q*.44,-s.hd[1]-.33,s.zc+s.mk[1]*.98),.12,.12,.06,s.m('#1c1a14','wood'),(pi/2,0,0),s.h,18,.02)) for q in(-1,1)];hood(s,'#6a6a2a');return s
def leafy():s=cr('#5a4a2a','#8a9a4a','#7a8a4a','#4a5a2c',1.06,.2,1.9);leaves(s,['#5a7a3a','#7a9a48','#a8883a','#4a6a34','#c08a34'],30,1.02,2);leaves(s,['#6a8a40','#8a9a48'],22,.92,5);wedge(s,'#6a7a3c',.12,.42,.16,0);s.cap('#4a5a2c',1.05,.3);cape(s,'#4a5a34',None,2.4);return s
def jest():s=twin('#b83a34','#e0b040','#f4e6d0','#b83a34');return s
def lion():s=cr('#a8482a','#f0c060','#e0a850','#a86a2a',1.2,.4,1.5,(.76,.68,.7,3,0));s.cap('#9a5424',1.06,.3);mane(s,['#b86a2a','#d8882e','#9a5424'],28,.55);wedge(s,'#c88a3a',.18,.5,.18,-.02);return s
def fox():s=cr('#3a6a5a','#f4e8d4','#d8743a','#9a4c22',.92,.0,1.8,(.64,.6,.7,2.6,0),1.10,1.06,2.6,.16,.36);ears(s,'#d8743a','#f4e8d4','fox');ob(mesh('sn',[(-.2,s.mk[3]+.05,s.zc+.05),(.2,s.mk[3]+.05,s.zc+.05),(.22,s.mk[3]+.05,s.zc-.42),(-.22,s.mk[3]+.05,s.zc-.42),(0,s.mk[3]-.46,s.zc-.26)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],False),s.m('#f4e8d4','wood'),par=s.h);sph((0,s.mk[3]-.46,s.zc-.24),(.08,.08,.08),s.m('#201814','wood'),par=s.h,sub=2);s.cap('#8a4420',1.06,.3);scarfy(s,'#e8c050');return s
def boar():s=cr('#5a4a5a','#b89a88','#7a6258','#4a3830',1.3,.6,1.1,(.80,.7,.66,3,0),1.12,1.02,2.6,.2,.1);cyl((0,s.mk[3]-.10,s.zc-.20),.30,.26,.26,s.m('#a8867a','wood'),(pi/2,0,0),s.h,26,.05);[_tb([(q*.36,s.mk[3]+.02,s.zc-.42),(q*.52,s.mk[3]-.14,s.zc-.34),(q*.54,s.mk[3]-.12,s.zc-.05)],[.08,.07,.012],s.m('#f4ecd8','wood'),s.h) for q in(-1,1)];s.cap('#3a2a24',1.05,.3);tufts(s,'#3a2a24',34,6,(.2,.34),.7,0,.13);hatbox(s,'#3a2f44',.34,1.05,.92,'#b89a88',.0) if 0 else None;return s
def snowy():s=cr('#dfe8ee','#8ab0c8','#eef4f8','#9ac0d8',1.,.1,2.05);rays(s,'#cfe6f2',9,.75,.15,pi-.15,.13,'wood');wedge(s,'#d4e2ec',.08,.4,.12,0);curtain(s,'#e8f0f4',1.2,-.2,18,.12,.04,1.1);fur(s,'#ffffff',1.98,1.14);return s
def lady():s=cr('#c04a6a','#f4d8d8','#f6e2d4','#d8a090',1.02,.2,2.1);wedge(s,'#ecd0be',.07,.34,.10,0);C='#3a1c14';s.cap(C,1.08,.34);[sph((x,.1,Z(s,1.15)+z_),(.40,.40,.36),s.m(C,'hair'),par=s.h) for x,z_ in((-.38,0),(.38,0),(0,.38))];[sph((-.6+.3*i,-.55+.05*abs(i-2),Z(s,.98)),(.15,.12,.15),s.m(['#d8384a','#f4e0c0'][i%2]),par=s.h,sub=2) for i in range(5)];shawl(s,'#8a2a4a','#f4d8d8');return s
def goat():s=cr('#6a6a4a','#e0d8c0','#c8b8a0','#8a7a62',1.02,.2,1.7,(.62,.6,.78,2.4,0),1.08,1.14,2.6,.15,.38);horns(s,'#6a5844','goat');wedge(s,'#b0a088',.14,.6,.18,-.12);[strand([(x,s.mk[3]+.12,s.zc-.75),(x,s.mk[3]-.05,s.zc-1.1),(x*.4,s.mk[3]+.05,s.zc-1.55)],[.11,.13,.02],s.m('#efe8d8','hair'),s.h,5,8,.5) for x in(-.16,0,.16)];ears(s,'#c8b8a0','#e0a898','goat');s.cap('#8a7a62',1.05,.3);return s
CH=[(f.__name__,f) for f in(boy,girl,mom,mayor,baker,teacher,twa,twb,candle,man,guest,fa,fm,fk,bear,ram,stag,crow,cat,hare,wolf,moon,star,frog,leafy,jest,lion,fox,boar,snowy,lady,goat)]
if __name__=='__main__':
    import time
    for n,f in CH:
        if _A and n not in _A:continue
        t0=time.time();reset();KW={};r=f();hd=r.hd;exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v10']=1;js['mo']=r.mo;js['mk']=getattr(r,'mk',None);js['ms']=getattr(r,'ms',None);js['so']=getattr(r,'so',None);json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,round(time.time()-t0,1),flush=True)
