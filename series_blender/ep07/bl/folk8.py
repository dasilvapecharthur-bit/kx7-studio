# feature-film people : sculpted heads, real eyes with eyelids, tapered bodies, one piece sleeves that bend, strands of hair
import sys;_A=sys.argv[1:];sys.argv=[sys.argv[0]]
_f=open('/home/claude/bl/folk7.py').read()
_a=_f.index("import sys;ONLY");_b=_f.index("class Folk:");_c=_f.index("def tufts(");_d=_f.index("# ------------------------------------------------------------------ faces")
_pre=_f[_a:_b].replace("exec(code.replace(","_CODE=(code.replace(").replace('s.cycles.samples=20"))','s.cycles.samples=20").replace("Ca.append(C)","Ca.append(vcol(m,C))"))\nexec(_CODE)')
exec(_pre)
from mathutils.bvhtree import BVHTree
def vcol(m,C):
    a=m.attributes.get('vc')
    if a:
        x=np.empty(len(m.vertices)*4,np.float32);a.data.foreach_get('color',x);x=x.reshape(-1,4);C[:,:3]=x[:,:3]
        C[abs(x[:,3]-.5)<.01,3]=.08
    return C
def setvc(me,col):
    a=me.attributes.new('vc','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.asarray(col,np.float32).ravel())
LN=lambda c:np.array(lin(c)[:3])
def loft(par,mt,rings,nu=64,e=2.35,fold=None,cap=True,name='lo'):
    """rings: (z,cx,cy,rx,ry) smooth through"""
    R=np.array(rings,float);n=len(R);T=np.linspace(0,n-1,(n-1)*4+1);v=[];
    def cr(t):
        i=min(int(t),n-2);u=t-i;p0,p1,p2,p3=R[max(i-1,0)],R[i],R[i+1],R[min(i+2,n-1)];return .5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
    for t in T:
        z,cx,cy,rx,ry=cr(t);rx=max(rx,.004);ry=max(ry,.004)
        for i in range(nu):
            a=2*pi*i/nu;k=1+(fold(a,z) if fold else 0);v.append((cx+rx*k*sg(cos(a),2/e),cy+ry*k*sg(sin(a),2/e),z))
    m=len(T);f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(m-1) for i in range(nu)]
    if R[-1][0]<R[0][0]:f=[q[::-1] for q in f]
    if cap:f+=[tuple(range(nu))[::(1 if R[-1][0]<R[0][0] else -1)],tuple(range((m-1)*nu,m*nu))[::(-1 if R[-1][0]<R[0][0] else 1)]]
    return ob(mesh(name,v,f),mt,par=par)
def strand(P,R_,H,par,res=5,bev=10,flat=.62,cen=(0,.05,.8),groove=.10):
    P=[V(p) for p in P];n=len(P);pts=[];rad=[]
    for i in range(n-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
        for j in range(res):
            u=j/res;pts.append(.5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3));w=u*u*(3-2*u);rad.append(R_[i]*(1-w)+R_[i+1]*w)
    pts.append(P[-1]);rad.append(R_[-1]);v=[];C=V(cen);nb=bev
    for i,(p,r) in enumerate(zip(pts,rad)):
        t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();o=p-C;o=(o-t*o.dot(t));o=o.normalized() if o.length>1e-4 else V((0,-1,0));s=t.cross(o)
        for k in range(nb):a=2*pi*k/nb;g=1-groove*(k%2);v.append(p+s*(r*1.12*cos(a)*g)+o*(r*flat*sin(a)*g))
    m=len(pts);f=[(j*nb+i,j*nb+(i+1)%nb,(j+1)*nb+(i+1)%nb,(j+1)*nb+i) for j in range(m-1) for i in range(nb)]+[tuple(range(nb))[::-1],tuple(range((m-1)*nb,m*nb))];f=[q[::-1] for q in f]
    return ob(mesh('sd',v,f),H,par=par)
def gather(par,mt,items,vox,sm,it=.5,extra=None):
    bm=bmesh.new()
    if extra:bm.from_mesh(extra)
    for q in items:
        p,r=q[0],q[1];r=(r,)*3 if not isinstance(r,tuple) else r
        if len(q)==4:
            p2,r2=q[2],q[3];r2=(r2,)*3 if not isinstance(r2,tuple) else r2;n=max(3,int((V(p2)-V(p)).length/(min(r+r2)*.45)))
            for i in range(n+1):k=i/n;bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1,matrix=Matrix.Translation(V(p).lerp(V(p2),k))@Matrix.Diagonal((*[a+(b-a)*k for a,b in zip(r,r2)],1)))
        else:
            M=Matrix.Translation(p)@(Euler(q[2]).to_matrix().to_4x4() if len(q)==3 else Matrix.Identity(4))@Matrix.Diagonal((*r,1));bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1,matrix=M)
    me=bpy.data.meshes.new('fu');bm.to_mesh(me);bm.free();o=ob(me,None,par=par);a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;b=o.modifiers.new('s','SMOOTH');b.factor=it;b.iterations=sm
    bpy.context.view_layer.update();e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());nm=bpy.data.meshes.new_from_object(e);o.modifiers.clear();o.data=nm;nm.materials.clear();nm.materials.append(mt);nm.shade_smooth();return o
