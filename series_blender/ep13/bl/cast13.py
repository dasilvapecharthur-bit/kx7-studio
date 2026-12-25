# "Four Knocks" cast : square people dragged out of bed. nightcaps, rollers, long johns, saucepans ; bare faces
import sys
_AR=sys.argv[1:]
_c=open('/home/claude/bl/cast10.py').read();exec(_c[:_c.index("# ================= those who act")]);_A=_AR
def under(s):
    q=s.q;x,y=s.sk(-q) if hasattr(s,'sk') else (0,0)
    if x and q>.5:loft(s.b,s.m('#1c1418'),[(-q+.20,0,s.cy,x*.93,y*.92),(-q+.22,0,s.cy,x*.93,y*.92)],60,7.)
def stripes(s,c,n=5,z0=1.62,dz=.40,h=.13): # round the chest
    TW=.86*s.wt;TD=.50+.20*s.belly
    for i in range(n):
        z=z0-i*dz
        if z>.05:loft(s.b,s.m(c),[(z-h/2,0,s.cy*.9,TW*1.005,TD*1.01),(z,0,s.cy*.9,TW*1.02,TD*1.03),(z+h/2,0,s.cy*.9,TW*1.005,TD*1.01)],72,7.)
        elif hasattr(s,'sk') and z>-s.q+.1:x,y=s.sk(z);loft(s.b,s.m(c),[(z-h/2,0,s.cy,x*1.01,y*1.012),(z+h/2,0,s.cy,x*1.01,y*1.012)],72,7.,None,False)
    for a,f in s.arm:
        for z in(-.05,-.42,-.80):loft(a,s.m(c),[(z-.05,0,0,.315*(.92+.10*s.wt),.345*(.92+.10*s.wt)),(z+.05,0,0,.315*(.92+.10*s.wt),.345*(.92+.10*s.wt))],40,7.,None,False)
def nightcap(s,c,c2,pom,side=1):
    w,d,hh,*_=s.hd;z=Z(s,.52);loft(s.h,s.m(c2),[(z-.10,0,.02,w*1.08,d*1.10),(z-.08,0,.02,w*1.28,d*1.36),(z+.20,0,.03,w*1.28,d*1.36),(z+.23,0,.04,w*1.10,d*1.14)],64,4.,lambda a,zz:.012*sin(a*20))
    loft(s.h,s.m(c),[(z+.12,0,.04,w*1.20,d*1.27),(z+.34,0,.05,w*1.20,d*1.27),(z+.58,0,.06,w*1.12,d*1.18),(z+.80,0,.07,w*.92,d*.96),(z+.98,0,.08,w*.55,d*.6),(z+1.02,0,.08,w*.1,d*.1)],64,3.2)
    P=[(0,.04,z+.15),(0,.05,z+.62),(side*.20,.10,z+1.10),(side*.62,.20,z+1.38),(side*1.02,.26,z+1.16),(side*1.20,.28,z+.66)];strand(P,[w*1.20,w*1.02,.52,.34,.20,.10],s.m(c),s.h,8,14,.95,(0,.05,z));sph((side*1.22,.28,z+.52),(.23,.23,.23),s.m(pom),par=s.h)
def stache(s,c,k=1.,chin=1):
    w,d,hh,*_=s.hd;H=s.m(c,'hair');z=s.zc-.27
    for q in(-1,1):strand([(q*.02,-d-.08,z+.03),(q*.22*k,-d-.17,z-.02),(q*.48*k,-d-.15,z-.03),(q*.72*k,-d-.09,z+.10),(q*.80*k,-d-.05,z+.26)],[.13*k,.17*k,.15*k,.09*k,.02],H,s.h,8,12,.8,(0,1.5,z))
    if chin:strand([(-.30,-d+.02,s.zc-hh*.80),(-.12,-d-.10,s.zc-hh*.97),(.12,-d-.10,s.zc-hh*.97),(.30,-d+.02,s.zc-hh*.80)],[.04,.15,.15,.04],H,s.h,8,12,.8,(0,1.5,s.zc))
