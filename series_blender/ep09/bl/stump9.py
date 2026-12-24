# "The Masks" : a winter town inside the stump of a giant tree. the square is the cut wood, the wall is the bark, a forest of giants around
import sys,os,json,re
_b=open('/home/claude/bl/bell8.py').read();_k=_b.index("ACS={}");_l=_b.index("def flowers(")
exec(_b[:_b.index("S1=lambda")].replace('r=.62,b=.60,n=2.6,m=4.6,f=8,w=14','r=.40,b=1.1,n=1.7,m=2.7,f=8,w=9,v=5'))
def chunk(P):
    x,y,z=P[:,0].mean(),P[:,1].mean(),P[:,2].mean();r=math.hypot(x,y);a=int((math.atan2(y,x)+pi)/(2*pi)*8)%8
    if x>350:return 'ra'
    ex=np.ptp(P[:,0])
    if ex>420:return 'wf'
    if ex>150:return 'vf'
    if y>24 and abs(x)<9.5 and y<48:return 'b0'
    return 'n%d'%(a//2) if r<51 else 'm%d'%a if r<92 else 'w%d'%(a//2)
_kg=_s.index("def go(");_gs=_s[_kg:];_gs=_gs[:_gs.index("json.dump")] if 0 else _gs
_q=[m.start() for m in __import__('re').finditer(r"\n(?=[A-Za-z@#])",_gs)];_gs=_gs[:_q[0]] if _q else _gs
_gs=_gs.replace("{'metal':200,'gold':230,'paint':90}","{'metal':200,'gold':230,'paint':90,'wood':40,'stone':25,'fabric':14,'plaster':55,'leather':70,'emit':8}").replace("for q in('metal','gold','paint')","for q in('metal','gold','paint','wood','stone','fabric','plaster','leather','emit')").replace("if not ps:st[o.name]","C=calm(P,N,T,K,C);\n        if not ps:st[o.name]").replace("if ps:night()","c.samples=samples if ps else 10;\n     if ps:night()")
assert "'leather':70" in _gs and "calm(P,N,T,K,C)" in _gs and 'else 10' in _gs
def calm(P,N,T,K,C,it=4):
    # noise of the light goes, edges of things stay : average with the neighbours that look the same way
    P=P.reshape(-1,3);N=N.reshape(-1,3);T=T.reshape(-1,3);kv=np.zeros(len(P),np.int32);kv[T]=K[:,None];key=np.concatenate([np.round(P*50).astype(np.int64),np.round(N*4).astype(np.int64),kv[:,None]],1);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.reshape(-1);n=inv.max()+1;cnt=np.bincount(inv,minlength=n).astype(np.float32);avg=lambda A:np.stack([np.bincount(inv,A[:,i],n)/cnt for i in range(3)],1)
    c=avg(C);nn=avg(N);t=inv[T];e=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]);e=np.unique(np.sort(e,1),axis=0);e=e[e[:,0]!=e[:,1]];kk=np.zeros(n,np.int32);kk[inv]=kv;e=e[kk[e[:,0]]==kk[e[:,1]]];w=np.clip((nn[e[:,0]]*nn[e[:,1]]).sum(1),0,1)**6;a=np.concatenate([e[:,0],e[:,1]]);b=np.concatenate([e[:,1],e[:,0]]);w=np.concatenate([w,w]);sw=np.bincount(a,w,n)
    for i in range(it+1):
        m=np.stack([np.bincount(a,w*c[b,j],n) for j in range(3)],1)/np.maximum(sw,1e-6)[:,None]
        if i==0:L=c.max(1);M=m.max(1);q=np.where((sw>.5)&(L>2.2*M+.02),(2.2*M+.02)/np.maximum(L,1e-6),1);c=c*q[:,None];continue
        k=(sw/(sw+.9))[:,None];c=c*(1-k)+m*k
    return c[inv].astype(np.float32)
exec(_gs)
FM_={}
LIM=dict(r=.40,b=1.0,n=1.7,m=2.6,w=7.)
_mat0=mat
def mat(c,k='plaster',**o):
    if k=='emit':return _mat0(c,k,**o)
    key=('f',c,k)
    if key in FM_:return FM_[key]
    m=bpy.data.materials.new(k+c);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=lin(c);b.inputs['Roughness'].default_value=.8;FM_[key]=m;return m
exec(_b[_k:_l])
exec(_h[_h.index("exec(_s)")+8:] if 0 else '')
SNW=lambda:mat('#e6edf4','plaster');BK=lambda c='#4a3428':mat(c,'leather');DK=lambda:WD('#2e1d14');GL_=lambda:mat('#16222c','paint',r=.08,var=0)
LPS=[];LAN=[]
def lightp(p,e,c='#ffae5c',r=.35):LPS.append((p,e,c,r))
FACE_=['#6a3428','#7a4a2a','#38484a','#4a5a48','#8a6a3a','#5a3a48','#34404e','#7a5a40','#6a2f30','#4a4436','#2f5450','#84523a'];MK=['#e8d4b0','#c88a50','#d8a868','#b86a48','#e6e0d2','#a87848','#8aa078','#9ab0c0','#d8b048'];LITC=['#ffb45a','#ffa244','#ffc878','#ff9a3c']
def wmask(A,x,y,z,s,r,c=None): # carved mask, facing -y
    c=c or r.choice(MK);m=WD(c);W,H=s*r.uniform(.72,.9),s*r.uniform(.95,1.15);n=26;ch=r.uniform(0,.35)
    def p(a,q,yy):zz=H*sin(a)*q;xx=W*cos(a)*q*(1-ch*(zz/H)**2 if zz<0 else 1);return(x+xx,yy,z+zz)
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;Q(A,m,(0,-1,0),p(a,1,y),p(b,1,y),p(b,.62,y-.30*s),p(a,.62,y-.30*s));Q(A,m,(0,-1,0),p(a,.62,y-.30*s),p(b,.62,y-.30*s),(x,y-.36*s,z))
    d=mat('#120a08','paint',r=.5,var=0);yy=y-.385*s
    for q in(-1,1):
        t=r.choice([-.12,0,.12]);Q(A,d,(0,-1,0),(x+q*.14*s,yy,z+.14*s),(x+q*.52*s,yy,z+.16*s+t*s),(x+q*.50*s,yy,z+.34*s+t*s),(x+q*.18*s,yy,z+.32*s))
    Q(A,d,(0,-1,0),(x-.30*s,yy,z-.34*s),(x+.30*s,yy,z-.34*s),(x+.22*s,yy,z-.47*s),(x-.22*s,yy,z-.47*s));Q(A,m,(0,-1,0),(x-.10*s,yy,z-.16*s),(x+.10*s,yy,z-.16*s),(x,yy-.16*s,z+.0*s));Q(A,m,(0,-1,0),(x-.10*s,yy,z-.16*s),(x,yy-.16*s,z),(x,yy,z+.24*s));Q(A,m,(0,-1,0),(x+.10*s,yy,z-.16*s),(x,yy,z+.24*s),(x,yy-.16*s,z))
    k=r.random()
    if k<.6:
        for q in(-1,1):
            P=[(x+q*W*.45,y-.05,z+H*.78),(x+q*W*.95,y-.05,z+H*.5),(x+q*W*(1.25 if k<.3 else .9),y-.02,z+H*(1.25 if k<.3 else 1.6))];Q(A,m,(0,-1,0),*P)
    elif k<.8:
        for i in range(9):a=pi*(i+.5)/9;P=[p(a-.12,1,y),p(a+.12,1,y),(x+W*1.5*cos(a),y,z+H*1.4*sin(a))];Q(A,GD('#d8a040'),(0,-1,0),*P)