KW={} # eye settings of the one being built
FINE=1.
class Folk:
    def __init__(s,skin,top,legs='#4a3a30',shoe='#5a3a24',hd=(.68,.62,.68,3.2,0.),wt=1.,belly=0.,nose=('btn',1.),ear=1.,sleeve=None,skirt=None,belt='#4a2e1e',cuff=None,glove=None,neck=0.,trim=None):
        w,d,h,e,tp=hd;e=2+.35*(e-2);d*=1.02;h*=1.04;s.skin=skin;s.q=.3;s.wt=wt;s.belly=belly;s.hd=(w,d,h,e,tp);s.zc=zc=.09+h+neck;g=s.g=E((0,0,0));m=lambda c,k='fabric',**o:mat(c,k,var=0,**o);s.m=m;s.Sk=Sk=m(skin,'skin');T=m(top);SL=m(sleeve or top);L=m(legs);Sh=m(shoe,'leather');Gl=m(glove,'leather') if glove else Sk
        s.b0=E((0,0,2.45),(0,0,0),g);kx=.80;b=s.b=E((0,0,0),(0,0,0),s.b0);b.scale=(kx,.94,1);W=.92*wt;B=belly;D=.52
        bl=lambda z:exp_(-((z-.62)/.55)**2)*B
        R=[]
        for z,x,y in((-.25,.80,.88),(.05,.82,.92),(.30,.80,.90),(.70,.86,.96),(1.10,.95,1.04),(1.42,.97,1.02),(1.64,.86,.86),(1.80,.60,.68),(1.92,.40,.52),(2.02,.31,.44)):
            k=bl(z);R.append((z,0,-.30*k-.03,W*x*(1+.24*k),D*y*(1+.72*k)))
        fo=lambda a,z:.010*sin(a*5+z*3.1)*(z<1.5)+.012*sin(a*9-z*5)*max(0,1-abs(z-.45)/.5)
        loft(b,T,R,64,2.25,fo)
        k0=bl(.30);RX=W*.80*(1+.24*k0);RY=D*.90*(1+.72*k0);cy=-.30*k0-.03
        if belt:tor((0,cy,.30),RX*1.02,.075,m(belt,'leather'),par=b,s=(1,RY/RX*1.03,1.5));box((0,cy-RY*1.05,.30),(.30,.09,.26),m('#d8a03c','gold'),.04,par=b)
        if skirt is not None:
            q=skirt;s.q=q;nf=11;amp=.05 if q>1 else .035;F0=1+.24*k0;fl=1.06+.10*min(q,2)
            fd=lambda a,z:amp*max(0,min(1,(.25-z)/(q+.25)))*(sin(a*nf+.6*sin(a*2))+.35*sin(a*23))
            s.sk=lambda z:(RX*(1.03+(fl*1.12-1.03)*((.34-z)/(.34+q))**.8),max(RY*1.06,.56*wt)*(1.0+(fl-1.0)*((.34-z)/(.34+q))**.8))
            rg=[(z,0,cy,*s.sk(z)) for z in[.34-(.34+q)*i/6 for i in range(7)]];x,y=rg[-1][3:];rg+=[(-q-.02,0,cy,x*.985,y*.98),(-q+.10,0,cy,x*.92,y*.90)];loft(b,T,rg,88,2.15,fd,False)
            if trim:zz=[-q+.20,-q+.10,-q-.03];loft(b,m(trim),[(z,0,cy,s.sk(max(z,-q))[0]*1.018,s.sk(max(z,-q))[1]*1.02) for z in zz],88,2.15,fd,False)
        if trim:tor((0,-.02,1.93),.40*W,.06,m(trim),(.10,0,0),b,(1,.62,1.1))
        hh=s.h=E((0,0,1.96),(0,0,0),s.b0)
        # ---- head : a sculpted surface, then nose and ears melted into it
        EW,EH,DX=KW.get('ew',8),KW.get('eh',8),KW.get('dx',18.5);s.er=er=.262*(EW/8.4)**.75*(w/.70)**.45;s.ex=ex=min(w*.56,.292*(DX/18.5)*(w/.70)**.7);s.ez=ez=zc+h*.06
        ex=s.ex=max(ex,er*1.10);nu,nv=88,60;v=[]
        ga=lambda p,c,r:exp_(-sum(((p[i]-c[i])/r[i])**2 for i in range(3)))
        for j in range(nv+1):
            b_=-pi/2+pi*j/nv
            for i in range(nu):
                a=2*pi*i/nu;x=sg(cos(b_),2/e)*sg(cos(a),2/e) if j not in(0,nv) else 0;y=sg(cos(b_),2/e)*sg(sin(a),2/e) if j not in(0,nv) else 0;z=sg(sin(b_),2/e)
                t=1+tp*.8*z;jaw=1-(.17 if tp>=0 else .05)*max(0,-z)**1.6;X=x*t*jaw;Y=y*(1+.03*z)*(1-.05*max(0,-z)**2);p=(x,y,z)
                o=.075*sum(ga(p,(q*.62,-.72,-.32),(.38,.4,.32)) for q in(-1,1))+.055*ga(p,(0,-.85,-.80),(.34,.4,.28))+.05*ga(p,(0,-1,-.46),(.40,.4,.24))+.035*sum(ga(p,(q*.45,-.95,.42),(.36,.3,.16)) for q in(-1,1))-.085*sum(ga(p,(q*ex/w,-.95,.08),(.34,.4,.24)) for q in(-1,1))
                v.append((w*X*(1+o),d*Y*(1+o*1.1),zc+h*z*(1+.3*o)))
        f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)];base=mesh('hb',v,f);s.bv=BVHTree.FromPolygons([V(p) for p in v],f)
        k,q=nose;zn=zc-h*.13;y=s.P(0,zn);I=[]
        if k=='btn':I=[((0,y-.04,zn),(.115*q,.13*q,.10*q)),((0,y+.03,zn+.16),(.055,.07,.12))]
        elif k=='big':I=[((0,y-.10*q,zn-.03),(.175*q,.20*q,.155*q)),((0,y+.02,zn+.20),(.08,.10,.18))]+[((e_*.13*q,y-.04,zn-.06),(.085*q,.11*q,.08*q)) for e_ in(-1,1)]
        elif k=='long':I=[((0,y+.04,zn+.22),.075,(0,y-.36*q,zn-.08),.095),((0,y-.36*q,zn-.09),(.11*q,.11*q,.095*q))]
        elif k=='hook':I=[((0,y+.03,zn+.26),.08,(0,y-.27*q,zn+.05),.10),((0,y-.27*q,zn+.05),.10,(0,y-.25*q,zn-.16),.055)]
        elif k=='wide':I=[((0,y-.05*q,zn),(.15*q,.14*q,.11*q)),((0,y+.02,zn+.18),(.08,.09,.16))]+[((e_*.14*q,y-.02,zn-.02),(.09*q,.10*q,.075*q)) for e_ in(-1,1)]
        elif k=='up':I=[((0,y+.03,zn+.13),.06,(0,y-.15*q,zn+.03),.085),((0,y-.17*q,zn+.05),(.095*q,.09*q,.085*q))]
        if ear:
            for q in(-1,1):I+=[((q*(w*.97+.05*ear),.07,zc-.04),(.055*ear+.02,.15*ear,.20*ear),(.12,0,q*.45)),((q*w*.93,.05,zc-.08),(.09,.10,.14))]
        I+=[((0,.04,-.22),.255 if wt<1.1 else .33,(0,.0,.20+neck),.24 if wt<1.1 else .31)]
        o=gather(hh,Sk,I,.040/FINE,3,.5,base);me=o.data;n=len(me.vertices);c=np.empty(n*3,np.float32);me.vertices.foreach_get('co',c);c=c.reshape(-1,3);C=np.tile(LN(skin),(n,1));G=lambda p,r:np.exp(-(((c-np.array(p))/np.array(r))**2).sum(1))[:,None]
        red=np.array([1.22,.62,.55]);dk=np.array([.72,.50,.46]);bl_=.42*sum(G((q*w*.62,-d*.75,zc-h*.30),(.24,.35,.18)) for q in(-1,1))+.55*G((0,y-.18,zn-.02),(.16,.22,.13))+.45*sum(G((q*(w+.06),.05,zc-.05),(.14,.22,.24)) for q in(-1,1));bl_=np.clip(bl_,0,.6);C=C*(1-bl_)+C*red*bl_
        so=np.clip(.40*sum(G((q*ex,-d,ez),(er*1.35,.5,er*1.35)) for q in(-1,1)),0,.5);C=C*(1-so)+C*dk*so
        if KW.get('frk'):
            r=random.Random(9)
            for q in(-1,1):
                for i in range(9):x_=q*(w*.40+r.uniform(-.17,.17));z_=zc-h*.24+r.uniform(-.08,.08);u=np.exp(-(((c[:,[0,2]]-np.array([x_,z_]))/.022)**2).sum(1))[:,None]*(c[:,1:2]<0);C=C*(1-.55*u)+C*dk*.8*u*.55
        setvc(me,np.concatenate([C,np.ones((n,1))],1))
        if ear:[sph((q*(w*.97+.095*ear),.045,zc-.04),(.022*ear,.085*ear,.125*ear),m('#b8624e','skin'),(.12,0,q*.45),hh,2) for q in(-1,1)]
        # ---- eyes
        s.X={};lid=KW.get('lidc') or skin;ir=KW.get('iris','#5a3a1e')
        for i,q in enumerate((-1,1)):
            y=s.P(q*ex,ez)+er*.60;P0=(q*ex,y,ez);et=min(1.12,max(.9,(EH/EW)**.5));eg=E(P0,(0,0,0),hh);s.X[f'e{i}']=eg
            A=[0,.10,.20,.262,.262,.30,.42,.52,.545,.545,.62,.8,1.05,1.35,1.7,2.1,2.6,pi];nn=40;v=[];cc=[];IR=LN(ir);
            for j,a in enumerate(A):
                for i2 in range(nn):
                    t=2*pi*i2/nn;up=sin(t);v.append((er*sin(a)*cos(t),-er*cos(a),er*et*sin(a)*sin(t)))
                    if j<=3:co=np.array([.006,.005,.008])
                    elif j<=8:
                        u=(a-.262)/(.545-.262);co=IR*(1.55-.75*up)*(1.15-.55*u)*(1+.18*sin(t*13));co=co*(1-max(0,(u-.72)/.28)*.85)
                    else:co=np.array([.90,.86,.80])*(1-.10*max(0,up))
                    cc.append((*co,.5))
            me=mesh('ey',v,[((j+1)*nn+i2,(j+1)*nn+(i2+1)%nn,j*nn+(i2+1)%nn,j*nn+i2) for j in range(len(A)-1) for i2 in range(nn)]);setvc(me,cc);ob(me,m('#fbf6ec','paint'),par=eg)
            hl=lambda a,b_,r_:sph((er*.985*sin(a)*cos(b_),-er*.985*cos(a),er*et*.985*sin(a)*sin(b_)),(er*r_,er*.05,er*r_),mat('#ffffff','emit',s=2),(0,0,0),eg,2)
            hl(.36,.95,.135);hl(.40,3.9,.06)
            for nm,up in(('u',1),('d',-1)):
                lg=E(P0,(0,0,0),hh);s.X[nm+str(i)]=lg;Ro=er*1.075;v=[];n1,n2=36,10
                for j in range(n2+1):
                    b_=pi/2*j/n2
                    for i2 in range(n1):t=2*pi*i2/n1;v.append((Ro*cos(b_)*cos(t),Ro*cos(b_)*sin(t),up*Ro*et*sin(b_)))
                f=[(j*n1+i2,j*n1+(i2+1)%n1,(j+1)*n1+(i2+1)%n1,(j+1)*n1+i2) for j in range(n2) for i2 in range(n1)];ob(mesh('ld',v,f if up>0 else [z[::-1] for z in f]),m(skin,'skin'),par=lg)
                tor((0,0,0),Ro*.99,er*.075 if up>0 else er*.055,m(skin,'skin'),par=lg,n=40,q=8)
                if up>0:
                    ar=[-pi/2+(-1.15+2.3*k_/12) for k_ in range(13)];tube([(Ro*1.03*cos(a),Ro*1.03*sin(a),-er*.05) for a in ar],[.010]+[er*.085]*11+[.010],m('#241410','hair'),lg,2,6)
                    if KW.get('lash'):[tube([(Ro*1.02*cos(a),Ro*1.02*sin(a),-er*.04),(Ro*1.24*cos(a),Ro*1.20*sin(a),er*.10),(Ro*1.42*cos(a),Ro*1.30*sin(a),er*.34)],[er*.07,er*.055,.004],m('#241410','hair'),lg,4,5) for a in[-pi/2+q*z_ for z_ in(.62,.88,1.14)]]
            zb=ez+er*et*1.36;bw=KW.get('bw',1) or 1.5;s.brow=(er,zb,bw,KW.get('browc','#4a2a16'));bg=E((q*ex,0,zb),(0,0,0),hh);s.X[f'r{i}']=bg
            H=m(KW.get('browc','#4a2a16'),'hair');L_=er*1.08;pt=[]
            for k_ in range(5):x_=-L_+2*L_*k_/4;zz=er*.20*(1-(k_/2-1)**2);pt.append((q*x_,s.P(q*ex+q*x_,min(zb+zz,zc+h*.86))-.035,zz))
            strand(pt,[er*.16*bw,er*.21*bw,er*.21*bw,er*.15*bw,.008],H,bg,4,8,.55,(0,.6,0),.14)
        # ---- mouth patch
        zm=zc-h*.50;s.mz=zm;mw=.98*w**.6*.92;gx,gz=20,14;s.mo=[]
        for j in range(gz+1):
            for i in range(gx+1):x=(i/gx-.5)*mw;z=zm+(.5-j/gz)*mw*.70;s.mo.append((round(x,4),round(s.P(x,z)-.012,4),round(z,4)))
        # ---- arms and legs : one piece, bent in the engine
        s.arm=[];s.leg=[];aw=.80+.22*wt;sx=kx*W*.93*(1 if wt<1.2 else .97)-.02
        for q in(-1,1):
            a=E((q*sx,0,1.60),(0,q*.10,0),s.b0);wr=lambda t,z:.030*sin(z*21+1.1*sin(t))*exp_(-((z+.90)/.30)**2)+.018*sin(z*13+t)*exp_(-((z+1.45)/.25)**2)
            loft(a,SL,[(.21,q*-.06,0,.02,.02),(.17,q*-.05,0,.17*aw,.18*aw),(.06,q*-.03,0,.27*aw,.27*aw),(-.14,0,0,.31*aw,.30*aw),(-.45,0,0,.275*aw,.27*aw),(-.75,0,0,.235*aw,.235*aw),(-.95,0,0,.225*aw,.23*aw),(-1.20,0,-.0,.225*aw,.225*aw),(-1.48,0,0,.205*aw,.205*aw),(-1.60,0,0,.20*aw,.20*aw)],36,2.1,wr)
            f=E((0,0,-.92),(-.22,0,0),a);tor((0,0,-.66),.195*aw,.062,m(cuff or sleeve or top),par=f,n=26,s=(1,1,1.5));s.arm.append((a,f));hs=.90+.12*wt
            J=[((0,0,-.60),.105*hs,(0,0,-.80),.125*hs),((0,-.01,-.90),(.175*hs,.095*hs,.19*hs))]
            for i,(x_,l_) in enumerate(((-.125,.20),(-.045,.245),(.040,.24),(.120,.19))):
                x_=x_*-q*hs;l_*=hs;J+=[((x_,-.02,-1.02),.058*hs,(x_*1.12,-.055,-1.02-l_*.55),.054*hs),((x_*1.12,-.055,-1.02-l_*.55),.054*hs,(x_*1.10,-.125,-1.02-l_*1.0),.047*hs)]
            J+=[((-q*.12*hs,-.03,-.83),.07*hs,(-q*.25*hs,-.10,-.96),.060*hs),((-q*.25*hs,-.10,-.96),.060*hs,(-q*.265*hs,-.17,-1.09),.050*hs)];gather(f,Gl,J,.030/FINE,3)
            l=E((q*.40*(.7+.3*wt),0,2.52),(0,0,0),g);lw=.82+.18*wt
            loft(l,L,[(.1,0,0,.30*lw,.32*lw),(-.3,0,0,.31*lw,.33*lw),(-.8,0,0,.265*lw,.28*lw),(-1.2,0,-.01,.225*lw,.235*lw),(-1.6,0,.02,.22*lw,.23*lw),(-1.95,0,.03,.19*lw,.20*lw)],32,2.1,lambda t,z:.022*sin(z*17+t)*exp_(-((z+1.25)/.35)**2))
            loft(l,Sh,[(-1.40,0,.02,.262*lw,.272*lw),(-1.44,0,.02,.285*lw,.295*lw),(-1.56,0,.02,.27*lw,.28*lw),(-1.80,0,.03,.235*lw,.25*lw),(-2.05,0,.02,.225*lw,.25*lw),(-2.25,0,-.02,.24*lw,.30*lw)],32,2.1,lambda t,z:.02*sin(z*24+t*2)*exp_(-((z+2.0)/.2)**2))
            gather(l,Sh,[((0,.05,-2.28),(.245*lw,.28*lw,.21)),((0,-.05,-2.30),(.24*lw,.22,.19),(0,-.40,-2.36),(.255*lw,.24,.135))],.045,4);loft(l,m('#2a1a12','leather'),[(-2.40,0,-.18,.265*lw,.49),(-2.46,0,-.18,.275*lw,.50),(-2.52,0,-.18,.265*lw,.49)],36,2.3);s.leg.append(l)
        s.hair=None
    def P(s,x,z,o=0.):
        r=s.bv.ray_cast(V((x,-4,z)),V((0,1,0)));return (r[0].y if r[0] else -.05)-o
    def rad(s,u):
        r=s.bv.ray_cast(V((0,.03,s.zc))+u*4,-u);return 4-r[3] if r[0] else .6
    def cap(s,c,k=1.06,z=.30,back=.06,sq=1.):
        w,d,h,e,tp=s.hd;H=s.hair=s.m(c,'hair');nu,nv=64,24;v=[]
        for j in range(nv+1):
            for i in range(nu):
                a=2*pi*i/nu;fr=max(0,-sin(a));lo=-.62+1.12*fr**.55 if fr>0 else -.62;el=lo+(pi/2-lo)*j/nv;u=V((cos(a)*cos(el),sin(a)*cos(el),sin(el)));r=s.rad(u)*(1.0+(.035+.05*(k-1)/.06)*min(1,j/3))+.012*sin(a*21);p=u*r;v.append((p.x,p.y+.03,p.z+s.zc))
        f=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(nv) for i in range(nu)];ob(mesh('cap',v,f),H,par=s.h);return H
