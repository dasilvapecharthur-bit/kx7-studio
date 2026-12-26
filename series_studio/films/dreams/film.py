# Nobody Dreams . python3 film.py peek WIDTH SPP name:u,name:u out.jpg COLS | check STEP | anim DIR W H SPP STEP MB a-b | list
import sys,time,os,hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
_a=sys.argv[1:];sys.argv=sys.argv[:1]
from cast2 import *
from act import *
import collide,tl
from town import CL,R as _R0
FPS=30;TOT=tl.TOT;NF=int(round(TOT*FPS));SH=[]
E_=lambda a,b,t:s3((t-a)/(b-a));mx=lambda p,q,k:tuple(a+(b-a)*k for a,b in zip(p,q));bump=lambda t,a,d:math.sin(math.pi*min(1,max(0,(t-a)/d)))
ez=lambda x:x*x*(3-2*x);eo=lambda x:1-(1-x)**2.2
def shot(name,t,sets,light,cam,act,**k):SH.append(dict(name=name,t=max(0,t-.05),sets=sets,light=light,cam=cam,act=act,**k))
ORG=dict(street=(0,0,0),sea=(400,0,0),bed=(800,0,0),kit=(1200,0,0))
def cam(p0,p1,q0,q1,l0=30,l1=None,fo=None,ap=.34,e=ez,sh=.0,off=.55):
    """fo : point in focus (or function of v)"""
    def f(u,v):
        k=e(min(1,max(0,v)));p=np.array(mx(p0,p1,k),float);q=np.array(mx(q0,q1,k),float);z=fo(v) if callable(fo) else fo if fo else tuple(q)
        if sh:p=p+sh*np.array((math.sin(u*9.1)*.6+math.sin(u*17)*.4,0,math.sin(u*11.3+1)*.6+math.sin(u*23)*.3));q=q+sh*np.array((math.sin(u*8.3+2),0,math.sin(u*12.7)))*.8
        return p,q,l0+((l1 or l0)-l0)*k,float(np.linalg.norm(np.array(z)-p))-off,ap
    f.sub=lambda v:np.array(fo(v) if callable(fo) else fo if fo else mx(q0,q1,v),float);return f