def lantern(A,x,y,z,s=1,k=9,c='#ffae50'):
    A.box(EM(c,k),(x,y,z),(.52*s,.52*s,.74*s));A.box(DK(),(x,y,z+.46*s),(.78*s,.78*s,.16*s));A.box(DK(),(x,y,z-.44*s),(.68*s,.68*s,.13*s));[A.box(DK(),(x+e*.29*s,y+q*.29*s,z),(.08*s,.08*s,.8*s),'xXyY') for e in(-1,1) for q in(-1,1)]
def win(A,x,y,z,w,h,r,lod,c,lit=.68):
    g=EM(r.choice(LITC),r.choice([1.5,2.3,3.2])) if r.random()<lit else GL_();Q(A,g,(0,-1,0),(x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h))
    if lod>1:return
    f=WD('#d8c4a0') if lod<1 else DK();t=.20;[A.box(f,(x+q*(w/2+t/2),y-.08,z+h/2),(t,.26,h+.3),'xXy') for q in(-1,1)];A.box(f,(x,y-.08,z+h+.12),(w+.7,.30,.24),'yZz');A.box(f,(x,y-.20,z-.12),(w+.8,.5,.22),'yZzxX')
    if lod<1:
        A.box(f,(x,y-.05,z+h/2),(.10,.12,h),'xXy');A.box(f,(x,y-.05,z+h*.55),(w,.12,.10),'yZz');A.box(SNW(),(x,y-.24,z+.04),(w+.7,.46,.14),'yZxX')
        if r.random()<.75:
            for q in(-1,1):X=x+q*(w/2+w*.30+.2);A.box(c,(X,y-.10,z+h/2),(w*.52,.14,h));[A.box(DK(),(X,y-.18,z+h*u),(w*.54,.05,.12),'yZz') for u in(.2,.8)]
def casa(x,y,z,rz,w,d,h,r,lod=0,mask=True,wall=None):
    A=acc(x,y);A.at((x,y,z),rz);cn=wall or r.choice(FACE_);C=mat(cn,'paint',var=0,r=.6) if 0 else WD(cn);T=DK();y0=-d/2;sh=WD(r.choice(['#b8452e','#d8a040','#2f6a6a','#e0d0a8','#4a6a8a']))
    A.box(SN('#5a5450'),(0,0,.3),(w+.3,d+.3,2.2 if lod<2 else 1.6),'xXyYZ');fl=max(1,int(round(h/6.0)));fh=h/fl;j=.0
    for f in range(fl):
        W,D=w+j*2,d+j*2;zb=f*fh;yf=-D/2;A.box(C,(0,0,zb+fh/2+.4),(W,D,fh),'xXyYZz' if f else 'xXyYZ')
        if lod<2:
            for q in(-1,1):A.box(T,(q*(W/2-.16),yf-.06,zb+fh/2+.4),(.46,.36,fh),'xXy');[A.box(T,(q*(W/2+.06),u*(D/2-.2),zb+fh/2+.4),(.36,.46,fh),'xXyY') for u in(-1,1)] if lod<1 else None
            A.box(T,(0,yf-.10,zb+fh+.3),(W+.3,.44,.46),'yZzxX');[A.box(T,(q*(W/2+.08),0,zb+fh+.3),(.40,D+.3,.46),'xXZz') for q in(-1,1)]
            if lod<1:
                np_=int(W/.9)
                for i in range(1,np_):A.box(T,(-W/2+i*W/np_,yf-.01,zb+fh/2+.4),(.05,.06,fh-.4),'y')
                for q in(-1,1):e=yf-.09;a,b=q*(W/2-.4),q*(W/2-1.9);Q(A,T,(0,-1,0),(a,e,zb+.8),(a,e,zb+1.25),(b,e,zb+fh+.05),(b,e,zb+fh-.4)) if f else None
                if f:[A.box(T,(-W/2+.5+i*(W-1)/5,yf-.05,zb+.25),(.26,.8,.34)) for i in range(6)]
        n=max(2,int(W/3.4));dr=r.choice([0,n-1]) if n==2 else n//2
        for i in range(n):
            X=(i-(n-1)/2)*W/n
            if f==0 and i==dr:
                dc=WD(r.choice(['#a83a2c','#2f6a6a','#c88a34','#4a3a5a','#3a5a3a']));arcQ(A,dc,X,yf-.05,.9,2.5,4.7)
                if lod<2:arcF(A,WD('#c8a878') if lod<1 else T,X,yf-.12,.9,2.5,4.7,.32,.4)
                if lod<1:
                    [A.box(T,(X+q*.62,yf-.1,3.0),(.07,.08,4.0),'y') for q in(-1,0,1)];A.cyl(GD(),(X+.8,yf-.25,2.8),.14,.22,8);[A.box(SN('#6a625c'),(X,yf-.7-k*.7,.65-k*.42),(3.8+k*.5,.8,.5)) for k in range(2)];lantern(A,X+2.0,yf-.75,5.0,.9);A.box(T,(X+2.0,yf-.4,5.6),(.12,.9,.12));p=A.M@V((X+2.0,yf-1.3,4.9));lightp(tuple(p),210)
                    if mask:wmask(A,X,yf-.25,6.35,.85,r)
                    A.box(T,(X,yf-.9,7.4 if fh>7.2 else 7.35),(3.9,1.5,.2));A.box(SNW(),(X,yf-.9,7.55),(3.9,1.5,.24))
                continue
            win(A,X,yf-.05,zb+2.1,min(2.0,W/n*.46),2.7,r,lod,sh)
        if f==1 and lod<1 and r.random()<.6: # balcony
            A.box(T,(0,yf-1.0,zb+.55),(W*.8,2.0,.25));A.box(SNW(),(0,yf-1.9,zb+1.98),(W*.8,.30,.16));A.box(T,(0,yf-1.9,zb+1.8),(W*.8,.16,.18));[A.box(T,(-W*.4+.1+i*(W*.8-.2)/9,yf-1.9,zb+1.2),(.13,.13,1.2),'xXyY') for i in range(10)];[A.box(T,(q*W*.34,yf-.8,zb-.1),(.24,1.6,.24)) for q in(-1,1)]
        if lod<2:
            for e in(-1,1):
                for q in((-.24,.24) if lod<1 else (0,)):
                    if r.random()<.6:X=e*(W/2+.05);Q(A,EM(r.choice(LITC),2.) if r.random()<.6 else GL_(),(e,0,0),(X,q*D-.8,zb+2.2),(X,q*D+.8,zb+2.2),(X,q*D+.8,zb+4.6),(X,q*D-.8,zb+4.6));[A.box(T,(e*(W/2+.08),q*D+u*.9,zb+3.4),(.26,.2,2.7),'xXyY') for u in(-1,1)] if lod<1 else None
        j+=.38
    # roof, gable to the square, thick snow
    W,D=w+j*2,d+j*2;yf=-D/2;zt=h+.4;rh=W*r.uniform(.62,.86);ov=.9;y1,y2=yf-1.0,D/2+.6;R_=WD('#3a2a28')
    Q(A,C,(0,-1,0),(-W/2,yf,zt),(W/2,yf,zt),(0,yf,zt+rh));Q(A,C,(0,1,0),(-W/2,D/2,zt),(W/2,D/2,zt),(0,D/2,zt+rh));sl=rh/(W/2);ex=W/2+ov;ez=zt-ov*sl
    for q in(-1,1):
        o=(q*rh,0,W/2);Q(A,R_,o,(q*ex,y1,ez),(q*ex,y2,ez),(0,y2,zt+rh),(0,y1,zt+rh));Q(A,R_,(-q,0,-1),(q*ex,y1,ez-.25),(q*ex,y2,ez-.25),(0,y2,zt+rh-.25),(0,y1,zt+rh-.25))
        Q(A,WD('#c8a878') if lod<2 else T,(0,-1,0),(q*ex,y1-.02,ez-.35),(q*ex,y1-.02,ez+.12),(0,y1-.02,zt+rh+.12),(0,y1-.02,zt+rh-.45))
        # snow : a slab with a wavy edge
        n=max(3,int((y2-y1)/(1.2 if lod<1 else 2.6)));th=.42;S=SNW()
        for i in range(n):
            a,b=y1-.05+(y2-y1)*i/n,y1-.05+(y2-y1)*(i+1)/n;e1,e2=[.02+.16*abs(sin(k*2.1+x)) for k in(i,i+1)];pt=lambda e,yy,u:(q*(ex*(1-e)+u*rh/W),yy,ez+(zt+rh-ez)*e+u);P=[pt(e1,a,th),pt(e2,b,th),(0,b,zt+rh+th),(0,a,zt+rh+th)];Q(A,S,o,*P);Q(A,S,(q,0,-.3),pt(e1,a,0),pt(e2,b,0),pt(e2,b,th),pt(e1,a,th))
            if lod<1 and r.random()<.7:k=r.uniform(.4,1.1);A.cyl(mat('#bcd8e8','paint',r=.1,var=0),(q*ex,(a+b)/2,ez-.25-k),.015,k,5,.10,0)
        Q(A,S,(0,-1,0),(q*ex*.97,y1-.06,ez+.12),(0,y1-.06,zt+rh+.05),(0,y1-.06,zt+rh+th),(q*ex*.94,y1-.06,ez+.12+th))
    if lod<2:
        A.cyl(EM(r.choice(LITC),2.2) if r.random()<.6 else GL_(),(0,yf-.02,zt+rh*.34),.01,.01,12,.01) if 0 else arcQ(A,EM(r.choice(LITC),2.) if r.random()<.6 else GL_(),0,yf-.05,zt+.5,1.7,min(2.8,rh*.5));arcF(A,WD('#c8a878') if lod<1 else T,0,yf-.1,zt+.5,1.7,min(2.8,rh*.5),.24,.3)
    cx=r.choice([-1,1])*W*.24;A.box(SN('#6a5a54'),(cx,D*.12,zt+rh*.72),(1.5,1.5,rh*.9+1.4),'xXyY');A.box(SNW(),(cx,D*.12,zt+rh*1.17+.8),(1.9,1.9,.35))
