# acting : real human captures + hand targets + looks -> keys on the bones. Lip sync from the recorded voices.
import numpy as np,json,math,bpy
from blox import RJ,NZ,HC,ELZ,WRZ,SHZ,LZ,KZ,AZ
from face import VIS,PH
import os;CD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'clips')+'/';IDX=json.load(open(CD+'idx.json'));CL={}
O=dict(p=(0,3),qh=(3,4),qc=(7,4),qd=(11,4),a0=(15,3),a1=(18,3),e0=(21,3),e1=(24,3),l0=(27,3),l1=(30,3),k0=(33,3),k1=(36,3),t0=(39,3),t1=(42,3));U=2.2
nz=lambda v:v/(np.linalg.norm(v)+1e-9);s3=lambda x:(lambda k:k*k*(3-2*k))(min(1,max(0,x)))
def qm(q):x,y,z,w=q/np.linalg.norm(q);return np.array([[1-2*(y*y+z*z),2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),1-2*(x*x+z*z),2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),1-2*(x*x+y*y)]])
def mq(m):# matrix -> wxyz
    t=np.trace(m)
    if t>0:s=math.sqrt(t+1)*2;return np.array([s/4,(m[2,1]-m[1,2])/s,(m[0,2]-m[2,0])/s,(m[1,0]-m[0,1])/s])
    a=int(np.argmax(np.diag(m)));b,c=(a+1)%3,(a+2)%3;s=math.sqrt(max(1e-9,1+m[a,a]-m[b,b]-m[c,c]))*2;v=np.zeros(4);v[1+a]=s/4;v[1+b]=(m[b,a]+m[a,b])/s;v[1+c]=(m[c,a]+m[a,c])/s;v[0]=(m[c,b]-m[b,c])/s;return v
def rq(q):w,x,y,z=q;return qm(np.array([x,y,z,w]))
def sl(A,B,k):# blend two rotations
    a,b=mq(A),mq(B);b=-b if a@b<0 else b;return rq(nz(a+(b-a)*k))
def Rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def Rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1.,0,0],[0,c,-s],[0,s,c]])
def Ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1.,0],[-s,0,c]])
def raw(n,t,mir=0):
    if n not in CL:CL[n]=np.fromfile(CD+n+'.f32',np.float32).reshape(IDX[n][0],-1).astype(float)
    d=CL[n];x=min(max(t*IDX[n][1],0),len(d)-1.001);i=int(x);f=x-i;r={}
    for k,(a,c) in O.items():
        A,B=d[i,a:a+c],d[i+1,a:a+c]
        if c==4 and A@B<0:B=-B
        r[k]=A+(B-A)*f
    if mir:
        v=lambda a:a*np.array((-1,1,1));q=lambda a:a*np.array((1,-1,-1,1));r=dict(p=v(r['p']),qh=q(r['qh']),qc=q(r['qc']),qd=q(r['qd']),a0=v(r['a1']),a1=v(r['a0']),e0=v(r['e1']),e1=v(r['e0']),l0=v(r['l1']),l1=v(r['l0']),k0=v(r['k1']),k1=v(r['k0']),t0=v(r['t1']),t1=v(r['t0']))
    return {k:(qm(v) if len(v)==4 else v) for k,v in r.items()}