def pan(s): # a saucepan as a helmet
    w,d,hh,*_=s.hd;z=Z(s,.60);M=s.m('#8a929c','metal');loft(s.h,M,[(z-.04,0,.04,w*1.28,d*1.34),(z,0,.04,w*1.32,d*1.38),(z+.08,0,.04,w*1.24,d*1.30),(z+.82,0,.04,w*1.20,d*1.26),(z+.90,0,.04,w*1.10,d*1.16)],64,2.6);strand([(w*1.1,.04,z+.5),(w*1.8,.04,z+.62),(w*2.9,.04,z+.72)],[.10,.09,.13],s.m('#3a2a22','wood'),s.h,6,10,.6)
def rollers(s,cs=('#e88aa0','#8ac0c8')):
    w,d,hh,*_=s.hd
    for j,(y,zz,n) in enumerate(((-.42,.98,4),(-.02,1.12,4),(.38,1.02,4))):
        for i in range(n):x=(i-(n-1)/2)*w*.52;cyl((x,y,Z(s,zz)+.10),.17,.17,w*.46,s.m(cs[(i+j)%2]),(0,pi/2,0),s.h,18,.04)
    for q in(-1,1):
        for k in range(2):cyl((q*w*1.16,.10+.02*k,Z(s,.62)-.42*k),.16,.16,.42,s.m(cs[k]),(pi/2,0,0),s.h,18,.04)
def quilt(s,cs,L=2.5):
    cape(s,cs[0],cs[1],L);W=.86*s.wt;r=random.Random(4)
    for j in range(5):
        for i in range(5):
            x=(i-2)*W*.52;z=1.55-j*.52;y=.72+.10*(j*.5)+.02
            box((x*(1+.06*j),y+.06*j,z),(W*.46,.07,.44),s.m(cs[(i*2+j)%len(cs)]),.03,(-.10,0,0),s.b)
def glasses(s,c='#c8a050',r=.27):
    w,d,hh,*_=s.hd;[tor((q*.31,-d-.06,s.zc+.03),r,.035,s.m(c,'gold'),(pi/2,0,0),s.h) for q in(-1,1)];box((0,-d-.06,s.zc+.05),(.14,.05,.05),s.m(c,'gold'),.02,par=s.h)
# ================= the family
def pip(): # the boy who tells
    s=FK('#e0a47c','#7fd0b4','#7fd0b4','#d8503a',hd=(.70,.64,.66,2.9,.04),skirt=.55,sleeve='#7fd0b4',cuff='#f4efe0',trim=None,belt=None,wt=.94);stripes(s,'#2f8a78',6);C='#2a1712';s.cap(C,1.06,.32);tufts(s,C,48,12,(.26,.46),.45,0,.14);fringe(s,C,8,.22,.14,.15);buttons(s,'#f4efe0',4);under(s);return s
def pa():
    s=FK('#f0b894','#c8322c','#c8322c','#e8d8c0',hd=(.80,.70,.72,3,-.04),wt=1.40,belly=.85,skirt=.35,sleeve='#c8322c',cuff='#a02420',belt=None);C='#d8702a';s.cap(C,1.04,.24);stache(s,C,1.05);nightcap(s,'#3a5a8a','#f0e8d8','#f0e8d8');buttons(s,'#f4e8d0',6,0,1.62,.30);box((0,s.cy-.70,.36),(1.5,.08,.05),s.m('#a02420'),.01,par=s.b);return s
def ma():
    s=FK('#a86a48','#8a6ac0','#a86a48','#e88aa0',hd=(.64,.62,.74,2.5,.02),wt=.98,neck=.1,skirt=2.05,sleeve='#8a6ac0',cuff='#f0e4f0',trim='#f0e4f0',belt='#d8b8e0');C='#241210';s.cap(C,1.07,.36);rollers(s);under(s);return s
def nan():
    s=FK('#ecc0a4','#5a7a4a','#c8b8a0','#8a5a7a',hd=(.68,.64,.62,2.6,0),wt=1.08,belly=.5,skirt=1.95,sleeve='#5a7a4a',cuff='#f0e8d0',trim='#f0e8d0',belt=None);C='#f0eeea';s.cap(C,1.07,.34);sph((0,.10,Z(s,1.02)+.34),(.50,.46,.42),s.m(C,'hair'),par=s.h);fringe(s,C,6,.10,.1,.12);shawl(s,'#c8803a','#f4e4c0');glasses(s);under(s);return s
