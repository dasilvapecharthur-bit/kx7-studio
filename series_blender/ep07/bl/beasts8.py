import sys;_B=sys.argv[1:];sys.argv=['x']
exec(open('/home/claude/bl/folk8.py').read().split("SKN={}")[0])
_g=open('/home/claude/bl/beasts7.py').read();_g=_g[_g.index("m_=lambda"):_g.index("if __name__")]
_g=_g.replace("sd=V((r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-.1,.2)));l=L*r.uniform(.8,1.25);tube([tuple(p-n*.1),tuple(p+n*l*.5+sd*l*.2),tuple(p+n*l+sd*l*.6)],[th,th*.85,.015],H,par,5,4)","sd=V((r.uniform(-.3,.3),r.uniform(-.2,.2),r.uniform(-.1,.2)));l=L*r.uniform(.8,1.25);strand([tuple(p-n*.1),tuple(p+n*l*.35+sd*l*.10),tuple(p+n*l*.7+sd*l*.3),tuple(p+n*l*1.08+sd*l*.7+V((0,0,-.10*l)))],[th*.9,th*1.2,th*.9,.012],H,par,5,10,.6,tuple(p-n*2),.14)")
exec(_g)
EY=[]
def eye(par,p,s,iris='#5a3a1a',look=(0,-1,0),white=True,lid=None,lids=None):
    L=V(look).normalized();yaw=math.atan2(L.x,-L.y)*.75;er=s*1.42;P0=tuple(V(p)+V((0,er*.12,er*.05)));eg=E(P0,(0,0,yaw),par);et=1.05;nn=36;A=[0,.12,.24,.33,.33,.40,.52,.64,.68,.68,.8,1.05,1.35,1.7,2.1,2.6,pi];v=[];cc=[];IR=LN(iris)
    for j,a in enumerate(A):
        for i in range(nn):
            t=2*pi*i/nn;v.append((er*sin(a)*cos(t),-er*cos(a),er*et*sin(a)*sin(t)))
            if j<=3:co=np.array([.006,.005,.008])
            elif j<=8:u=(a-.33)/.35;co=IR*(1.7-.8*sin(t))*(1.2-.5*u);co=co*(1-max(0,(u-.72)/.28)*.85)
            else:co=np.array([.90,.86,.80])*(1-.1*max(0,sin(t)))
            cc.append((*co,.5))
    me=mesh('ey',v,[((j+1)*nn+i,(j+1)*nn+(i+1)%nn,j*nn+(i+1)%nn,j*nn+i) for j in range(len(A)-1) for i in range(nn)]);setvc(me,cc);ob(me,m_('#fbf6ec','paint'),par=eg)
    for a,b_,r_ in((.42,.95,.17),(.48,3.9,.07)):sph((er*.985*sin(a)*cos(b_),-er*.985*cos(a),er*et*.985*sin(a)*sin(b_)),(er*r_,er*.05,er*r_),mat('#ffffff','emit',s=2),(0,0,0),eg,2)
    R=[eg]
    c=lid or CUR
    for up in(1,-1):
        lg=E(P0,(0,0,yaw),par);Ro=er*1.09;v=[];n1,n2=30,8
        for j in range(n2+1):
            b_=pi/2*j/n2
            for i in range(n1):t=2*pi*i/n1;v.append((Ro*cos(b_)*cos(t),Ro*cos(b_)*sin(t),up*Ro*et*sin(b_)))
        f=[(j*n1+i,j*n1+(i+1)%n1,(j+1)*n1+(i+1)%n1,(j+1)*n1+i) for j in range(n2) for i in range(n1)];ob(mesh('ld',v,f if up>0 else [z[::-1] for z in f]),m_(c),par=lg);tor((0,0,0),Ro*.99,er*.09,m_(c),par=lg,n=32,q=7)
        if up>0:ar=[-pi/2+(-1.15+2.3*k_/10) for k_ in range(11)];tube([(Ro*1.03*cos(a),Ro*1.03*sin(a),-er*.06) for a in ar],[.008]+[er*.10]*9+[.008],m_('#1c1210','hair'),lg,2,5)
        R.append(lg)
    EY.append(R)
BASEC=dict(bear='#8a5630',foxa='#e0702a',foxb='#e0702a',tortoise='#8a9a5a',lion='#d89a48',rhino='#8c8a94',elephant='#8a98aa',giraffe='#e8b450',pig='#f2a8a8',dog='#6a4a34',bull='#4a2c20',cat='#2a2632',sheep='#e8c8a8',goat='#d8c8a0',rabbit='#f4e8e0',horse='#f0ece4',goose='#f8f4ea',hen='#c8783a',rooster='#d8a040')
import time
for n,f in AN.items():
    if (_B and n not in _B) or n in('phoenix','feather'):continue
    t0=time.time();reset();EY=[];CUR=BASEC.get(n,'#888888');D=f()
    for i,(e,u,d) in enumerate(EY[:2]):
        for k,o in(('e',e),('u',u),('d',d)):D[k+str(i)]=o;D['_pr'][k+str(i)]='h'
    exp_hero(D,n);js=json.load(open(f'{OUT}/{n}.json'));js['v9']=len(EY)>1;json.dump(js,open(f'{OUT}/{n}.json','w'));print(n,'ok',round(time.time()-t0),flush=True)