from math import exp as exp_
def tufts(s,c,n,seed,L=(.3,.5),up=.3,fw=-.15,th=.16,zmin=.35,front=-.35):
    r=random.Random(seed);H=s.m(c,'hair');C=V((0,.05,s.zc));cr=V((.12,.30,.95)).normalized();N_=int(n*2.0)
    for i in range(N_):
        z=1-2*(i+.5)/(N_*1.45);a=i*2.39996+r.uniform(-.25,.25);q=math.sqrt(max(0,1-z*z));u=V((q*cos(a),q*sin(a),z))
        if z<-.42 or (u.y<-.30 and z<.50+.10*abs(u.x)):continue
        R0=s.rad(u);tg=(u-cr);tg=(tg-u*tg.dot(u));tg=tg.normalized() if tg.length>.12 else V((r.uniform(-1,1),-1,0)).normalized();tg=(tg+V((r.uniform(-.30,.30),r.uniform(-.25,.15),0))).normalized();l=r.uniform(*L)*1.05;k=.55+.6*up*(.6+.6*max(0,z));th_=th*r.uniform(.95,1.3)
        p=u*R0;P=[C+p*1.0-tg*.10,C+p*1.06+tg*l*.30+u*l*.10*k,C+p*1.05+tg*l*.72+u*l*.22*k,C+p*1.0+tg*l*1.12+u*l*.40*k]
        strand(P,[th_*.75,th_*1.05,th_*.80,.010],H,s.h,4,10,.55,tuple(C))