yawof=lambda R:math.atan2(-R[0,1],R[1,1])
class Clip:
    """segments [(clip,from,seconds,speed,mirror)] ; at xy, yaw (0 looks to -y), go scale of travel, path(t)->x,y,yaw,z"""
    def __init__(s,segs,at=(0,0),yaw=0,go=1.,path=None,xf=.3,z=0.):
        s.S=[];T=0;s.path=path;s.xf=xf;s.go=go;s.z=z;P=np.array([at[0],at[1],0.]);Y=yaw
        for g in segs:
            n,a,d=g[:3];v=g[3] if len(g)>3 else 1.;m=g[4] if len(g)>4 else 0;f=raw(n,a,m);w=Y-yawof(f['qh']);e=raw(n,a+d*v,m);s.S.append(dict(n=n,a=a,v=v,m=m,T=T,w=w,p0=f['p'],P=P.copy()));dp=Rz(w)@(e['p']-f['p'])*U*go;P=P+dp*np.array((1,1,0));Y=yawof(e['qh'])+w;T+=d
    def one(s,c,t):
        r=raw(c['n'],c['a']+(t-c['T'])*c['v'],c['m']);R=Rz(c['w']);h=r['p'][2];p=c['P']+(R@(r['p']-c['p0']))*U*s.go;o={k:R@v for k,v in r.items() if k!='p'};o['p']=np.array((p[0],p[1],h*U+.30));return o
    def __call__(s,t):
        i=max([k for k,c in enumerate(s.S) if c['T']<=t+1e-6] or [0]);f=s.one(s.S[i],t)
        if i and (t-s.S[i]['T'])<s.xf:
            g=s.one(s.S[i-1],t);k=s3((t-s.S[i]['T'])/s.xf);f={q:(sl(g[q],f[q],k) if f[q].ndim==2 else g[q]+(f[q]-g[q])*k) for q in f}
        if s.path:
            x=s.path(t);R=Rz(x[2]-yawof(f['qh'])*x[4] if len(x)>4 else x[2]);z=f['p'][2];f={k:(R@v) for k,v in f.items()};f['p']=np.array((x[0],x[1],z+(x[3] if len(x)>3 else 0)));f['gz']=x[3] if len(x)>3 else 0
        else:f['p'][2]+=s.z;f['gz']=s.z
        return f
def frame_dir(d,x):# local -z along d, local x close to x
    z=-nz(d);y=nz(np.cross(z,x));return np.stack([np.cross(y,z),y,z],1)
