# square people, drawn faces : sculpted heads, real eyes with eyelids, tapered bodies, one piece sleeves that bend, strands of hair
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
        s.b0=E((0,0,2.45),(0,0,0),g);b=s.b=E((0,0,0),(0,0,0),s.b0);W=.92*wt;B=belly;D=.52;kx=1.
        TW=.86*wt;TD=.50+.20*B;s.cy=cy=-.12*B
        loft(b,T,[(-.02,0,cy,TW*.80,TD*.86),(.02,0,cy,TW*.90,TD*.97),(.12,0,cy,TW*.93,TD),(.55,0,cy,TW*.95,TD),(1.2,0,cy*.8,TW*.99,TD*.98),(1.72,0,cy*.6,TW*1.02,TD*.95),(1.86,0,cy*.6,TW*.98,TD*.91),(1.93,0,cy*.6,TW*.86,TD*.78)],72,7.)
        k0=1;RX=TW*.945;RY=TD
        if belt:loft(b,m(belt,'leather'),[(.16,0,cy,RX*1.01,RY*1.02),(.18,0,cy,RX*1.05,RY*1.08),(.42,0,cy,RX*1.05,RY*1.08),(.44,0,cy,RX*1.01,RY*1.02)],72,7.);box((0,cy-RY*1.09,.30),(.40,.10,.34),m('#d8a03c','gold'),.04,par=b);box((0,cy-RY*1.14,.30),(.20,.06,.15),m(belt,'leather'),.02,par=b)
        if skirt is not None:
            q=skirt;s.q=q;fl=.07+.07*min(q,2);s.sk=lambda z:(RX*(1.02+fl*((.2-z)/(.2+q))),RY*(1.04+fl*1.6*((.2-z)/(.2+q))))
            rg=[(z,0,cy,*s.sk(z)) for z in[.2-(.2+q)*i_/4 for i_ in range(5)]];x,y=rg[-1][3:];loft(b,T,rg+[(-q-.03,0,cy,x*.97,y*.95),(-q-.03,0,cy,x*.80,y*.75)],72,7.,None,False)
            if trim:loft(b,m(trim),[(z,0,cy,s.sk(z)[0]*1.02,s.sk(z)[1]*1.025) for z in(-q+.24,-q+.12,-q-.05)],72,7.,None,False)
        if trim:box((0,cy*.6,1.90),(TW*1.15,TD*1.5,.16),m(trim),.06,par=b)
        hh=s.h=E((0,0,1.96),(0,0,0),s.b0)
        w=max(.60,min(.80,w));d=.60+.10*(d-.62);h=max(.60,min(.76,h));s.hd=(w,d,h,6.,0.);s.zc=zc=.10+h+neck*.9;rr=.19
        bm=rb(2*w,2*d,2*h,rr,7).copy();o=ob(bm,Sk,(0,0,zc),par=hh);me=o.data;s.bv=BVHTree.FromPolygons([V(v.co)+V((0,0,zc)) for v in me.vertices],[tuple(p.vertices) for p in me.polygons])
        box((0,.02,.02+neck*.45),(.62,.58,.30+neck*.9),Sk,.10,par=hh)
        s.X={};s.er=.2;s.ez=zc+.02;s.brow=(.2,0,1,'');S=1.16*min(w/.67,1.08);gx=gy=20;s.mo=[]
        for j_ in range(gy+1):
            for i_ in range(gx+1):x=(i_/gx-.5)*S;z=zc+(.5-j_/gy)*S*.98;s.mo.append((round(x,4),round(s.P(max(-w+.08,min(w-.08,x)),max(zc-h+.06,min(zc+h-.06,z)))-.008,4),round(z,4)))
        # ---- arms and legs : one piece, bent in the engine
        s.arm=[];s.leg=[];aw=.92+.10*wt;hs=.94+.08*wt;bx=lambda z,k,kk=1.:(z,0,0,.30*aw*k,.33*aw*k*kk)
        for q in(-1,1):
            a=E((q*(TW*1.0+.30*aw),0,1.66),(0,q*.10,0),s.b0)
            loft(a,SL,[bx(.22,.70),bx(.20,.90),bx(.10,1.),bx(-.3,1.),bx(-.7,.97),bx(-.92,.95),bx(-1.2,.95),bx(-1.52,.97),bx(-1.58,.90),bx(-1.58,.7)],40,7.)
            f=E((0,0,-.92),(-.22,0,0),a);c_=m(cuff or trim or sleeve or top);loft(f,c_,[bx(-.44,1.0),bx(-.46,1.09),bx(-.70,1.09),bx(-.72,1.0)],40,7.);s.arm.append((a,f));box((0,-.01,-.94),(.48*hs,.52*hs,.50*hs),Gl,.15,par=f,seg=6);box((-q*.24*hs,-.18,-.86),(.17,.24,.32),Gl,.07,(.35,-q*.25,0),f,5)
            l=E((q*.43*wt,0,2.52),(0,0,0),g);lw=min(1.05,.80+.2*wt);bl2=lambda z,k:(z,0,0,.36*lw*k,.39*lw*k)
            loft(l,L,[bl2(.08,.9),bl2(-.1,1.),bl2(-.6,1.),bl2(-1.0,.98),bl2(-1.22,.97),bl2(-1.45,.97),bl2(-1.8,.95)],40,7.)
            loft(l,Sh,[bl2(-1.44,1.0),bl2(-1.46,1.08),bl2(-1.62,1.08),bl2(-1.64,1.02),bl2(-2.0,1.02),bl2(-2.2,1.03)],40,7.);box((0,-.16,-2.20),(.80*lw,1.18,.46),Sh,.17,par=l,seg=6);box((0,-.16,-2.44),(.86*lw,1.26,.17),m('#2a1a12','leather'),.06,par=l,seg=3);s.leg.append(l)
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
def apron(s,c,by=.6):
    A=s.m(c);W=.86*s.wt;TD=.50+.20*s.belly;q=s.q*.90;y=s.cy-TD
    box((0,s.cy*.8-TD*1.0-.02,1.05),(W*1.25,.09,1.15),A,.04,par=s.b);n=10;v=[];rows=[(.42,.80),(.1,.84),(-.5*q,.90),(-q,.96)]
    for z,k in rows:
        for i in range(n+1):u=-1+2*i/n;v.append((u*W*k,s.cy-(s.sk(z)[1] if z<.2 else TD*1.08)-.05-.018*sin(u*14)*(z<0),z))
    o=ob(mesh('ap',v,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(3) for i in range(n)]),A,par=s.b);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.05;so.offset=1
    [box((e*W*.52,s.cy*.7-.05,1.90),(.14,TD*1.9,.10),A,.03,par=s.b) for e in(-1,1)]