def nz_(a,b,c=0.):return noise.noise(V((a,b,c)))
GA=-pi/2 # the gate
def da(a,g):return abs(math.atan2(sin(a-g),cos(a-g)))
def floor_():
    # the cut wood : one plain colour, the rings are drawn by the film engine
    N=160;Rs=[0]+[1.2*k for k in range(1,38)]+[45];v=[(0,0,0)]+[(q*cos(2*pi*k/N),q*sin(2*pi*k/N),0) for q in Rs[1:] for k in range(N)];f=[(0,1+k,1+(k+1)%N) for k in range(N)]+[(1+(j-1)*N+k,1+j*N+k,1+j*N+(k+1)%N,1+(j-1)*N+(k+1)%N) for j in range(1,len(Rs)-1) for k in range(N)];ob(mesh('fl',v,f),WD('#a87a50'));N=120;M=WD('#a87a50')
    S=SNW() # upper terraces and the street
    for i,(r0,r1,z) in enumerate(((45,54,0),(54,68,7.),(68,84,14.))):
        for k in range(N):
            a,b=2*pi*k/N,2*pi*(k+1)/N;am=(a+b)/2;st=da(am,GA)*r0<5.6;zz=0 if st else z
            for q in range(3):s0,s1=r0+(r1-r0)*q/3,r0+(r1-r0)*(q+1)/3;A=acc((s0+s1)/2*cos(am),(s0+s1)/2*sin(am)).at((0,0,0));A.q(M if (i==0 or st) else S,(s0*cos(a),s0*sin(a),zz),(s1*cos(a),s1*sin(a),zz),(s1*cos(b),s1*sin(b),zz),(s0*cos(b),s0*sin(b),zz))
            if z and not st:
                A=acc(r0*cos(am),r0*sin(am)).at((r0*cos(am),r0*sin(am),z-7),am-pi/2);L=2*pi*r0/N+.06;A.box(WD(['#4a3424','#54402c','#3e2c20'][k%3]),(0,0,3.5),(L,.5,7.0),'yZ');A.box(DK(),(-L/2,-.3,3.6),(.36,.4,7.4),'xXy');A.box(DK(),(0,-.32,7.6),(L,.3,.24));A.box(SNW(),(0,-.32,7.8),(L,.5,.2));A.box(DK(),(0,-.32,8.5),(L,.2,.2));[A.box(DK(),(-L/2+.4+j*L/4,-.32,8.0),(.14,.14,1.2),'xXyY') for j in range(4)]
    for r0,r1,z in((54,68,7.),(68,84,14.)): # sides of the street
        for e in(-1,1):
            for q in range(5):s=r0+(r1-r0)*(q+.5)/5;x=e*5.9;A=acc(x,-s).at((x,-s,0),e*pi/2 if e<0 else -pi/2+pi if 0 else e*pi/2);A.box(WD(['#4a3424','#54402c'][q%2]),(0,0,z/2),((r1-r0)/5+.1,.6,z),'xXyYZ')
def bark():
    N=440;hs=[0,.05,.12,.2,.3,.4,.5,.6,.7,.8,.88,.95,1.]
    top=lambda a:27+13*nz_(cos(a)*2.2,sin(a)*2.2)+7*abs(nz_(cos(a)*9,sin(a)*9,3))+4.5*max(0,nz_(cos(a)*26,sin(a)*26,7))**.6*2+16*math.exp(-(da(a,2.3)/.35)**2)+12*math.exp(-(da(a,.7)/.28)**2)
    def rid(a,z):return abs(sin(a*46+2.5*nz_(cos(a)*6,sin(a)*6,z*.04)))**.6*2.2+.9*abs(sin(a*117+4*nz_(cos(a)*9,sin(a)*9,z*.06)))+3.*nz_(cos(a)*5,sin(a)*5,z*.05)+.8*nz_(cos(a)*30,sin(a)*30,z*.22)
    def f(j,k,o):
        k=k%N;a=2*pi*k/N;t=hs[j];g=da(a,GA)/.082;zmin=13*math.sqrt(max(0,1-g*g)) if g<1 else 0;h=top(a);z=zmin+(h-zmin)*t if g<1 else -3*(j==0)+h*t;rg=rid(a,z);r=(85-rg*.8-1.2*t if not o else 91+rg+5.5*math.exp(-z/6)-2*t);return(r*cos(a),r*sin(a),z)
    J=len(hs)
    for o in(0,1):
        v=[f(j,k,o) for j in range(J) for k in range(N)];fc=[(j*N+k,j*N+(k+1)%N,(j+1)*N+(k+1)%N,(j+1)*N+k) for j in range(J-1) for k in range(N)];ob(mesh('bk',v,fc if o else [q[::-1] for q in fc]),BK('#4e382b'))
    v=[f(J-1,k,o) for o in(0,1) for k in range(N)];ob(mesh('tp',v,[(k,N+k,N+(k+1)%N,(k+1)%N) for k in range(N)]),WD('#a87a50'))
    for k in range(N):
        a=2*pi*(k+.5)/N
        if da(a,GA)<.1:ob(mesh('gt',[f(0,k,0),f(0,k,1),f(0,k+1,1),f(0,k+1,0)],[(0,1,2,3)]),BK('#4e382b'))
    r=random.Random(5)
    for i in range(120): # homes cut in the bark
        a=r.uniform(0,2*pi);z=r.uniform(17,34)
        if da(a,GA)<.12 or z>top(a)-6:continue
        R0=82.4;A=acc(R0*cos(a),R0*sin(a)).at((R0*cos(a),R0*sin(a),z),a-pi/2);w=r.uniform(1.4,2.4);arcQ(A,EM(r.choice(LITC),r.choice([1.6,2.6])) if r.random()<.78 else GL_(),0,-.6,0,w,w*1.7,5);arcF(A,WD('#a88a60'),0,-.7,0,w,w*1.7,.3,.5,5)
        if r.random()<.4:A.box(DK(),(0,-1.3,-.3),(w+2,2,.25));A.box(DK(),(0,-2.2,.8),(w+2,.14,.16));[A.box(DK(),(-w/2-.9+q*(w+1.8)/5,-2.2,.3),(.12,.12,1.1),'xXyY') for q in range(6)];A.box(SNW(),(0,-1.3,-.12),(w+2,2,.12))