def pose(b,f,look=None,lw=.8,L=None,R=None,lean=(0,0),dz=0.,nod=0.,tilt=0.,upr=0.,shrug=0.,ho=None,skirt=.20):
    """b Blox, f capture frame. look world point, L/R dict(w=point,k=weight,rot=hand rotation)"""
    J=b.RJ;Q=1/b.tall;P=f['p']*1.;g0=f.get('gz',0.);M={};c=np.array;Rh,Rc,Rd=f['qh'],f['qc'],f['qd']
    if upr:Y=Rz(yawof(Rh));Rh=sl(Rh,Y,upr);Rc=sl(Rc,Y,upr)
    if lean!=(0,0):y=yawof(Rh);E=Rz(y)@Rx(lean[0])@Ry(lean[1])@Rz(-y);Rc=E@Rc;Rd=E@Rd
    G=lambda v:c((v[0]*Q,v[1]*Q,v[2]*Q))  # world -> armature units
    p=c((P[0]*Q,P[1]*Q,(P[2]-g0)+g0*Q+dz))
    hp=p;ch=hp+sl(Rh,Rc,.5)@c((0,0,.8));nk=ch+Rc@c((0,0,NZ-3.3))
    if look is not None:
        d=nz(G(look)-(nk+c((0,0,.75))));d2=nz(d);y=c((0,0,1.));F=-d2;X=nz(np.cross(F,y));Rl=np.stack([X,F,np.cross(X,F)],1);ca=(-Rc[:,1])@d2;k=lw*s3((ca+.45)/.6);Rd=sl(Rd,Rl,k)
    if nod or tilt:Rd=Rd@Rx(-nod)@Ry(tilt)
    M['hip']=(Rh,hp);M['chest']=(Rc,ch);M['head']=(Rd,nk)
    low=[]
    for q in(0,1):
        S=hp+Rh@(J[f'th{q}']-J['hip']);u=f[f'k{q}'];a=f[f'l{q}'];d1=nz(u);d2=nz(a-u)
        if b.coat>=1 and skirt<5:# legs stay inside a long coat
            dn=-Rh[:,2]
            def lim(d,m):
                a_=math.acos(max(-1,min(1,float(d@dn))));
                if a_<=m:return d
                p_=nz(d-dn*(d@dn));a_=m+.10*math.tanh((a_-m)/.35);return dn*math.cos(a_)+p_*math.sin(a_)
            d1=lim(d1,skirt);d2=lim(d2,skirt+.22)
        K=S+d1*(LZ-KZ);A=K+d2*(KZ-AZ);h=np.cross(d1,d2);bk=s3((np.linalg.norm(h)-.12)/.35);X=nz(Rh[:,0]+(nz(h)-Rh[:,0])*bk*.8) if bk>0 else Rh[:,0]
        M[f'th{q}']=(frame_dir(d1,X),S);Rs=frame_dir(d2,X);M[f'sh{q}']=(Rs,K);T=nz(f[f't{q}']+c((0,0,.0)));T=nz(T*c((1,1,.75)));yy=-T;xx=nz(np.cross(yy,c((0,0,1.))));Rf=np.stack([xx,yy,np.cross(xx,yy)],1);M[f'ft{q}']=(Rf,A);low+=[(A+Rf@c((0,.35,-AZ)))[2],(A+Rf@c((0,-.75,-AZ)))[2]]
    G0=g0*Q;lo=min(low)-G0-dz;sh=-lo if lo<.45 else -.45
    if f.get('free'):sh=max(0,-lo)
    for q in(0,1):
        e=(-1,1)[q];S=ch+Rc@(J[f'ua{q}']-J['chest']+c((0,0,shrug*.12)));l1=SHZ-ELZ;l2=ELZ-WRZ;u=f[f'e{q}'];a=f[f'a{q}'];d1=nz(nz(u)+Rc[:,0]*e*.10);d2=nz(nz(a-u)+Rc[:,0]*e*.05);E=S+d1*l1;H=E+d2*l2;t=(R,L)[q];hr=None
        if not t:# the arm stays outside the clothes
            z=Rc.T@(H-ch);bw,bd=.93*b.wt+.30,.50+.16*b.belly+.36+(.18 if z[2]<-.55 else 0);
            if abs(z[0])<bw and abs(z[1])<bd and z[2]<1.1:
                if z[1]<.05 and bd-abs(z[1])<bw-abs(z[0])+.25:z[1]=-bd
                else:z[0]=e*bw
                t=dict(c=tuple(z),k=1.)
        if t:
            w=G(t['w'])-c((0,0,sh)) if 'w' in t else nk+Rd@c(t['h']) if 'h' in t else ch+Rc@c(t['c']);k=t.get('k',1.);v=w-S;D=np.linalg.norm(v);D=min(D,l1+l2-.02);v=nz(v);pol=nz(Rc@c(t.get('pole',(e*.7,.5,-1.))));pol=nz(pol-v*(pol@v));A=(l1*l1-l2*l2+D*D)/(2*D);hh=math.sqrt(max(0,l1*l1-A*A));E2=S+v*A+pol*hh;H2=S+v*D
            d1=nz(d1+(nz(E2-S)-d1)*k);E=S+d1*l1;d2=nz(d2+(nz(H2-E)-d2)*k);H=E+d2*l2;hr=t.get('rot')
        if ho is not None and np.abs(ho[q]).max()>1e-4:# pushed away by the collision solver
            v=H+ho[q]-S;D=min(max(np.linalg.norm(v),.35),l1+l2-.02);v=nz(v);pol=E-S;pol=pol-v*(pol@v);pol=nz(pol) if np.linalg.norm(pol)>.02 else nz(np.cross(v,Rc[:,0])+1e-3);A=(l1*l1-l2*l2+D*D)/(2*D);hh=math.sqrt(max(0,l1*l1-A*A));E=S+v*A+pol*hh;H=S+v*D;d1=nz(E-S);d2=nz(H-E)
        h=np.cross(d1,d2);bk=s3((np.linalg.norm(h)-.10)/.35);X=nz(Rc[:,0]+(-nz(h)-Rc[:,0])*bk) if bk>0 else Rc[:,0];M[f'ua{q}']=(frame_dir(d1,X),S);Rf=frame_dir(d2,X);M[f'fa{q}']=(Rf,E);M[f'ha{q}']=(Rf@hr if hr is not None else Rf,H)
        if t and t.get('hd') is not None:M[f'ha{q}']=(sl(Rf,frame_dir(nz(c(t['hd'])),X),t.get('hk',1.)),H)
    for k,(r,x) in M.items():M[k]=(r,x+c((0,0,sh)))
    return M