def fringe(s,c,n=7,drop=.30,sw=.12,th=.14,zt=.78):
    w,d,h,e,tp=s.hd;H=s.m(c,'hair');r=random.Random(int(w*100)+n)
    for lay in(0,1):
        for i in range(n):
            x=(-.84+1.68*(i+.5*lay)/(n-1+.5))*w;k=1-abs(x)/(w*1.1);z0=s.zc+h*(zt+.02);zz=max(s.ez+s.er*1.42,z0-drop*r.uniform(.70,1.05));xx=x+sw*(1.6+.8*r.random());xx=max(-w*.96,min(w*.96,xx));T=th*r.uniform(1.0,1.35);o=.07+.035*lay
            strand([(x*.62,-d*.35,s.zc+h*1.04+o*.6),(x*.84,s.P(x*.80,z0)-o*.9,z0+.13*h+.02),((x+xx)/2,s.P(max(-w*.9,min(w*.9,(x+xx)/2)),(z0+zz)/2+.05)-o-.03,(z0+zz)/2+.05),(xx,s.P(max(-w*.9,min(w*.9,xx)),zz)-o*.75,zz)],[T*.8,T*1.1,T*.85,.010],H,s.h,5,10,.5,(0,.05,s.zc))
def curtain(s,c,L,a0=-.30,n=22,th=.15,wave=0.,flare=1.05):
    w,d,h,e,tp=s.hd;H=s.m(c,'hair');r=random.Random(n)
    for lay in(0,1):
        for i in range(n):
            a=a0+(pi-2*a0)*(i+.5*lay)/(n-.5);k=1.07+.05*lay;x,y=cos(a)*w*k,.05+sin(a)*d*k;l=L*r.uniform(.86,1.08)*(1-.12*lay);wv=wave+.03;T=th*r.uniform(1.05,1.3)
            strand([(x*.45,y*.45+.02,s.zc+h*1.05+.03*lay),(x*.93,y,s.zc+h*.62),(x*1.05,y*1.05,s.zc+.02),(x*1.02+wv*sin(i*2),y*1.03,s.zc-l*.35),(x*flare-wv*sin(i*2+1),y*flare,s.zc-l*.72),(x*flare*.94,y*flare*.95,s.zc-l*1.02)],[T*.8,T*1.1,T*1.1,T,T*.85,.012],H,s.h,5,10,.55,(0,.05,s.zc))