def scarfy(s,c):S=s.m(c);loft(s.b,S,[(1.80,0,-.02,.62,.52),(1.84,0,-.02,.74,.62),(1.98,0,-.02,.76,.64),(2.12,0,-.02,.70,.58),(2.14,0,-.02,.58,.48)],60,5.);box((.34,-.66-.20*s.belly,1.42),(.34,.13,.80),S,.05,(.08,.06,0),s.b)
def cape(s,c,trim=None,L=2.6):
    H=s.m(c);v=[];n=16;W=.86*s.wt*1.02
    for j in range(8):
        z=1.86-j*L/7;k=1+.05*j
        for i in range(n+1):u=-1+2*i/n;v.append((u*W*k*1.18,.55+.07*j-.10*abs(u)**4+.05*sin(i*1.7)*j/7,z))
    o=ob(mesh('cp',v,[(j*(n+1)+i,(j+1)*(n+1)+i,(j+1)*(n+1)+i+1,j*(n+1)+i+1) for j in range(7) for i in range(n)]),H,par=s.b);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.08;so.offset=0
    if trim:loft(s.b,s.m(trim),[(1.70,0,0,W*1.16,.66),(1.74,0,0,W*1.24,.72),(1.96,0,0,W*1.18,.70),(2.0,0,0,W*1.0,.60)],72,6.)