def trunk(x,y,R0,r,lod=0,z0=0):
    A=acc(x,y).at((x,y,z0));N=72 if lod<1 else 34;hs=[-8,0,2,4,7,10,14,19,25,32,40,50,62,76,92,112,140,190,330,620] if lod<1 else [-8,0,4,9,16,26,40,60,90,130,190,380,700];ph=r.uniform(0,9);rn=R0*.13;n1=r.randint(7,10)
    def f(j,k):
        a=2*pi*(k%N)/N;z=hs[j];fl=1+.95*math.exp(-max(z,0)/(R0*.55));root=1+.42*math.exp(-max(z,0)/(R0*.4))*max(0,sin(a*5+ph));q=R0*fl*root*(1-.0007*max(z,0))+rn*abs(sin(a*n1+ph+1.6*nz_(z*.03,ph)+.8*nz_(cos(a)*2,sin(a)*2,z*.02)))+R0*.05*abs(sin(a*23+ph+2*nz_(z*.05,ph)))+R0*.16*nz_(cos(a)*2,sin(a)*2,z*.03+ph);return(x+q*cos(a)+R0*.35*sin(z*.013+ph),y+q*sin(a)+R0*.3*sin(z*.011+ph*2),z0+z)
    J=len(hs);ob(mesh('tk',[f(j,k) for j in range(J) for k in range(N)],[(j*N+k,j*N+(k+1)%N,(j+1)*N+(k+1)%N,(j+1)*N+k) for j in range(J-1) for k in range(N)]),BK(r.choice(['#3f2f2b','#46342c','#382a28'])))
    b0=math.atan2(-y,-x)
    for i in range(int(R0*(1.9 if lod<1 else 1.2))):
        a=b0+r.uniform(-1.5,1.5);z=r.uniform(9,95 if lod<1 else 120);q=R0*(1+.95*math.exp(-z/(R0*.55)))+rn*1.1+.8;A.at((x+q*cos(a)+R0*.35*sin(z*.013+ph),y+q*sin(a)+R0*.3*sin(z*.011+ph*2),z0+z),a+pi/2);w=r.uniform(1.8,3.0);E_=EM(r.choice(LITC),r.choice([1.8,2.8,3.6]))
        if lod<1:arcQ(A,E_,0,-.25,0,w,w*1.6,5);arcF(A,WD('#8a6a48'),0,-.3,0,w,w*1.6,.35,.6,5);A.box(DK(),(0,-1.4,-.4),(w+2.6,2.4,.35));A.box(SNW(),(0,-1.4,-.18),(w+2.6,2.4,.16));A.box(DK(),(0,-2.5,.8),(w+2.6,.18,.18))
        else:Q(A,E_,(0,-1,0),(-w/2,-.3,0),(w/2,-.3,0),(w/2,-.3,w*1.6),(-w/2,-.3,w*1.6))
def branch(x,y,R0,z,a,L,r): # a bough loaded with snow
    A=acc(x,y).at((x,y,z));n=8;P=[];g=r.uniform(-.5,.5)
    for i in range(n+1):t=i/n;b=a+g*t*t;P.append((V(((R0*.8+L*t)*cos(b),(R0*.8+L*t)*sin(b),L*(.42*t-.16*t*t+.03*sin(t*9)))),R0*.26*(1-t)**.8+.25))
    ring=lambda i:[P[i][0]+V((-sin(a)*cos(q*pi/3.5)*P[i][1],cos(a)*cos(q*pi/3.5)*P[i][1],sin(q*pi/3.5)*P[i][1])) for q in range(7)]
    for i in range(n):
        A0,B0=ring(i),ring(i+1)
        for q in range(7):A.q(WD(['#33262a','#3a2b2a'][q%2]) if q not in(1,2) else SNW(),tuple(A0[q]),tuple(A0[(q+1)%7]),tuple(B0[(q+1)%7]),tuple(B0[q]))
    for i in range(3,n,2):
        for e in(-1,1):p=P[i][0];b=a+e*r.uniform(.6,1.);l=L*r.uniform(.2,.35);q=p+V((l*cos(b),l*sin(b),l*r.uniform(.1,.5)));w=P[i][1]*.5;s_=V((-sin(b)*w,cos(b)*w,0));u=V((0,0,w));[A.q(m,tuple(p+c),tuple(p+d),tuple(q)) for m,c,d in((WD('#3a2b2a'),s_,-u),(WD('#33262a'),-u,-s_),(SNW(),-s_,u),(SNW(),u,s_))]
def fir(x,y,z,s,r,lights=1):
    A=acc(x,y).at((x,y,z),r.uniform(0,6));A.cyl(WD('#4a3424'),(0,0,-.2),.4*s,1.6*s,7,.3*s,0);G=['#234438','#2c5242','#1e3a32']
    for i in range(5):
        R1=(1.95-.33*i)*s;z1=(1.0+i*1.45)*s;h=1.9*s;n=11;A.cyl(FB(G[i%3]),(0,0,z1),R1,h,n,R1*.18,0);A.cyl(SNW(),(0,0,z1+h*.42),R1*.62,h*.62,n,R1*.12,0)
        if lights:[A.box(EM(['#ffb040','#ff7a3a','#ffd070'][(k+i)%3],9),((R1*1.0)*cos(k*2*pi/5+i),(R1*1.0)*sin(k*2*pi/5+i),z1+.12*s),(.2,.2,.26)) for k in range(5)]
    A.cyl(SNW(),(0,0,7.9*s),.4*s,1.3*s,7,.03)
def lampp(x,y,z,a,s=1.):
    A=acc(x,y).at((x,y,z),a);M_=DK();A.cyl(M_,(0,0,0),.45*s,.5*s,8,.3*s);A.box(M_,(0,0,3.6*s),(.30*s,.30*s,6.8*s),'xXyYZ');A.box(M_,(0,-.8*s,6.9*s),(.2*s,2.0*s,.2*s));A.box(M_,(0,-.45*s,6.3*s),(.14*s,.14*s,.14*s));lantern(A,0,-1.6*s,6.0*s,1.25*s,10);A.box(SNW(),(0,-.8*s,7.05*s),(.34*s,2.1*s,.14*s));p=A.M@V((0,-1.6*s,5.0*s));lightp(tuple(p),620);wmask(A,0,-.22*s,4.2*s,.62*s,random.Random(int(x*9+y)))