def tk(names,fh0,fh1,az0=0,az1=None,el=0,L=36,up=0.,side=0.,follow=1.,ap=.34,e=ez,sh=0.,foc=None,el1=None):
    '''frames the real heads : fh = height of the picture in metres at the subject, az = side of the camera in degrees (0 : from -y)'''
    names=(names,) if isinstance(names,str) else names;az1=az0 if az1 is None else az1;el1=el if el1 is None else el1
    class Tk:
        path=None
        def bind(s,F,S):
            org=F.org;P=np.mean([[h['head'][1]+h['head'][0]@np.array((0,0,.62))*F.C[n].tall-org for h in F.hand[n]] for n in names],0);N=len(P);w=5;g=np.pad(P,((w,w),(0,0)),'edge');s.path=np.array([g[i:i+2*w+1].mean(0) for i in range(N)]);s.path=s.path.mean(0)*(1-follow)+s.path*follow;s.P=P
            n=names[0] if isinstance(foc,str) or foc is None else foc[0];q=foc if isinstance(foc,str) else 'head' if foc is None else foc[1];s.fp=np.array([h[q][1]+h[q][0]@(np.array((0,-.95,.62)) if q=='head' else np.array((0,-.5,-.35)))*F.C[n].tall-org for h in F.hand[n]])
        def __call__(s,u,v):
            if s.path is None:return np.array((0,-9.,4)),np.array((0,0,4.)),L,8.,ap
            i=u*30;j=int(max(0,min(len(s.path)-1,i)));j2=min(len(s.path)-1,j+1);t=s.path[j]+(s.path[j2]-s.path[j])*(i-j if 0<=i-j<1 else 0);fpt=s.fp[j]+(s.fp[j2]-s.fp[j])*(i-j if 0<=i-j<1 else 0)
            k=e(min(1,max(0,v)));fh=fh0+(fh1-fh0)*k;a=math.radians(az0+(az1-az0)*k);E=math.radians(el+(el1-el)*k);D=fh*L/36;d=np.array((math.sin(a)*math.cos(E),-math.cos(a)*math.cos(E),math.sin(E)));rt=np.array((math.cos(a),math.sin(a),0))
            q=t+np.array((0,0,up*fh))+rt*side*fh;p=q+d*D
            if sh:p=p+sh*np.array((math.sin(u*9.1)*.6+math.sin(u*17)*.4,0,math.sin(u*11.3+1)*.6+math.sin(u*23)*.3))
            return p,q,L,float((fpt-p)@((q-p)/np.linalg.norm(q-p))),ap
        def sub(s,v):return np.array((0,0,4.)) if s.path is None else s.P[len(s.P)//2]
    return Tk()
yw=lambda dx,dy:math.atan2(dx,-dy)
def st(x,y,yaw,clip,a,v=1.,go=.25,z=0.):return Clip([(clip,a,30,v)],go=0,path=lambda u:(x+.05*math.sin(u*1.7+x),y,yaw+.05*math.sin(u*2.1+y),z,1.))
def mv(P,clip,a,v=1.,yaw=None,z=None):
    """P [(u,x,y)] walk along, looks where it goes"""
    U=[p[0] for p in P];X=[p[1] for p in P];Y=[p[2] for p in P]
    def path(u):
        x,y=np.interp(u,U,X),np.interp(u,U,Y);x2,y2=np.interp(u+.12,U,X),np.interp(u+.12,U,Y);x1,y1=np.interp(u-.12,U,X),np.interp(u-.12,U,Y)
        if yaw is not None:w=yaw(u) if callable(yaw) else yaw
        else:
            if abs(x2-x1)+abs(y2-y1)<1e-3:x1,y1,x2,y2=X[-2],Y[-2],X[-1],Y[-1]
            w=yw(x2-x1,y2-y1)
        return (x,y,w,(z(u) if callable(z) else z or 0.),1.)
    return Clip([(clip,a,30,v)],go=0,path=path)
def lie(x,y,z,yaw=0.,clip='79_54',a=.3,v=.3,roll=0.):
    c=Clip([(clip,a,30,v)],go=0);R=Rz(yaw)@Rx(-pi/2)@Rz(roll)
    def f(u):q=c(u);q={k:(R@w if k!='p' else np.array((x,y,z))) for k,w in q.items() if k!='gz'};q['free']=1;q['gz']=0.;return q
    return f
def K(**kw):return lambda u:{k:(v(u) if callable(v) else v) for k,v in kw.items()}
H=lambda p,k=.95,pole=None,**o:dict(c=p,k=k,**({'pole':pole} if pole else {}),**o)
def fa(seed=0,say=None,amp=.95,**kw):
    """face over the shot : numbers, functions of u, or say=(key of the voice line)"""
    W=[dict(text=w[2],start=w[3],end=w[4]) for w in tl.O if say and w[1] in say];KK=lips(W) if W else None
    def f(u,t):
        d={k:(v(u) if callable(v) else v) for k,v in kw.items()};b=blink(t,seed);d['op']=d.get('op',1.)*(b if d.get('op',1.)>.1 else 1)
        if KK:
            m=mouth(KK,t,amp);d['jaw']=max(d.get('jaw',0),m['jaw']);d['ro']=m['ro'];d['wd']=m['wd']*(1+.1*max(0,d.get('sm',0)))
        return d
    return f
T=tl.at;Q=lambda k,w:T(k,[x[2].strip('.,!?').lower() for x in tl.O if x[1]==k].index(w))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'shots.py')).read())
SH.sort(key=lambda s:s['t']);SH[0]['t']=0.
for i,s in enumerate(SH):s['a']=int(round(s['t']*FPS));
for i,s in enumerate(SH):s['b']=SH[i+1]['a'] if i+1<len(SH) else NF;s['d']=(s['b']-s['a'])/FPS;s['n']=s['b']-s['a']
def which(f):return [i for i,s in enumerate(SH) if s['a']<=f][-1]
# ------------------------------------------------------------------ lights
SUNC=dict(morning=(8.,(1,.76,.47)),gold=(8.,(1,.72,.42)),night=(1.7,(.45,.62,1)),dawn=(5.,(1,.66,.44)),rain=(.9,(.75,.85,1)))
class Rig:
    def __init__(s,sc):
        s.sc=sc;s.A=[fill(f'a{i}',10,(0,0,5),(0,0,0),(1,1,1),1.) for i in range(6)];l=bpy.data.lights.new('sun','SUN');s.sun=bpy.data.objects.new('sun',l);sc.collection.objects.link(s.sun);l.angle=.02
    def aim(s,o,p,q):o.location=p;o.rotation_euler=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler()
    def set(s,S,org):
        L=S['light'];p,q,_,_,_=S['cam'](0,.5);sub=np.array(S.get('sub') if S.get('sub') is not None else S['cam'].sub(.5),float);d=np.array(q)-np.array(p);d[2]=0;d/=np.linalg.norm(d)+1e-9;r=np.array((d[1],-d[0],0));z=np.array((0,0,1.));P=[];w='morning';sun=None;m=S.get('mir',1);r=r*m;g=S.get('gain',1.)
        if L in('morning','gold','dawn'):
            w=dict(morning='morning',gold='morning',dawn='dawn')[L];sun=-d*.45*S.get('front',1)-r*.55+z*.66;P=[(150,-d*5+r*3.3+z*2.4,(1,.86,.7),3.),(320,d*8-r*5+z*4.5,(1,.72,.42),1.6)]
        elif L=='night':w='night';sun=d*.62+r*.50+z*.45;P=[(560,-d*3.4-r*4.2+z*1.4,(1,.64,.34),1.1),(650,d*9+r*6.5+z*2.6,(1,.58,.24),1.2),(480,d*4+r*4.6+z*3.8,(.45,.65,1),1.4),(90,-d*5+r*3+z*1.5,(.6,.72,1),3.)]
        elif L=='rain':w='rain';sun=-d*.2+z;P=[(330,-d*4-r*3.5+z*3,(.80,.88,1),3.),(420,d*6+r*5+z*3.5,(1,.62,.30),1.2),(200,d*4-r*4+z*4,(.6,.75,1),2.)]
        elif L=='lamp':w='night';P=[(200,'lamp',(1,.66,.34),.5),(330,'win',(.42,.60,1),2.6),(170,-d*3.6-r*3+z*2.,(1,.72,.46),1.6),(60,-d*3+r*3+z*1.5,(.55,.68,1),2.5)]
        elif L=='moonroom':w='night';P=[(620,'win',(.40,.58,1),2.6),(55,'lamp',(1,.6,.3),.5),(150,-d*3.6-r*3+z*2.,(.66,.74,1),2.),(130,d*3+r*3.4+z*3,(.45,.62,1),1.2)]
        elif L=='room':w='morning';sun=np.array((.35,.75,.55));P=[(300,-d*4-r*3+z*2.6,(1,.80,.56),2.5),(180,d*3+r*3+z*3.,(1,.78,.5),1.6),(90,-d*3+r*3.4+z*1,(.75,.85,1),2.5)]
        elif L=='cold':w='rain';sun=np.array((.35,.75,.55));P=[(360,-d*4-r*3+z*2.6,(.90,.92,1),2.5),(210,d*3+r*3+z*3.,(.95,.90,.82),1.6)]
        s.sc.world=WORLDS[w];s.sun.hide_render=sun is None
        if sun is not None:e,c=(8.,(1,.80,.52)) if L=='room' else (3.6,(.92,.95,1)) if L=='cold' else SUNC[L if L in SUNC else 'morning'];s.sun.data.energy=e*S.get('sung',1.);s.sun.data.color=c;s.sun.data.angle=.35 if L=='rain' else .02;s.sun.rotation_euler=V(-sun/np.linalg.norm(sun)).to_track_quat('-Z','Y').to_euler()
        P=P+S.get('extra',[])
        for i,o in enumerate(s.A):
            o.hide_render=i>=len(P)
            if i<len(P):
                e,x,c,z_=P[i][:4];tg=sub
                if isinstance(x,str):tg=np.array((.05,3.,1.5)) if x=='lamp' else np.array((0,1.5,1.5));x=np.array((.05,4.9,3.0)) if x=='lamp' else np.array((0,8.7,6.4))
                elif len(P[i])>4:x=np.array(x);tg=np.array(P[i][4])
                else:x=sub+x
                o.data.energy=e*g;o.data.color=c;o.data.size=z_;s.aim(o,tuple(np.array(x)+org),tuple(tg+org))