_cst=_f[_f.index("Z=lambda s,k"):_d]
exec(_cst)
exec(_f[_f.index("CH=[("):_f.index("if __name__")])
def dic(s):
    D={'g':s.g,'b':s.b0,'h':s.h,'a0':s.arm[0][0],'f0':s.arm[0][1],'a1':s.arm[1][0],'f1':s.arm[1][1],'l0':s.leg[0],'l1':s.leg[1],**s.X};D['_pr']={'g':None,'b':'g','h':'b','a0':'b','f0':'a0','a1':'b','f1':'a1','l0':'g','l1':'g',**{k:'h' for k in s.X}};return D
# ---- drawn faces
from PIL import Image,ImageDraw,ImageFilter
_fc=_f[_f.index("EX=dict("):_f.index("CH=[(")];_fc=_fc.replace("ink=(44,24,20,255)","ink=(20,12,12,255)")
_fc=_fc.replace("ln(pts[4:27],.7,(90,55,45,200))","ln(pts,2.6) if L>=.95 else ln([p for p in pts[45:]+pts[:45] if p[1]>max(yi,yo)-.2 or p[1]>yl+.2],2.6)")
_fc=_fc.replace("im.resize((700,700),Image.LANCZOS).save(path)","im.resize((720,720),Image.LANCZOS).save(path)")
_fc=_fc.replace('Y=74','Y=79').replace(',3.0*bw,h2(browc))',',3.7*bw,h2(browc,.62))').replace('ln(P,1.9)','ln(P,2.5)');_fc=_fc.replace('for i in range(21)],2.3)','for i in range(21)],3.3)').replace('ln([(X-s*ew*.96,yi+(yo-yi)*.02),(X+s*ew*.96,yo-(yo-yi)*.02)],2.0)','ln([(X-s*ew*1.04,yi),(X+s*ew*1.04,yo)],3.0)');exec(_fc)
EX['calmL']=dict(look=(-.6,0));EX['calmR']=dict(look=(.6,0));EX['smileL']=dict(look=(-.6,0),m='smile');EX['smileR']=dict(look=(.6,0),m='smile')
if __name__=='__main__':
    import time
    for n,f,kw in CH:
        if _A and n not in _A:continue
        t0=time.time();reset();KW=dict(kw);r=f();hd=r.hd;FO=__import__('os').environ.get('FO');FO or exp_hero(dic(r),n);js=json.load(open(f'{OUT}/{n}.json'));js['hd']=list(hd)+[r.zc];js['v10']=1;js['mo']=r.mo;json.dump(js,open(f'{OUT}/{n}.json','w'))
        k=dict(kw);k['bw']=1.25*(k.get('bw') or 1.15);k['ew']=k.get('ew',8)*.5+7.0;k['eh']=k.get('eh',8)*.55+7.4;k['dx']=k.get('dx',18.5)*.35+15.0;k['ey']=47.5;k['frk']=k.get('frk',0);k['wr']=min(1,k.get('wr',0));k['lidc']=''.join(['#']+['%02x'%int(int(r.skin[i:i+2],16)*q) for i,q in((1,.90),(3,.82),(5,.78))]);k['by']=1.0;k['rnd']=1.
        main=not(n[0]=='f' and n[1:].isdigit())
        for e in(EX if main else ['calm','smile','happy','wide','scream','laugh','open','stare','blink']):
            face7(f'{OUT}/S_{n}_{e}.png',e,**k)
            if e in('calm','smile','laugh','scream','wide','stare'):Image.open(f'{OUT}/S_{n}_{e}.png').resize((192,192),Image.LANCZOS).save(f'{OUT}/T_{n}_{e}.png')
        print(n,round(time.time()-t0,1),flush=True)