# ================= the neighbours
def v_mask(): # sleeping mask, thin
    s=FK('#f4d2b8','#2f6a8a','#2f6a8a','#5a3a2a',hd=(.62,.60,.78,2.4,0),wt=.88,neck=.2,skirt=.6,sleeve='#2f6a8a',cuff='#f0e0b8',belt='#f0e0b8');C='#6a4a2a';s.cap(C,1.05,.3);fringe(s,C,6,.14,-.1,.13);w,d,h=s.hd[:3];box((0,-d*.10,Z(s,.62)),(2*w+.34,2*d+.40,.10),s.m('#e8a040'),.04,par=s.h);[box((q*.33,-d-.24,Z(s,.62)),(.56,.14,.36),s.m('#e8a040'),.07,par=s.h) for q in(-1,1)];return s
def v_pan():
    s=FK('#e0a888','#7a6a58','#7a6a58','#3a2a22',hd=(.74,.66,.68,2.8,0),wt=1.1,belly=.3,skirt=1.5,sleeve='#7a6a58',cuff='#d8c8a8',trim='#d8c8a8',belt='#3a2a22');C='#d8d4cc';s.cap(C,1.04,.24);beard(s,C,.55,1.0,11,0,1.2);pan(s);under(s);return s
def v_mud(): # clay mask on the face, towel on the head
    s=FK('#9ac08a','#e89ab0','#e8c0a0','#f0e8e0',hd=(.70,.64,.68,2.6,0),wt=1.05,belly=.2,skirt=1.9,sleeve='#e89ab0',cuff='#fff4f0',trim='#fff4f0',glove='#ecc4a8',belt='#fff4f0');w,d,hh=s.hd[:3];z=Z(s,.55);loft(s.h,s.m('#f4f0ea'),[(z-.12,0,.05,w*1.10,d*1.12),(z,0,.05,w*1.30,d*1.38),(z+.35,0,.06,w*1.32,d*1.40),(z+.75,.05,.10,w*1.0,d*1.05),(z+1.2,.14,.10,w*.62,d*.70),(z+1.45,.20,.10,w*.3,d*.3)],64,3.,lambda a,zz:.03*sin(a*3+zz*5));fur(s,'#fff4f0',1.98,1.05);under(s);return s
def v_smith():
    s=FK('#c88a62','#e8e0d0','#4a4038','#2a201c',hd=(.80,.70,.70,3,0),wt=1.46,belly=.5,skirt=.4,sleeve='#c88a62',belt='#4a2c1c');C='#1c1614';beard(s,C,.70,1.1,13,2,1.3);apron(s,'#6a4028',1.);return s
def v_braid():
    s=FK('#6a4028','#a83a5a','#6a4028','#e8c050',hd=(.64,.62,.74,2.4,0),wt=.94,neck=.1,skirt=2.1,sleeve='#a83a5a',cuff='#f0c860',trim='#f0c860',belt='#f0c860');C='#140c0a';s.cap(C,1.06,.34);[sph((.62+.10*sin(i*1.3),-.30-.05*i,Z(s,.2)-.30*i),(.20,.20,.20),s.m(C,'hair'),par=s.h) for i in range(7)];tor((.62,-.6,Z(s,.2)-2.0),.13,.05,s.m('#f0c860'),(pi/2,0,0),s.h);fringe(s,C,6,.12,.15,.13);under(s);return s
def v_quilt():
    s=FK('#f0c0a0','#4a5a7a','#4a5a7a','#8a4a3a',hd=(.72,.66,.66,2.8,0),wt=1.12,belly=.35,skirt=1.3,sleeve='#4a5a7a',cuff='#e8e0d0',belt=None);C='#b8541e';s.cap(C,1.05,.3);curls(s,C,54,9);quilt(s,['#c84a3a','#f0e0c0','#3a7a7a','#e0a83a','#7a4a7a']);under(s);return s