# ------------------------------------------------------------------ film
class Film:
    def __init__(s,w=720,h=1280,spp=6):
        reset();s.sc=setup(w,h,spp);buildall();props();s.C=crew();s.G=Giraffe();s.B=Beast();nosample();s.R=Rig(s.sc);s.cam=camera((0,0,0),(0,1,0),30,5,2);s.cur=None;s.hand={}
        for c in s.C.values():
            for p in c.a.pose.bones:p.rotation_mode='QUATERNION'
    def solve(s,i,log=False):
        S=SH[i];C={n:s.C[n] for n in S['act']};fn={};F=S['act'];N=S['n']+2
        for n,v in F.items():
            def g(t,m=v[0],k=v[1]):
                u=t;q=dict(k(u)) if k else {};return m(u),q
            fn[n]=g
        if len(C)<1:return {}
        os.makedirs('sol',exist_ok=True)
        if os.path.exists('GEL'):cf=f"sol/{S['name']}.npz"
        else:
            h=hashlib.md5()
            for n in C:
                for u in np.arange(0,N,4)/FPS:
                    f,k=fn[n](u);M=pose(C[n],f,**k);h.update(b''.join(np.round(np.r_[M[q][0].ravel(),M[q][1]],3).tobytes() for q in('head','ha0','ha1','ft0','ft1','chest')))
            cf=f"sol/{S['name']}_{h.hexdigest()[:8]}.npz"
        T_,info=collide.solve(C,fn,N,FPS,[(0,N)],lambda n,f:True,fixed=S.get('fixed',('leo','sam') if len(C)>2 else ('leo',)),it=S.get('it',46),log=log,cache=cf,touch=S.get('touch'));s.info=info;S['cf']=cf;return T_
    def load(s,i):
        S=SH[i];s.cur=i;calm='bed' in S['sets'] or 'kit' in S['sets'];wd_,dp_=(.08,.78) if calm else (1.,.90);org=np.array(ORG[S['sets'][0]],float);s.org=org;show(S['sets']);FN=s.solve(i);N=S['n']+2;s.hand={};s.R.sc.view_settings.exposure=S.get('exp',0.)
        for n,c in s.C.items():
            v=n in S['act'];c.o.hide_render=not v
            if not v:continue
            J=list(c.RJ);loc=np.zeros((N,len(J),3));rot=np.zeros((N,len(J),4));tl_=None;hd=[]
            for f in range(N):
                fr,k=FN[n](f/FPS);M=pose(c,fr,**k);Rc,pc=M['chest'];root=pc+Rc@(c.RJ['tail']-c.RJ['chest'])
                if tl_ is None:p1=root+Rc@np.array((0,-.08,-.95));p2=p1+Rc@np.array((0,0,-.85))
                if tl_ is None and calm:p1=root+nz(np.array((0,0,-.95))+Rc@np.array((0,-.12,0)))*.95;p2=p1+np.array((0,0,-.85))
                if tl_ is None:o1,o2=p1.copy(),p2.copy();tl_=1
                g_=np.array((0,0,-.010)) if not fr.get('free') else Rc@np.array((0,0,-.02))
                for _ in range(2):
                    t=f/FPS;W=np.array((.010*math.sin(t*3.1)+.012,.004*math.sin(t*2.3),0))*wd_;v1,v2=(p1-o1)*dp_,(p2-o2)*dp_;o1,o2=p1.copy(),p2.copy();p1=p1+v1+W*.35+g_;p2=p2+v2+W*.8+g_;p1=root+nz(p1-root)*.95;q=Rc.T@(p1-pc)
                    if q[1]>-.60:q[1]=-.60;p1=pc+Rc@q
                    p2=p1+nz(p2-p1)*.85;q=Rc.T@(p2-pc)
                    if q[1]>-.62:q[1]=-.62;p2=pc+Rc@q
                M['tail']=(frame_dir(p1-root,Rc[:,0]),root);M['tail2']=(frame_dir(p2-p1,Rc[:,0]),p1);M['prop']=(Rc,pc+Rc@(c.RJ['prop']-c.RJ['chest']));hd.append({q:(M[q][0],M[q][1]*c.tall+org) for q in('ha0','ha1','head','chest')})
                for j,q in enumerate(J):
                    R_,x=M[q];w=mq(R_)
                    if f and w@rot[f-1,j]<0:w=-w
                    loc[f,j]=x-c.RJ[q];rot[f,j]=w
            s.hand[n]=hd;c.a.location=tuple(org);a=c.a
            if a.animation_data and a.animation_data.action:old=a.animation_data.action;a.animation_data.action=None;bpy.data.actions.remove(old)
            ac=bpy.data.actions.new('act_'+n);a.animation_data_create();a.animation_data.action=ac;fr=np.arange(N)+S['a']
            for j,q in enumerate(J):
                for pth,D,m in(('location',loc,3),('rotation_quaternion',rot,4)):
                    for k in range(m):fc=ac.fcurve_ensure_for_datablock(a,f'pose.bones["{q}"].{pth}',index=k);fc.keyframe_points.add(N);co=np.empty(2*N,np.float32);co[::2]=fr;co[1::2]=D[:,j,k];fc.keyframe_points.foreach_set('co',co);fc.keyframe_points.foreach_set('interpolation',np.ones(N,np.int32));fc.update()
        if hasattr(S['cam'],'bind'):S['cam'].bind(s,S)
        s.R.set(S,org);ob=s.cam;pc=S['cam'](0,.5)[0]
        for k in('bfront','kfront'):MOVE[k].hide_render=bool(MOVE[k].hide_render or min(S['cam'](0,0)[0][1],S['cam'](S['d'],1)[0][1])<-6.6)
        if ob.animation_data and ob.animation_data.action:old=ob.animation_data.action;ob.animation_data.action=None;bpy.data.actions.remove(old)
        for f in range(N):
            p,q,l,fo,ap=S['cam'](f/FPS,f/FPS/S['d']);ob.location=tuple(p+org);e=(V(q)-V(p)).to_track_quat('-Z','Y').to_euler();ob.rotation_euler=e;ob.keyframe_insert('location',frame=f+S['a']);ob.keyframe_insert('rotation_euler',frame=f+S['a'])
        for fc in ob.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            for k in fc.keyframe_points:k.interpolation='LINEAR'
        s.G.hide('gir' not in S);s.B.hide('beast' not in S)
        for o in PROP.values():o.hide_render=True
    def at(s,f):
        i=which(f);S=SH[i]
        if i!=s.cur:s.load(i)
        u=(f-S['a'])/FPS;v=u/S['d'];s.sc.frame_set(f);p,q,l,fo,ap=S['cam'](u,v);c=s.cam.data;c.lens=l;c.dof.focus_distance=max(.4,fo);c.dof.aperture_fstop=ap
        for n,x in S['act'].items():s.C[n].setface(**x[2](u,f/FPS))
        if 'gir' in S:s.G.pose(**{k:(w(u) if callable(w) else w) for k,w in S['gir'].items()})
        if 'beast' in S:s.B.pose(f/FPS,org=tuple(s.org),**{k:(w(u) if callable(w) else w) for k,w in S['beast'].items()})
        if 'do' in S:S['do'](s,u,v,f-S['a'])
        if S.get('hands'):
            for h,a in zip(MOVE['hands'],S['hands'](u)):h.rotation_euler=(0,a,0)