class Actor:
    def __init__(s,b,fn,face,N,fps=30,f0=0):
        """fn(t)->(frame,kwargs) ; face(t)->dict"""
        s.b=b;s.face=face;s.fps=fps;K=list(b.RJ);n=len(K);loc=np.zeros((N,n,3));rot=np.zeros((N,n,4));tl=None;s.head=[]
        for i in range(N):
            t=(i+f0)/fps;f,k=fn(t);M=pose(b,f,**k);Rc,pc=M['chest'];root=pc+Rc@(b.RJ['tail']-b.RJ['chest'])
            if tl is not None and np.linalg.norm(root-lr)>.55:tl=None
            lr=root
            if tl is None:p1=root+Rc@np.array((0,-.08,-.95));p2=p1+np.array((0,0,-.85));o1,o2=p1.copy(),p2.copy();tl=1
            for _ in range(2):# scarf tail : small pendulum with wind
                W=np.array((.010*math.sin(t*3.1)+.012,.004*math.sin(t*2.3),0));v1,v2=(p1-o1)*.90,(p2-o2)*.90;o1,o2=p1.copy(),p2.copy();p1=p1+v1+W*.35+np.array((0,0,-.010));p2=p2+v2+W*.8+np.array((0,0,-.010))
                p1=root+nz(p1-root)*.95;fr=Rc.T@(p1-pc);
                if fr[1]>-.60:fr[1]=-.60;p1=pc+Rc@fr
                p2=p1+nz(p2-p1)*.85;fr=Rc.T@(p2-pc)
                if fr[1]>-.62:fr[1]=-.62;p2=pc+Rc@fr
            M['tail']=(frame_dir(p1-root,Rc[:,0]),root);M['tail2']=(frame_dir(p2-p1,Rc[:,0]),p1);M.setdefault('prop',(Rc,pc+Rc@(b.RJ['prop']-b.RJ['chest'])));s.head.append(M['head'][1]*b.tall)
            for j,q in enumerate(K):
                R_,x=M[q];w=mq(R_)
                if i and w@rot[i-1,j]<0:w=-w
                loc[i,j]=x-b.RJ[q];rot[i,j]=w
        a=b.a;ac=bpy.data.actions.new('act_'+b.name);a.animation_data_create();a.animation_data.action=ac;fr=np.arange(N)+f0
        for j,q in enumerate(K):
            for pth,D,m in(('location',loc,3),('rotation_quaternion',rot,4)):
                for c in range(m):
                    fc=ac.fcurve_ensure_for_datablock(a,f'pose.bones["{q}"].{pth}',index=c);fc.keyframe_points.add(N);co=np.empty(2*N,np.float32);co[::2]=fr;co[1::2]=D[:,j,c];fc.keyframe_points.foreach_set('co',co);fc.keyframe_points.foreach_set('interpolation',np.ones(N,np.int32));fc.update()
# ------------ voices
from pocketsphinx import Decoder
_D=None
def phones(w):
    global _D
    if _D is None:_D=Decoder(lm=None,loglevel='FATAL')
    import re;x=re.sub(r"[^a-z']",'',w.lower());p=_D.lookup_word(x);return p.split() if p else ['AH']
def lips(words,off=0.):
    """words [{text,start,end}] -> keys (time, viseme)"""
    K=[];last=-9
    for w in words:
        p=phones(w['text']);a,b=w['start']+off,w['end']+off
        if a-last>.12:K+=[(max(last+.05,a-.20 if last<0 else last+.08),'sil'),(a-.07,'sil')]
        wt=[1.7 if VIS[PH[x]][0]>.3 else 1. for x in p];T=a;tot=sum(wt)
        for x,q in zip(p,wt):d=(b-a)*q/tot;K.append((T+d*.38,PH[x]));T+=d
        last=b
    K.append((last+.10,'sil'));return K
def mouth(K,t,amp=1.):
    if not K or t<=K[0][0]:return dict(jaw=0,wd=1,ro=0)
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=t<=b:k=s3((t-a)/max(1e-3,b-a));A,B=VIS[x],VIS[y];return dict(jaw=(A[0]+(B[0]-A[0])*k)*amp,wd=A[1]+(B[1]-A[1])*k,ro=A[2]+(B[2]-A[2])*k)
    return dict(jaw=0,wd=1,ro=0)
def keys(K,t):
    """K [(time,dict)] smooth blend of face settings"""
    from face import D
    k0=K[0]
    for a,b in zip(K,K[1:]):
        if t<b[0]:
            k=s3((t-a[0])/(b[0]-a[0]));A={**D,**a[1]};B={**D,**b[1]};return {q:A[q]+(B[q]-A[q])*k for q in A}
    return {**D,**K[-1][1]}
def blink(t,seed=0):
    import random;r=random.Random(seed);x=r.uniform(.3,1.6)
    while x<t+.3:
        d=t-x
        if 0<=d<.16:return 1-math.sin(math.pi*d/.16)
        x+=r.uniform(1.3,3.4)
    return 1.