exec(_f[_f.index("def curls("):_f.index("def brows(")].replace("tube(","_tb(").replace("superell(w*.80*wd,.24+.1*L,.20+.16*L,2.4,0,s.zc-h*.80-.10*L,H,s.h,24,14,-d*.72)","superell(w*.74*wd,.22+.1*L,.20+.16*L,2.2,0,s.zc-h*.86-.10*L,H,s.h,24,14,-d*.62)"))
_tb=lambda P,R_,H,par,res=8,bev=6:strand(P,[r_*1.12 for r_ in R_],H,par,5,12,.72,(0,.4,1.0),.13)
def brows(s,c,th=.07,w_=.17,x=.26,z=.36,tilt=0.):pass
def cheeks(s,c='#e8806a',r=.13,x=.44):pass
exec(_f[_f.index("def scarfy("):_f.index("def apron(")])
def apron(s,c,by=.6):
    q=s.q*.86;A=s.m(c);v=[];n=22;W=.92*s.wt;rows=[]
    for z,hw in((1.50,.42),(1.2,.46),(.9,.52),(.55,.66),(.34,.78),(0,.86),(-.4*q,.92),(-.75*q,.95),(-q,.96)):
        k=exp_(-((z-.62)/.55)**2)*s.belly
        if z>.33:rx=W*(.80+.17*max(0,min(1,(z-.3)/1.0)))*(1+.24*k)*1.035;ry=.52*(.92+.10*max(0,min(1,(z-.3)/.8)))*(1+.72*k)*1.05
        else:rx,ry=[t*1.03 for t in s.sk(z)]
        cy=-.30*(k if z>.33 else exp_(-((.30-.62)/.55)**2)*s.belly)-.03;f=max(0,min(1,(.3-z)/(q+.3)))
        for i in range(n+1):a=-pi/2+(-1+2*i/n)*hw;g=1+.035*f*sin(a*17)+.012*sin(a*7+z*4);v.append((rx*g*sg(cos(a),.92),cy+ry*g*sg(sin(a),.92),z))
    m9=9;o=ob(mesh('ap',v,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(m9-1) for i in range(n)]),A,par=s.b);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.03;so.offset=1