def stall(x,y,a,k,r):
    A=acc(x,y).at((x,y,0),a);W_=WD('#7a5434');c=['#a8342c','#2f6a6a','#d8a040','#4a3a6a','#3a6a48','#b8602c'][k%6]
    [A.box(W_,(p*2.6,q*1.4,2.7),(.26,.26,5.4 if q>0 else 4.7),'xXyY') for p in(-1,1) for q in(-1,1)];A.box(WD('#9a6e44'),(0,-.3,2.1),(5.4,2.4,.24));A.box(WD('#5a3c26'),(0,-1.45,1.1),(5.4,.1,1.8),'yY');A.box(WD('#5a3c26'),(0,1.4,2.7),(5.2,.12,5.2),'yY')
    [A.box(DK(),(-2.6+i*.65,-1.52,1.1),(.07,.06,1.8),'y') for i in range(9)]
    for j in range(9):x0=-3.0+j*.667;m=FB(c if j%2 else '#e8dcc4');P=[(x0,-2.3,4.5),(x0+.667,-2.3,4.5),(x0+.667,1.7,5.7),(x0,1.7,5.7)];Q(A,m,(0,-.3,1),*P);Q(A,m,(0,0,-1),*[(a_,b,c_-.05) for a_,b,c_ in P]);Q(A,m,(0,-1,0),(x0,-2.3,3.95),(x0+.667,-2.3,3.95),(x0+.667,-2.3,4.5),(x0,-2.3,4.5));Q(A,SNW(),(0,-.3,1),(x0,-1.6-.3*abs(sin(j*2)),4.95),(x0+.667,-1.6-.3*abs(sin(j*2+2)),4.95),(x0+.667,1.7,5.95),(x0,1.7,5.95))
    lantern(A,-2.0,-1.9,3.7,.8,11);lantern(A,2.0,-1.9,3.7,.8,11);p=A.M@V((0,-1.9,3.6));lightp(tuple(p),420)
    if k%6==0:
        for i in range(26):h=r.uniform(.35,1.0);X=-2.3+(i%13)*.38;Y=-.9+(i//13)*.9;A.cyl(PN('#f0e6d0'),(X,Y,2.22),.13,h,8);A.box(EM('#ffc060',14),(X,Y,2.22+h+.12),(.08,.08,.2)) if i%2==0 else 0
    elif k%6==1:
        for i in range(12):wmask(A,-2.0+(i%5)*1.0,1.30,2.95+(i//5)*1.0,.46,r)
        [wmask(A,-1.8+i*.9,-.7,2.72,.44,r) for i in range(5)]
    elif k%6==2:[A.cyl(WD(['#c87a34','#d89448','#b86a2a'][i%3]),(-2.1+(i%7)*.7,-.9+(i//7)*.8,2.22),.27,.34,8,.18) for i in range(14)]
    elif k%6==3:[A.cyl(MT('#8a5a34'),(q*1.4,-.1,2.22),.8,1.0,12,.7) for q in(-1,1)];[A.cyl(PN('#c83a34'),(-.5+i*.34,-1.0,2.22),.13,.34,7) for i in range(4)]
    elif k%6==4:[A.box(FB(['#a8342c','#e8dcc4','#2f6a6a','#d8a040'][i%4]),(-2.1+i*.7,-.4,2.5+.0),(.6,1.2,.5)) for i in range(7)];[A.box(FB(['#a8342c','#d8a040','#4a6a8a','#e8dcc4','#6a3a5a'][i]),(-2.0+i,1.2,3.9),(.7,.14,1.7)) for i in range(5)]
    else:
        for i in range(9):A.cyl(WD(['#c89a5a','#a87848'][i%2]),(-2.2+i*.55,-.5,2.22),.18,.6+.2*(i%3),8,.1);A.box(PN(MK[i%9]),(-2.2+i*.55,-.5,2.95+.2*(i%3)),(.36,.3,.36))
def tower():
    A=acc(0,39).at((0,39.5,0));W_=WD('#6a4a30');W2=WD('#54382a');T=DK();G=GD('#d8a040');w=10.;y=-w/2
    A.box(SN('#5a5450'),(0,0,1),(w+1.6,w+1.6,3))
    for f,(z,h,q) in enumerate(((0,13,1.),(13,19,.96),(32,12,1.04))):
        ww=w*q;A.box(W_ if f%2==0 else W2,(0,0,z+h/2),(ww,ww,h),'xXyYZz');[A.box(T,(e*ww/2,u*ww/2,z+h/2),(.9,.9,h),'xXyY') for e in(-1,1) for u in(-1,1)];A.box(T,(0,0,z+h),(ww+1.2,ww+1.2,.7));A.box(SNW(),(0,0,z+h+.4),(ww+1.0,ww+1.0,.16))
        n=11
        for k in range(4):A.at((0,39.5,0),k*pi/2);[A.box(T,(-ww/2+i*ww/n,-ww/2-.02,z+h/2),(.08,.1,h-.8),'y') for i in range(1,n)]
        A.at((0,39.5,0))
    y=-5.05;arcQ(A,mat('#1a0f0a','paint',r=.5,var=0),0,y-.1,3.0,4.0,7.4);arcF(A,WD('#c8a070'),0,y-.3,3.0,4.0,7.4,.5,.7,9)
    # the great mask
    W,H,zc,B=5.2,7.6,22.6,2.2;y0=-4.8;sx=lambda v,k:math.copysign(abs(v)**k,v);O=39.5
    def p(a,q,bk=0):
        zz=H*q*sx(sin(a),.72);xx=W*q*sx(cos(a),.72)*(1-.30*(zz/H)**2 if zz<0 else 1);d=.55*math.exp(-((abs(xx)-2.15)/1.5)**2-((zz-2.0)/1.1)**2);ck=.45*math.exp(-((abs(xx)-3.0)/1.1)**2-((zz+1.3)/1.1)**2);return(xx,O+y0-.5-B*(1-q**2.6)+d-ck,zc+zz)
    n=128;Q_=[1.,.985,.96,.92,.87,.81,.74,.66,.58,.5,.42,.34,.26,.18,.1];v=[p(2*pi*i/n,q) for q in Q_ for i in range(n)]+[(0,O+y0-.5-B,zc)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(Q_)-1) for i in range(n)]+[((len(Q_)-1)*n+i,(len(Q_)-1)*n+(i+1)%n,len(v)-1) for i in range(n)];ob(mesh('gm',v,f),WD('#cc9c62'))
    tube([p(2*pi*i/40+.01,1.) for i in range(41)],[.42]*41,WD('#7a4a2a'),None,6,6)
    v=[p(2*pi*i/n,1.) for i in range(n)]+[(p(2*pi*i/n,1.)[0],O+y0+.5,p(2*pi*i/n,1.)[2]) for i in range(n)];ob(mesh('gs',v,[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]),WD('#5a3420'))
    def sf(x,z):
        Z=(z-zc)/H;w=W*(1-.30*Z*Z if Z<0 else 1);q=min(1,(abs(x/w)**2.78+abs(Z)**2.78)**.36);zz=z-zc;return O+y0-.5-B*(1-q**2.6)+.55*math.exp(-((abs(x)-2.15)/1.5)**2-((zz-2.0)/1.1)**2)-.45*math.exp(-((abs(x)-3.0)/1.1)**2-((zz+1.3)/1.1)**2)
    yf=O+y0-.5-B-.12;D_=mat('#0e0705','stone')
    for e in(-1,1):
        cx=e*2.15;cz=24.6;el=lambda a,k:(cx+1.45*k*cos(a),cz+.95*k*math.copysign(abs(sin(a))**.9,sin(a)));m_=48
        v=[(cx,yf+.25,cz)]+[(el(2*pi*i/m_,1.02)[0],yf+.25,el(2*pi*i/m_,1.02)[1]) for i in range(m_)];ob(mesh('ey',v,[(0,1+i,1+(i+1)%m_) for i in range(m_)]),D_);tube([(el(2*pi*i/m_+.01,1.13)[0],yf+.16,el(2*pi*i/m_+.01,1.13)[1]) for i in range(m_+1)],[.24]*(m_+1),WD('#8a5a34'),None,4,6)
        P=[(cx-1.75,26.15+(.65 if e<0 else -.05)),(cx-.6,26.75+(.35 if e<0 else .12)),(cx+.6,26.75+(.12 if e<0 else .35)),(cx+1.75,26.15+(-.05 if e<0 else .65))];tube([(a_,sf(a_,c_)-.05,c_) for a_,c_ in P],[.12,.34,.34,.12],WD('#4a2818'),None,10,6)
        v=[(e*3.0,sf(e*3.0,21.3)-.05,21.3)]+[(e*3.0+.9*q*cos(2*pi*i/40),sf(e*3.0+.9*q*cos(2*pi*i/40),21.3+.9*q*sin(2*pi*i/40))-.05,21.3+.9*q*sin(2*pi*i/40)) for q in(.5,1.) for i in range(40)];ob(mesh('ck',v,[(0,1+i,1+(i+1)%40) for i in range(40)]+[(1+i,41+i,41+(i+1)%40,1+(i+1)%40) for i in range(40)]),WD('#a83a2c'))
    lathe([(.0,3.9),(.18,3.5),(.30,2.4),(.50,1.2),(.78,.35),(.70,.08),(0,0)],WD('#d8a86a'),(0,O+y0-.5-B-.05,21.2),(-.10,0,0),None,40)
    mz=lambda u:(u*2.75,sf(u*2.75,18.75-1.0*(1-u*u))-.02,18.75-1.0*(1-u*u));tube([mz(-1+i/10) for i in range(21)],[.09]+[.27]*19+[.09],D_,None,4,6)
    [tube([(mz(u)[0],mz(u)[1]-.16,mz(u)[2]-.46),(mz(u)[0],mz(u)[1]-.24,mz(u)[2]+.46)],[.075,.075],WD('#e0c090'),None,2,4) for u in[-.78+i*.195 for i in range(9)]]
    for i in range(19):a=-.38+(pi+.76)*i/18;t=p(a,1.);k=1.5 if i%2 else 1.0;u=V((cos(a)*W*.9,0,sin(a)*H*.8)).normalized();cyl((t[0]+u.x*k*.8,O+y0-.2,t[2]+u.z*k*.8),.46,.03,k*1.8,GD('#d8a040'),(0,pi/2-math.atan2(u.z,u.x),0),None,20,0)
    # the clock
    cz=38.2;yk=-5.35;n=96
    for i in range(n):a,b=2*pi*i/n,2*pi*(i+1)/n;P=lambda r,a,yy:(r*cos(a),yy,cz+r*sin(a));Q(A,EM('#ffe0a8',1.15),(0,-1,0),P(3.9,a,yk),P(3.9,b,yk),(0,yk,cz));Q(A,G,(0,-1,0),P(3.9,a,yk-.3),P(3.9,b,yk-.3),P(4.6,b,yk-.3),P(4.6,a,yk-.3));Q(A,G,(cos(a),0,sin(a)),P(4.6,a,yk-.3),P(4.6,b,yk-.3),P(4.6,b,yk+.8),P(4.6,a,yk+.8));Q(A,DK(),(-cos(a),0,-sin(a)),P(3.9,a,yk-.3),P(3.9,b,yk-.3),P(3.9,b,yk),P(3.9,a,yk))
    for i in range(12):a=i*pi/6;A.at((0,39.5+yk-.05,cz),0);A.M=A.M@Matrix.Rotation(a,4,'Y');A.box(DK(),(0,0,3.2),(.34 if i%3 else .6,.12,.95))
    A.at((0,39.5,0))
    # roof
    zt=44.5;hh=15;w2=w*.52+1.2;S=SNW()
    for k in range(4):
        A.at((0,39.5,zt),k*pi/2);Q(A,WD('#3a2a28'),(0,-1,.4),(-w2,-w2,0),(w2,-w2,0),(0,0,hh));Q(A,S,(0,-1,.4),(-w2*.86,-w2*.86-.35,hh*.10),(w2*.86,-w2*.86-.35,hh*.10),(0,-.1,hh+.5));A.box(DK(),(0,-w2,-.1),(2*w2+.3,.4,.5));[A.cyl(mat('#bcd8e8','paint',r=.1,var=0),(-w2+.6+i*(2*w2-1.2)/9,-w2,-1.6+.5*(i%3)),.02,1.4-.5*(i%3),5,.13,0) for i in range(10)]
    A.at((0,39.5,zt));A.cyl(G,(0,0,hh-.6),.3,3.4,8,.05);A.cyl(G,(0,0,hh+.4),.6,.6,10,.3)
    # the stage
    A.at((0,0,0));z=3.0;x0=8.0;ya,yb=26.6,34.4
    for i in range(20):A.box(WD(['#8a6240','#7a5434','#966c48'][i%3]),(-x0+.4+i*.8,(ya+yb)/2,z-.12),(.77,yb-ya,.24))
    for i in range(20):A.box(WD(['#5a3c28','#4e3424'][i%2]),(-x0+.4+i*.8,ya+.15,z/2-.1),(.76,.2,z-.1),'yxX')
    [A.box(WD('#5a3c28'),(e*x0,(ya+yb)/2,z/2-.1),(.2,yb-ya,z-.1),'xXY') for e in(-1,1)]
    for j in range(5):A.box(WD('#8a6240'),(0,ya-.35-j*.7,(z-.5-j*.55)/2),(4.4,.72,z-.5-j*.55),'xXyZ')
    r=random.Random(2)
    for e in(-1,1):
        for k in range(3):X=e*(3.2+k*2.35);A.box(DK(),(X,ya+.3,z+1.0),(.24,.24,2.0),'xXyYZ');wmask(A,X,ya+.1,z+1.45,.5,r)
        A.box(DK(),(e*5.5,ya+.3,z+1.9),(4.8,.2,.2));A.box(SNW(),(e*5.5,ya+.3,z+2.04),(4.8,.3,.12))
        A.cyl(MT('#3a3230'),(e*7.0,ya+1.8,z),.3,2.4,8,.2);A.cyl(MT('#3a3230'),(e*7.0,ya+1.8,z+2.2),.5,.7,10,1.0,0);[A.cyl(EM(['#ff7a20','#ffb040','#ff9a30'][i%3],10),(e*7.0+.4*cos(i*2.1),ya+1.8+.4*sin(i*2.1),z+2.6),.30,1.2+.4*(i%2),6,.02,0) for i in range(4)];lightp((e*6.4,ya+1.0,z+4.4),1500,'#ff9a44',.6)
        for k in range(5):A.box(FB(['#a8342c','#e8d8b0'][k%2]),(e*(2.9+k*.55),yb-.35,z+4.2),(.5,.12,8.0))
    lightp((0,26,37.6),1800,'#ffd8a0',2.);lightp((0,30.0,12.0),900,'#ffb060',1.)
def strings():
    r=random.Random(8);O=[]
    for k in range(11):
        a=k*2*pi/11+.15;b=a+pi*(.80 if k%2 else 1.12);p0=V((41.5*cos(a),41.5*sin(a),15.5));p1=V((41.5*cos(b),41.5*sin(b),15.5));L=(p1-p0).length;n=int(L/2.3);sag=5.2
        pt=lambda t:p0.lerp(p1,t)-V((0,0,sag*4*t*(1-t)))
        for u in range(n):
            q0,q1=pt(u/n),pt((u+1)/n);A=acc(q0.x,q0.y).at((0,0,0));
            for d in((0,0,.05),(.04,.04,0)):d=V(d);A.q(DK(),tuple(q0-d),tuple(q1-d),tuple(q1+d),tuple(q0+d));A.q(DK(),tuple(q0+d),tuple(q1+d),tuple(q1-d),tuple(q0-d))
            if u:LAN.append([round(v_,3) for v_ in q0]+[(u+k)%4,round(.9+.35*((u*7+k)%3),2)])
            if u%6==3:lightp(tuple(q0-V((0,0,1.6))),620,'#ffa858',.5)
def hill(x,y):
    r=math.hypot(x,y);pth=math.exp(-(x/5.2)**4) if y<0 else 0;h=-(r-92)*.03+(1-pth)*(4.2*nz_(x*.024,y*.024)+1.6*nz_(x*.07,y*.07,5)+1.9)+pth*(.22*nz_(x*.5,y*.5,2)-.1);return h-(.5 if r<94 else 0)
def outside():
    N=220;rs=[90,93,96,100,104,108,113,118,124,131,139,148,158,170];g=lambda R_,nm:ob(mesh(nm,[(q*cos(2*pi*k/N),q*sin(2*pi*k/N),hill(q*cos(2*pi*k/N),q*sin(2*pi*k/N))) for q in R_ for k in range(N)],[(j*N+k,(j+1)*N+k,(j+1)*N+(k+1)%N,j*N+(k+1)%N) for j in range(len(R_)-1) for k in range(N)]),SNW());g(rs,'gn');g([170,186,206,230,262,300,350,420],'gf')
    P=[];nx,ny=34,150
    v=[(-6.8+13.6*i/nx,-94-ny*.5*j/ny,0) for j in range(ny+1) for i in range(nx+1)];ft=[(0.4+.42*(1 if k%2 else -1)+.1*sin(k*3.1),-168+k*1.27) for k in range(58)]
    def hz(x,y):
        h=hill(x,y)+.10
        for fx,fy in ft:
            if abs(y-fy)<1.2:d=((x-fx)/.36)**2+((y-fy)/.62)**2;h-=.26*math.exp(-d**2);h+=.07*math.exp(-(d-1.9)**2*1.5)
        return h-.4*max(0,(abs(x)-5.4)/1.4)**2
    ob(mesh('ph',[(x,y,hz(x,y)) for x,y,_ in v],[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(ny) for i in range(nx)]),SNW())
    r=random.Random(77);T=[(-27,-128,11),(30,-141,13),(-50,-180,16),(58,-196,17),(-16,-236,14),(20,-290,17),(135,-60,15),(-138,-40,16),(-128,52,14),(132,48,17),(88,118,15),(-84,124,17),(12,150,19),(-40,182,15),(62,180,16),(178,-120,18),(-182,-112,17),(205,20,18),(-208,28,20),(190,118,18),(-186,128,19),(-95,220,18),(120,230,18),(0,250,20),(-110,-250,19),(112,-270,20),(240,-210,20),(-240,-200,20),(280,80,22),(-285,95,22),(200,240,22),(-200,245,22)]+[(360*cos(q*.273+.1)*(1+.18*(q%3)),360*sin(q*.273+.1)*(1+.18*(q%3)),15+5*(q%4)) for q in range(23)]+[(q*24-120,-330-22*(q%3),11+3*(q%3)) for q in range(11)]+[(q*26-130,300+24*(q%3),12+3*(q%3)) for q in range(11)]
    for i,(x,y,R0) in enumerate(T):
        trunk(x,y,R0,r,0 if i<3 or 6<=i<13 else 1,-2)
        for j in range(5 if i<16 else 3):branch(x,y,R0,r.uniform(42,120)+j*22,r.uniform(0,2*pi),r.uniform(34,64),r)
    for i in range(46):
        a=r.uniform(0,2*pi);q=r.uniform(100,190);x,y=q*cos(a),q*sin(a)
        if da(a,GA)*q<8 or any(math.hypot(x-t[0],y-t[1])<t[2]*2.3 for t in T):continue
        fir(x,y,hill(x,y)-.4,r.uniform(1.2,2.2),r,0)
    for j in range(9):
        for e in(-1,1):y=-96-j*13;lampp(e*6.4,y,hill(e*6.4,y)-.15,e*-pi/2 if 0 else (pi/2 if e<0 else -pi/2),1.) if j%2==(e>0) else None
def build():
    reset();FM_.clear();R.seed(8);r=random.Random(33);LPS.clear();LAN.clear();floor_();bark();tower();strings();outside()
    # houses round the square, then two higher rows
    n=20
    for k in range(n):
        a=2*pi*(k+.5)/n
        if da(a,GA)*45<8.5 or da(a,pi/2)*45<9.5:continue
        w=r.uniform(9.4,11.4);casa(45.6*cos(a),45.6*sin(a),0,a-pi/2+r.uniform(-.05,.05),w,8.6,r.choice([7.6,12.4,13.2,18.]),r,0)
    for k in range(25):
        a=2*pi*(k+.2)/25
        if da(a,GA)*61<11.5:continue
        casa(61.5*cos(a),61.5*sin(a),7,a-pi/2+r.uniform(-.06,.06),r.uniform(9.5,12),9,r.choice([12.6,13.4,18.4,19.]),r,1)
    for k in range(27):
        a=2*pi*(k+.6)/27
        if da(a,GA)*75<13:continue
        casa(75*cos(a),75*sin(a),14,a-pi/2+r.uniform(-.06,.06),r.uniform(9,12),8,r.choice([7,12.6,13.4]),r,2)
    for k in range(12):
        a=k*pi/6+pi/12
        if da(a,pi/2)>.3:lampp(35.6*cos(a),35.6*sin(a),0,a-pi/2)
    for k,a in enumerate((-2.62,-2.1,-1.05,-.52,.0,3.14)):stall(33.2*cos(a),33.2*sin(a),a-pi/2,k,r)
    for a in(-2.36,-.79,.3,2.85,-1.8,-1.34):fir(36.5*cos(a),36.5*sin(a),0,r.uniform(1.0,1.25),r)
    for e in(-1,1):
        for q in(47,58,69,80):lampp(e*5.0,-q,0,(pi/2 if e<0 else -pi/2),.95)
    [a.flush() for a in ACS.values()];dinner()
    global EMS;EMS=[(m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value) for m in bpy.data.materials if m.use_nodes and m.name.startswith('emit')]
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v*.035
    world(elev=52,rot=-118,strength=.42,sune=1.7,ang=2.5,sunc='#a8c8ff',top='#0c1c40',mid='#22406e',low='#3a5a86')
def dinner():
    src=open('/home/claude/bl/rooms7.py').read();ns=dict(globals(),PL=PT,ST=SN,PT=PN);exec(src[src.index("def shell("):src.index("def bakery")],ns);sh,loaf,windowr,pot,arch,fire,cand=[ns[k] for k in('shell','loaf','windowr','pot','arch','fire','candle')]
    g=E((500,0,0));cand_=lambda g,p,s=1:(cyl((p[0],p[1],p[2]+.3*s),.11*s,.12*s,.6*s,mat('#f4e6c8','stone'),par=g,n=24),tube([(p[0],p[1],p[2]+.58*s),(p[0],p[1],p[2]+.68*s)],[.015,.015],DK(),g,2,3),lathe([(.0,-.02),(.045*s,.03*s),(.062*s,.09*s),(.045*s,.17*s),(.018*s,.27*s),(0,.34*s)],EM('#ffb04a',5),(p[0],p[1],p[2]+.64*s),par=g,n=20));sh(g,'#6a4e3a','#4a3226',('#7a5434','#6a4628','#8a6040'));r=random.Random(3)
    for j in range(8):
        for i in range(8):
            x=-3.15+i*.9+(j%2)*.2;z=.4+j*.72
            if not(-2.0<x<2.05 and z<4.0):box((x,5.75,z),(.84,1.3,.66),SN(['#7a706a','#6a625c','#8a7e76','#5c5450'][r.randrange(4)]),.12,par=g)
    [box((-2.25+i*.92+(k%2)*.38-.1*0,5.85,6.48+k*.62),(.86,1.1,.57),SN(['#7a706a','#6a625c','#8a7e76','#5c5450'][(i*3+k*5)%4]),.10,par=g) for k in range(8) for i in range(5 if k%2 else 6)]
    box((0,5.0,6.0),(7.4,1.4,.34),WD('#4a2c1a'),.07,par=g);arch(g,0,5.15,3.5,2.1,.1,.8,('#6a625c','#8a7e76','#7a706a'));fire(g,0,5.45,.1,1.35,15);[cand_(g,(x,4.8,6.17),1.1) for x in(-3.0,-2.2,2.4,3.1)]
    # the table, long side to the fire, five bowls
    t=E((0,-.4,0),(0,0,0),g);[box((-1.5+i*.75,0,2.72),(.73,7.0,.24),WD(['#8a5e38','#7a5230','#966a42'][i%3]),.04,par=t) for i in range(5)];[box((x*1.5,y*3.0,1.3),(.36,.36,2.6),WD('#4a2c1a'),.05,par=t) for x in(-1,1) for y in(-1,1)];box((0,0,2.86),(1.3,7.2,.04),FB('#a83a30'),.01,par=t);[box((0,q*3.55,2.55),(1.3,.05,.65),FB('#a83a30'),.01,par=t) for q in(-1,1)]
    for x,y in((-1.35,1.6),(-1.35,-1.5),(1.35,1.6),(1.35,-1.5),(0,3.0)):lathe([(.02,.02),(.30,.03),(.46,.16),(.54,.32),(.50,.34),(.44,.24),(.02,.235)],WD('#c89a64'),(x,y,2.84),par=t,n=40);lathe([(.0,.262),(.455,.262)],mat('#c8702a','paint'),(x,y,2.84),par=t,n=40);[sph((x+.22*cos(q*2.1+x),y+.2*sin(q*2.1+x),3.11),(.07,.07,.04),WD(['#e0a050','#7a9a4a','#d85a34'][q]),par=t,sub=2) for q in range(3)];tube([(x+.62,y-.3,2.9),(x+.64,y+.0,2.9),(x+.66,y+.35,2.93)],[.04,.035,.09],WD('#e0c090'),t)
    [cand_(t,(x,y,2.86),s) for x,y,s in((0,1.1,1.5),(.22,.7,1.1),(-.2,.75,.9),(0,-1.9,1.4),(.25,-1.6,1.0))];loaf((0,-.4,3.15),1.3,t,0);loaf((.3,-2.8,3.1),.9,t,1);cyl((-.3,2.1,3.2),.30,.22,.7,PN('#4a6a7a'),(pi,0,0),t,18)
    for x,y,a in((-3.0,1.2,pi/2),(-3.0,-1.9,pi/2),(3.0,1.2,-pi/2),(3.0,-1.9,-pi/2),(0,4.35,0)): # stools
        cyl((x,y,1.42),.82,.82,.24,WD('#8a5e38'),par=g,n=26);[cyl((x+.5*cos(k*2.1),y+.5*sin(k*2.1),.7),.10,.14,1.4,WD('#4a2c1a'),par=g,n=8) for k in range(3)]
    windowr(g,-6.5,6.0,3.2,3.6,'#7a3a34') if 0 else None
    for x in(-6.6,6.6):
        box((x,6.36,6.0),(3.2,.1,3.6),EM('#5a80b0',.8),.01,par=g);[box((x+q*1.6,6.2,6.0),(.28,.4,3.9),WD('#4a2c1a'),.05,par=g) for q in(-1,0,1)];[box((x,6.2,6.0+q*1.8),(3.6,.4,.28),WD('#4a2c1a'),.05,par=g) for q in(-1,0,1)];box((x,5.95,4.3),(4.0,.8,.2),WD('#5a3420'),.05,par=g);box((x,5.95,4.5),(3.4,.5,.22),SNW(),.08,par=g)
    for i,(x,c) in enumerate(((-8.3,'#6a4a34'),(-7.5,'#4a6a7a'),(-6.7,'#a84a3a'),(-5.9,'#d8a860'),(-5.1,'#2a2220'))):box((x,6.0,3.75),(.12,.5,.12),WD('#c8a070'),.02,par=g);box((x,5.85,2.6),(.62,.40,2.1),FB(c),.18,par=g)
    for x,z,s,c in((-4.0,8.7,1.,'#5a4a3a'),(4.0,8.7,.9,'#4a5a5a'),(-8.3,9.0,.8,'#5a3a3a'),(8.3,8.9,.8,'#3a4a3a')):box((x,6.2,z),(1.5*s,.16,1.8*s),WD('#c8a060'),.06,par=g);box((x,6.1,z),(1.2*s,.06,1.5*s),FB(c),.01,par=g);box((x,6.05,z+.1*s),(.55*s,.05,.6*s),mat('#e0b090','skin',var=0),.12,par=g);box((x,6.04,z-.5*s),(.9*s,.05,.5*s),FB('#2f4a5a'),.08,par=g)
    box((7.6,2.6,1.9),(2.2,3.4,3.8),WD('#5a3a24'),.08,par=g);[cyl((7.0+.6*(i%3),1.4+i*.5,4.15),.24,.18,.6,PN(['#c8643a','#e0d0b0','#4a6a7a'][i%3]),(pi,0,0),g,14) for i in range(5)];[(tube([(x,2.4,10.4),(x,2.4,8.6)],[.03,.03],DK(),g,2),tube([(x,2.4,8.7),(x+.3,2.3,8.0),(x+.1,2.3,7.5)],[.08,.14,.03],FB(c),g)) for x,c in((-5.,'#7a8a4a'),(-4.2,'#c8903a'),(4.2,'#a8483a'),(5.,'#7a8a4a'),(5.8,'#d8b060'))]
    cyl((0,-1.2,.02),5.0,5.0,.05,FB('#5a2a2a'),par=g,n=44);cyl((0,-1.2,.04),4.4,4.4,.05,FB('#c8a060'),par=g,n=44);cyl((0,-1.2,.06),4.1,4.1,.05,FB('#4a3a3a'),par=g,n=44)
def night():
    s=bpy.context.scene
    for o in list(s.objects):
        if o.type=='LIGHT':bpy.data.objects.remove(o)
    for m,v in EMS:m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=v
    world(elev=52,rot=-118,strength=.30,sune=.8,ang=3,sunc='#a8c8ff',top='#0c1c40',mid='#22406e',low='#3a5a86')
    LPS.extend([((500,3.6,1.8),1000,'#ff7a30',.7),((500,.6,5.0),420,'#ffb860',.3),((500,-2.4,4.8),340,'#ffb860',.3),((497,-9,8.5),260,'#7aa0e0',2.)])
    print('lampes',len(LPS));json.dump(LAN,open(sys.argv[2]+'/lan.json','w'))
    for p,e,c,rr in LPS:l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c)[:3];l.shadow_soft_size=rr;o=bpy.data.objects.new('p',l);o.location=p;s.collection.objects.link(o)
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True);go(build,sys.argv[2],night,int(sys.argv[1]))