PROP={}
def props():
    def mk(n,f):b=MB();f(b);o=b.obj('p_'+n,True,.7);PROP[n]=o
    mk('pill',lambda b:b.add(loft([(-.16,0,0,.02,.02),(-.12,0,0,.09,.09),(.12,0,0,.09,.09),(.16,0,0,.02,.02)],16,2.),mat('#3aa0ff',None,.2,emit=3.5,coat=.6)))
    def pan(b):I=mat('#38343a','metal',.4,.6,.7,.7);b.add(loft([(0,0,0,.62,.62),(.05,0,0,.70,.70),(.20,0,0,.78,.78),(.22,0,0,.74,.74)],32,2.,(1,0)),I);b.add(tube([(0,.72,.14),(0,1.2,.2),(0,1.9,.26)],[.07,.07,.09],8),WD('#6a3a22'))
    mk('pan',pan);mk('cake',lambda b:b.add(loft([(0,0,0,.52,.52),(.05,0,0,.58,.58),(.10,0,0,.56,.56),(.12,0,0,.4,.4)],28,2.),mat('#e0983e','plaster',.6,.8,.6)))
    def lampp(b):
        I=GO();b.add(loft([(-.75,0,0,.24,.24),(-.1,0,0,.34,.34)],8,2.),mat('#ffc060',None,.4,emit=9.));b.add(loft([(-.1,0,0,.42,.42),(.1,0,0,.2,.2),(.2,0,0,.05,.05)],8,2.),I);b.add(loft([(-.85,0,0,.36,.36),(-.75,0,0,.36,.36)],8,2.),I);b.add(ring(.22,.03,16),I,None,(0,0,.38))
    mk('lamp',lampp)
    def umb(b):
        n=8;v=[(0,0,4.2)];F=[];U=[]
        for i in range(n):a=2*pi*i/n;v.append((2.1*cos(a),2.1*sin(a),3.35))
        for i in range(n):a=2*pi*(i+.5)/n;v.append((1.72*cos(a),1.72*sin(a),3.5))
        for i in range(n):j=(i+1)%n;F+=[[0,1+i,1+n+i],[0,1+n+i,1+j]];U+=[[(0,0),(1,0),(1,1)]]*2
        b.add((np.array(v),F,U),mat('#16161e','weave',.6,.8,sheen=.3));b.add(tube([(0,0,0),(0,0,4.4)],[.04,.04],6),IR())
    for i in range(6):mk(f'umb{i}',umb)
    r=random.Random(4)
    def rain(b):M=mat('#c8d8ea',None,.3,emit=.55);[b.add(rbox(.012,.012,r.uniform(.5,1.),.004,1),M,None,(r.uniform(-9,9),r.uniform(-9,14),r.uniform(0,26))) for _ in range(900)]
    mk('rain',rain)
    mk('dust',lambda b:[b.add(ball(r.uniform(.004,.010),5,4),mat('#fff0d0',None,.5,emit=2.5),None,(r.uniform(-4,5),r.uniform(-4,6),r.uniform(.5,6.5))) for _ in range(260)] and None)
    def wet(b):b.add(rbox(40,60,.03,.005,1,cut=1),mat('#7a7468','pave',.16,.17,1.,coat=.7),None,(0,5,.0))
    mk('wet',wet)
    def flo(b):
        for i in range(9):a=i*2.4;x,y=.35*cos(a)*(i/9)**.5,.35*sin(a)*(i/9)**.5;b.add(tube([(x*.2,y*.2,0),(x,y,1.1)],[.025,.02],6),mat('#4a7a3a',None,.6));b.add(ball(.17,12,8,(1,1,.7)),mat(['#f4f0ea','#f0c8d0'][i%2],None,.6),None,(x*1.2,y*1.2,1.15))
        b.add(loft([(0,0,0,.14,.14),(.5,0,0,.22,.22),(.75,0,0,.40,.40)],14,2.,(0,0)),CL('#e8e0d0'))
    mk('flow',flo)
    b=MB();b.add(rbox(1.25,1.2,.02,.005,1),mat('#d8d0c4','plaster',.95,1.,.4));PROP['chdust']=b.obj('chdust')