exec(_f[_f.index("def cape("):_d])
exec(_f[_f.index("CH=[("):_f.index("if __name__")])
def dic(s):
    D={'g':s.g,'b':s.b0,'h':s.h,'a0':s.arm[0][0],'f0':s.arm[0][1],'a1':s.arm[1][0],'f1':s.arm[1][1],'l0':s.leg[0],'l1':s.leg[1],**s.X};D['_pr']={'g':None,'b':'g','h':'b','a0':'b','f0':'a0','a1':'b','f1':'a1','l0':'g','l1':'g',**{k:'h' for k in s.X}};return D
# ---- mouths
from PIL import Image,ImageDraw,ImageFilter
def mouths(name,mw=1.,lip=None,skin='#eab48c',gap=0,**k):
    N=1200;NH=840;ink=(62,22,20,255);c0=[int(skin[i:i+2],16) for i in(1,3,5)];lp=tuple(int(lip[i:i+2],16) for i in(1,3,5)) if lip else tuple(int(c0[i]*f) for i,f in enumerate((.86,.60,.58)))
    def line(d,P,w,c):d.line(P,fill=c,width=int(w),joint='curve');[d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c) for x,y in(P[0],P[-1])]
    for ex in('flat','smile','smirk','frown','sad','grin','laugh','open','o','scream','wail','teeth'):
        im=Image.new('RGBA',(N,NH),(*lp,0));d=ImageDraw.Draw(im);cx,cy=600,400
        if ex in('flat','smile','smirk','frown','sad'):
            w=dict(flat=150,smile=235,smirk=205,frown=175,sad=165)[ex]*mw;k_=dict(flat=6,smile=78,smirk=28,frown=-52,sad=-62)[ex];P=[(cx-w+2*w*i/40,cy-k_*.4+k_*sin(pi*i/40)-(60*(i/40)**2 if ex=='smirk' else 0)) for i in range(41)];L2=[(x*.62+cx*.38,y+44) for x,y in P];sh=Image.new('RGBA',(N,NH),(*lp,0));line(ImageDraw.Draw(sh),L2,46,(*lp,150));im=Image.alpha_composite(im,sh.filter(ImageFilter.GaussianBlur(14)));d=ImageDraw.Draw(im)
            if lip:line(d,[(x*.8+cx*.2,y+12) for x,y in P],52,(*lp,255))
            line(d,P,19,ink)
            if ex in('smile','smirk'):[line(d,[(x-14*s_,y-20),(x+10*s_,y+4),(x-2*s_,y+26)],13,(*[int(q*.62) for q in c0],255)) for s_,(x,y) in(((1,P[-1]),(-1,P[0])) if ex=='smile' else ((1,P[-1]),))]
        else:
            w,h,top=dict(grin=(250,150,.10),laugh=(270,250,.10),open=(170,170,.25),o=(100,130,1),scream=(230,265,.85),wail=(240,215,.95),teeth=(245,115,.8))[ex];w*=mw;Q=[]
            cy2=cy-(60 if ex in('laugh','grin') else 40)
            for i in range(120):
                a=2*pi*i/120;y=sin(a);x=math.copysign(abs(cos(a))**(.82 if ex!='o' else 1),cos(a));Q.append((cx+w*x*(1 if y<0 or ex not in('laugh','grin') else 1-.10*y),cy2+(h*y if y>0 else h*top*y)+(-34*x*x if ex in('laugh','grin') else 30*x*x if ex in('wail',) else 0)))
            line(d,Q+[Q[0]],54 if lip else 34,(*lp,255));mk=Image.new('L',(N,NH),0);ImageDraw.Draw(mk).polygon(Q,fill=255);ly=Image.new('RGBA',(N,NH),(72,14,20,255));e=ImageDraw.Draw(ly);y0=min(y for _,y in Q);y1=max(y for _,y in Q)
            e.ellipse((cx-w*.66,y1-(y1-y0)*.42,cx+w*.66,y1+(y1-y0)*.5),fill=(214,86,92,255));e.ellipse((cx-w*.40,y1-(y1-y0)*.36,cx+w*.10,y1-(y1-y0)*.16),fill=(236,130,130,255))
            if ex!='o':
                th=(y1-y0)*(.30 if ex!='teeth' else 1.);up=[(x,y) for x,y in Q if y<cy2+4];e.polygon([(cx-w*1.2,y0-60)]+[(cx-w*1.1+2.2*w*i/20,y0+th-(18 if ex in('laugh','grin') else -14)*((i-10)/10)**2) for i in range(21)]+[(cx+w*1.2,y0-60)],fill=(252,248,240,255))
                for x in(-2,-1,0,1,2):e.line((cx+x*w*.27,y0-20,cx+x*w*.27,y0+th*1.0),fill=(226,214,204,255),width=6)
                if ex=='teeth':e.line((0,(y0+y1)/2,N,(y0+y1)/2),fill=(150,110,104,255),width=9)
                if gap:e.rectangle((cx-34,y0,cx+34,y0+th),fill=(72,14,20,255))
            sd=Image.new('L',(N,NH),0);ImageDraw.Draw(sd).line(Q+[Q[0]],fill=150,width=46);dk=Image.new('RGBA',(N,NH),(50,6,12,255));ly=Image.composite(dk,ly,sd.filter(ImageFilter.GaussianBlur(20)));im.paste(ly,(0,0),mk);d=ImageDraw.Draw(im);line(d,Q+[Q[0]],12,ink)
        im.resize((512,358),Image.LANCZOS).save(f'/home/claude/fast/M_{name}_{ex}.png')
SKN={}
if __name__=='__main__':
    import time
    for n,f,kw in CH:
        if _A and n not in _A:continue
        t0=time.time();FINE=1.0 if n[0]=='f' and n[1:].isdigit() else 1.2;reset();KW=dict(kw);KW.pop('lidc',None);r=f();hd=r.hd;exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v8']=1;js['mo']=r.mo;js['er']=r.er;js['bw']=r.brow[2];json.dump(js,open(f'{OUT}/{n}.json','w'));mouths(n,kw.get('mw',1.),kw.get('lip'),r.skin,kw.get('gap',0));print(n,round(time.time()-t0,1),flush=True)