def v_owl(): # small one with an owl hat
    s=FK('#f8d4b8','#e8b840','#e8b840','#6a4a3a',hd=(.70,.64,.66,2.9,.04),wt=.9,skirt=.5,sleeve='#e8b840',cuff='#8a5a2a',belt=None);C='#d8b060';s.cap(C,1.04,.3);beanie(s,'#8a6242','#c89a68');w,d,h=s.hd[:3];[(cyl((q*.34,-d*1.42,Z(s,.98)),.24,.24,.08,s.m('#f8f0e0'),(pi/2,0,0),s.h,22,.03),cyl((q*.34,-d*1.42-.06,Z(s,.98)),.11,.11,.05,s.m('#20140e'),(pi/2,0,0),s.h,16,.02),strand([(q*.55,-.1,Z(s,1.2)),(q*.72,-.12,Z(s,1.75))],[.20,.03],s.m('#8a6242'),s.h,4,8,.7)) for q in(-1,1)];box((0,-d*1.44,Z(s,.86)),(.14,.16,.18),s.m('#e8902a'),.05,(.5,0,0),s.h);return s
def v_twin(): # little girl, two puffs
    s=FK('#8a5636','#e8604a','#f0e0d0','#3a6a8a',hd=(.70,.64,.66,2.9,.04),wt=.9,skirt=1.5,sleeve='#e8604a',cuff='#fff0e0',trim='#fff0e0',belt=None);C='#1a0f0c';s.cap(C,1.05,.32);[sph((q*.86,.10,Z(s,.95)),(.46,.42,.42),s.m(C,'hair'),par=s.h) for q in(-1,1)];[tor((q*.60,.10,Z(s,.86)),.17,.07,s.m('#f0c040'),(0,pi/2-.5*q,0),s.h) for q in(-1,1)];fringe(s,C,7,.12,0,.12);under(s);return s
def v_sock(): # long man, sock hat, moustache
    s=FK('#d89a74','#e8dcc8','#e8dcc8','#7a3a2a',hd=(.62,.60,.76,2.4,0),wt=1.0,neck=.2,skirt=2.0,sleeve='#e8dcc8',cuff='#c8b89a',belt=None);C='#3a2418';s.cap(C,1.04,.26);stache(s,C,.95,0);nightcap(s,'#7a3a6a','#e8c050','#e8c050',-1);buttons(s,'#8a6a4a',5);under(s);return s
def v_red():
    s=FK('#fadcc4','#3a7a5a','#3a5a4a','#8a5a3a',hd=(.66,.62,.70,2.6,0),wt=.94,skirt=1.8,sleeve='#3a7a5a',cuff='#f4e8d0',trim='#f4e8d0',belt='#8a5a3a');C='#c84018';s.cap(C,1.07,.34);curtain(s,C,1.5,-.1,20,.14,.10,1.12);fringe(s,C,7,.18,.1,.13);scarfy(s,'#e8c050');under(s);return s
def v_pearl(): # big lady, tall bun, blanket
    s=FK('#c08058','#4a3a7a','#4a3a7a','#e8c050',hd=(.76,.68,.68,3,0),wt=1.3,belly=.6,skirt=2.0,sleeve='#4a3a7a',cuff='#e8d8f0',trim='#e8d8f0',belt=None);C='#4a4448';s.cap(C,1.07,.34);[sph((.0,.12,Z(s,1.1)+.30*i),(.52-.10*i,.48-.10*i,.30),s.m(C,'hair'),par=s.h) for i in range(4)];shawl(s,'#d86a4a','#f8e0c0');under(s);return s
def v_bald():
    s=FK('#5a3624','#e07a2a','#e07a2a','#2a1a14',hd=(.70,.64,.76,2.6,0),wt=1.08,neck=.1,skirt=.5,sleeve='#e07a2a',cuff='#fff0d8',belt='#fff0d8');stripes(s,'#fff0d8',4);C='#e8e4e0';beard(s,C,.22,.9,9,0,.9);return s
CH=[(f.__name__,f) for f in(pip,pa,ma,nan,v_mask,v_pan,v_mud,v_smith,v_braid,v_quilt,v_owl,v_twin,v_sock,v_red,v_pearl,v_bald)]
if __name__=='__main__':
    import time
    for n,f in CH:
        if _A and n not in _A:continue
        t0=time.time();reset();KW={};r=f();hd=r.hd;exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v10']=1;js['mo']=r.mo;js['skin']=r.skin;json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,round(time.time()-t0,1),flush=True)