def hold(s,n,q,p,off=(0,0,0),up=False,rot=None,f=0):
    R_,x=s.hand[n][min(f,len(s.hand[n])-1)][f'ha{q}'];o=PROP[p];o.hide_render=False;W=Matrix(((1,0,0),(0,1,0),(0,0,1))) if up else Matrix([list(map(float,r)) for r in R_]);y=V(tuple(x+R_@np.array((0,-.06,-.42))));o.matrix_world=Matrix.Translation(y)@(W@(rot or Matrix.Identity(3))).to_4x4()@Matrix.Translation(off)
if __name__=='__main__':
    m=_a[0]
    if m=='list':
        for s in SH:print(s['name'],s['a'],s['b'],round(s['d'],2),s['light'],len(s['act']))
        print(len(SH),'plans',NF);sys.exit()
    t0=time.time();F=Film();print('make',round(time.time()-t0,1),flush=True);R_=F.sc.render
    if m=='peek':
        w=int(_a[1]);R_.resolution_x=w;R_.resolution_y=w*16//9;F.sc.cycles.samples=int(_a[2]);R_.image_settings.file_format='JPEG';R_.image_settings.quality=94;I=[];names=[s['name'] for s in SH];L=_a[3].split(',')
        if L==['all']:L=[f'{n}:.5' for n in names]
        import traceback
        for x in L:
            n,v=x.split(':');S=SH[names.index(n)];f=S['a']+min(S['n']-1,int(float(v)*S['n']));t1=time.time()
            try:F.at(f)
            except Exception:traceback.print_exc();I.append(np.zeros((w*16//9,w,3),np.uint8));F.cur=None;continue
            t2=time.time();p=f'/tmp/k_{n}_{v}.jpg';R_.filepath=p;bpy.ops.render.render(write_still=True);im=cv2.imread(p);cv2.putText(im,x,(6,18),0,.5,(255,255,255),1);I.append(im);print(x,'load',round(t2-t1,1),'r',round(time.time()-t2,1),flush=True)
        W=int(_a[5]);I+=[I[0]*0]*(-len(I)%W);cv2.imwrite(_a[4],np.vstack([np.hstack(I[i:i+W]) for i in range(0,len(I),W)]),[1,88])
    if m=='check':
        st_=int(_a[1]);bad=0;only=_a[2].split(',') if len(_a)>2 else None
        for i,S in enumerate(SH):
            if len(S['act'])<2 or (only and S['name'] not in only):continue
            F.load(i);C={n:F.C[n] for n in S['act']};b=collide.check(C,F.sc,range(S['a'],S['b'],st_),lambda n,f:True,log=False);fast=float(np.abs(np.diff(F.info['ho'],axis=1)).max()) if F.info['ho'].shape[1]>1 else 0;bad+=len(b);print(S['name'],'traversees',len(b),'main max/image %.2f'%fast,sorted({x[1:5] for x in b})[:4],flush=True)
        print('TOTAL traversees',bad)
    if m=='anim':
        d,w,h,spp,step,mb=_a[1],int(_a[2]),int(_a[3]),int(_a[4]),int(_a[5]),int(_a[6]);os.makedirs(d,exist_ok=True);R_.resolution_x,R_.resolution_y=w,h;F.sc.cycles.samples=spp;R_.use_motion_blur=bool(mb);R_.motion_blur_shutter=.4;R_.motion_blur_position='START';R_.image_settings.file_format='PNG';R_.image_settings.compression=15;a,b=[int(x) for x in _a[7].split('-')] if len(_a)>7 else (0,NF)
        for f in range(a,b,step):
            p=f'{d}/{f:04d}.png'
            if os.path.exists(p):continue
            t1=time.time();F.sc.cycles.seed=f;F.at(f);R_.filepath=d+f'/tmp{a}.png';bpy.ops.render.render(write_still=True);os.rename(d+f'/tmp{a}.png',p);print('F',f,round(time.time()-t1,1),flush=True)
